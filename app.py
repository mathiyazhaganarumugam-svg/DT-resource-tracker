import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import psycopg2
import json
import os
import re
import time

st.set_page_config(
    page_title="DT(eBook) - Productivity Tracker",
    layout="wide",
    initial_sidebar_state="collapsed"
)

DEFAULT_WORKSPACE_HEADERS = [
    {"id": "project", "label": "Project Name", "visible": True, "isCustom": False},
    {"id": "isbn", "label": "Ebook_ISBN", "visible": True, "isCustom": False},
    {"id": "title", "label": "Title Name", "visible": True, "isCustom": False},
    {"id": "type", "label": "Type", "visible": True, "isCustom": False},
    {"id": "uom", "label": "Total UOM", "visible": True, "isCustom": False},
    {"id": "stage", "label": "Stage", "visible": True, "isCustom": False},
    {"id": "task", "label": "Task", "visible": True, "isCustom": False},
    {"id": "dueDate", "label": "Client Due Date", "visible": True, "isCustom": False},
    {"id": "assignee", "label": "Assignee", "visible": True, "isCustom": False},
    {"id": "startTime", "label": "Start Time", "visible": True, "isCustom": False},
    {"id": "status", "label": "Status", "visible": True, "isCustom": False},
    {"id": "action", "label": "Action", "visible": True, "isCustom": False}
]

DEFAULT_DATA = {
    "updatedAt": int(time.time() * 1000),
    "teamMembers": [
        {"id": "TM-01", "name": "Mathiyazhagan", "role": "Team Lead (Admin)", "pin": "1234", "isAdmin": True},
        {"id": "TM-02", "name": "Sridharshan", "role": "Resource 1", "pin": "1234", "isAdmin": False},
        {"id": "TM-03", "name": "Nusrath", "role": "Resource 2", "pin": "1234", "isAdmin": False},
        {"id": "TM-04", "name": "Sharmila", "role": "Resource 3", "pin": "1234", "isAdmin": False},
        {"id": "TM-05", "name": "Rasiga", "role": "Resource 4", "pin": "1234", "isAdmin": False},
        {"id": "TM-06", "name": "Suguna", "role": "Resource 5", "pin": "1234", "isAdmin": False},
        {"id": "TM-07", "name": "Divya", "role": "Resource 6", "pin": "1234", "isAdmin": False},
        {"id": "TM-08", "name": "Delith", "role": "Resource 7", "pin": "1234", "isAdmin": False}
    ],
    "projectMaster": {
        "P16335375_Haremi Ltd : Haremi_FL_ePub_Remediation": {
            "target": 80,
            "tasks": ["All Task", "Pagination", "TOC (Content & Navigation)", "CCA", "Alt text", "Audio (If Applicable)", "Accessibility (NVDA)"]
        },
        "P27335887_Canadian_Scholars_QTI_Oct2026": {
            "target": 100,
            "tasks": ["All Task", "Canvas", "Blackboard", "Brightspace", "Moodle"]
        },
        "P27335773_MHE_NA_B-Print_GK-G5_SC_FPL": {
            "target": 150,
            "tasks": ["All Task", "Pagination", "TOC (Content & Navigation)", "Image Popup", "Meta data"]
        },
        "P27335912_MHE_DL_FPL_eBook_CA_NA": {
            "target": 150,
            "tasks": ["All Task", "Pagination", "TOC (Content & Navigation)", "Image Popup", "Meta data"]
        },
        "P27335904_BH365_50Stars_Reading_Order": {
            "target": 350,
            "tasks": ["All Task", "Accessibility(NVDA)"]
        }
    },
    "workspaceHeaders": DEFAULT_WORKSPACE_HEADERS,
    "inventory": [],
    "activeTasks": {},
    "logs": [],
    "gsheetUrl": ""
}

def get_db_connection():
    db_url = st.secrets.get("DATABASE_URL") or os.environ.get("DATABASE_URL")
    return psycopg2.connect(db_url)

def init_postgres_table():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS tracker_store (
                    store_key TEXT PRIMARY KEY,
                    store_val JSONB NOT NULL,
                    updated_at BIGINT NOT NULL
                );
            """)
            cur.execute("SELECT COUNT(*) FROM tracker_store;")
            if cur.fetchone()[0] == 0:
                now_ms = int(time.time() * 1000)
                for k, v in DEFAULT_DATA.items():
                    if k != "updatedAt":
                        cur.execute(
                            "INSERT INTO tracker_store (store_key, store_val, updated_at) VALUES (%s, %s::jsonb, %s)",
                            (k, json.dumps(v), now_ms)
                        )
        conn.commit()

def load_pg_db():
    init_postgres_table()
    db_data = dict(DEFAULT_DATA)
    max_ts = 0
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT store_key, store_val, updated_at FROM tracker_store;")
            for k, v, ts in cur.fetchall():
                db_data[k] = v
                if ts > max_ts:
                    max_ts = ts
    db_data["updatedAt"] = max_ts or int(time.time() * 1000)
    return db_data

def save_pg_partial(partial_dict):
    init_postgres_table()
    now_ms = int(time.time() * 1000)
    allowed_keys = [
        "teamMembers", "projectMaster", "workspaceHeaders",
        "inventory", "activeTasks", "logs", "gsheetUrl"
    ]
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            for k, v in partial_dict.items():
                if k in allowed_keys:
                    cur.execute("""
                        INSERT INTO tracker_store (store_key, store_val, updated_at)
                        VALUES (%s, %s::jsonb, %s)
                        ON CONFLICT (store_key)
                        DO UPDATE SET store_val = EXCLUDED.store_val, updated_at = EXCLUDED.updated_at;
                    """, (k, json.dumps(v), now_ms))
        conn.commit()

def make_row_key(item):
    return "||".join([
        str(item.get("project", "")).strip().lower(),
        str(item.get("isbn", "")).strip().lower(),
        str(item.get("title", "")).strip().lower(),
        str(item.get("stage", "")).strip().lower(),
        str(item.get("task", "")).strip().lower()
    ])

def normalize_sheet_date(raw_date):
    s = str(raw_date or "").strip()
    if not s or s.lower() in ["nan", "none", "nat", "-"]:
        return ""
    if re.match(r"^\d{4}-\d{2}-\d{2}$", s):
        return s
    try:
        dt = pd.to_datetime(s, dayfirst=True, errors="coerce")
        if pd.notna(dt):
            return dt.strftime("%Y-%m-%d")
    except Exception:
        pass
    try:
        dt = pd.to_datetime(s, dayfirst=False, errors="coerce")
        if pd.notna(dt):
            return dt.strftime("%Y-%m-%d")
    except Exception:
        pass
    return s

def sync_google_sheet_to_pg(sheet_url, replace_existing=True):
    match = re.search(r"/spreadsheets/d/([a-zA-Z0-9-_]+)", sheet_url)
    if not match:
        raise ValueError("Invalid Google Sheet URL")
    sheet_id = match.group(1)
    gid_match = re.search(r"gid=([0-9]+)", sheet_url)
    gid_param = f"&gid={gid_match.group(1)}" if gid_match else ""
    csv_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv{gid_param}"

    df = pd.read_csv(csv_url, dtype=str).fillna("")
    cols_lower = {re.sub(r"\s+", " ", c.lower().strip()): c for c in df.columns}

    def get_val(row, keywords, fallback_idx=None):
        for k in keywords:
            for col_l, orig_col in cols_lower.items():
                if k in col_l:
                    return str(row[orig_col]).strip()
        if fallback_idx is not None and fallback_idx < len(row):
            return str(row.iloc[fallback_idx]).strip()
        return ""

    db = load_pg_db()
    pm = db.get("projectMaster", {})
    default_proj = next(iter(pm.keys()), "Default Project")
    existing_map = {make_row_key(i): i for i in db.get("inventory", [])}
    merged_map = {}

    if not replace_existing:
        merged_map.update(existing_map)
    else:
        for k, item in existing_map.items():
            st_l = str(item.get("status", "")).strip().lower()
            if st_l in ["r1 wip", "in progress"] or item.get("startTime"):
                merged_map[k] = item

    for idx, row in df.iterrows():
        proj = get_val(row, ["project"], 0) or default_proj
        isbn = get_val(row, ["isbn"], 1)
        title = get_val(row, ["title"], 2)
        if not isbn and not title:
            continue

        matched_proj = next((k for k in pm if k.strip().lower() == proj.lower()), proj)
        target_val = pm.get(matched_proj, {}).get("target", 100)
        def_task = (pm.get(matched_proj, {}).get("tasks") or ["All Task"])[0]

        uom_raw = get_val(row, ["uom", "pages", "count"], 4)
        try:
            uom_val = int(float(uom_raw)) if uom_raw else 50
        except Exception:
            uom_val = 50

        status_raw = ""
        for k in ["qc current status", "qc status", "current status", "status"]:
            status_raw = get_val(row, [k])
            if status_raw:
                break
        if not status_raw:
            status_raw = "YTS"

        # Google Sheet-ல் உள்ள Client Due Date-ஐ சரியான YYYY-MM-DD வடிவத்திற்கு மாற்றுதல்
        raw_due = get_val(row, ["client due date", "client due", "due date", "due"], 10)
        parsed_due = normalize_sheet_date(raw_due)

        new_item = {
            "id": f"INV-GS-{int(time.time()*1000)}-{idx}",
            "project": matched_proj,
            "isbn": isbn or "ISBN-NA",
            "title": title or "Untitled",
            "type": get_val(row, ["type"], 3) or "Pages",
            "uom": uom_val,
            "stage": get_val(row, ["stage"], 5) or "Alpha",
            "task": get_val(row, ["task"], 6) or def_task,
            "dueDate": parsed_due,
            "assignee": get_val(row, ["r1 tested by", "r1 tested", "tested by", "assignee"]),
            "startTime": "",
            "endTime": "",
            "target": target_val,
            "status": status_raw
        }
        key = make_row_key(new_item)
        if key in existing_map:
            prev = existing_map[key]
            prev_st = str(prev.get("status", "")).strip().lower()
            is_wip = prev_st in ["r1 wip", "in progress"] or bool(prev.get("startTime"))
            prev.update({
                "type": new_item["type"] or prev.get("type"),
                "uom": new_item["uom"] or prev.get("uom"),
                "dueDate": new_item["dueDate"] or prev.get("dueDate"),
                "target": new_item["target"] or prev.get("target"),
                "assignee": new_item["assignee"] or prev.get("assignee"),
                "status": prev.get("status") if is_wip else new_item["status"]
            })
            merged_map[key] = prev
        else:
            merged_map[key] = new_item

    save_pg_partial({
        "inventory": list(merged_map.values()),
        "gsheetUrl": sheet_url
    })

# --- HIDDEN STREAMLIT BRIDGE INPUT (100% SANDBOX-PROOF) ---
if "last_bridge_cmd" not in st.session_state:
    st.session_state.last_bridge_cmd = ""

bridge_cmd = st.text_input("bridge_cmd", key="bridge_input", label_visibility="collapsed")
if bridge_cmd and bridge_cmd != st.session_state.last_bridge_cmd:
    st.session_state.last_bridge_cmd = bridge_cmd
    try:
        cmd_obj = json.loads(bridge_cmd)
        action = cmd_obj.get("action")
        if action == "gsheet_sync":
            sync_google_sheet_to_pg(cmd_obj.get("url", ""), cmd_obj.get("replace", True))
        elif action == "save_payload":
            save_pg_partial(cmd_obj.get("data", {}))
    except Exception as e:
        st.toast(f"Sync error: {e}", icon="⚠️")

st.markdown(
    """
    <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], .main {
            margin: 0 !important;
            padding: 0 !important;
            height: 100dvh !important;
            overflow: hidden !important;
            background-color: #f8fafc !important;
        }
        [data-testid="stMainBlockContainer"], .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
            height: 100dvh !important;
        }
        [data-testid="stVerticalBlock"] { gap: 0 !important; }
        [data-testid="stTextInput"] {
            position: fixed !important;
            top: -500px !important;
            left: -500px !important;
            width: 1px !important;
            height: 1px !important;
            opacity: 0 !important;
            pointer-events: none !important;
        }
        header, footer, #MainMenu, [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] {
            display: none !important;
        }
        iframe {
            width: 100vw !important;
            height: 100dvh !important;
            border: none !important;
            display: block !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)

initial_db_json = json.dumps(load_pg_db(), ensure_ascii=False)
with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read().replace("__INITIAL_SERVER_JSON__", initial_db_json)

components.html(html_code, height=900, scrolling=True)
