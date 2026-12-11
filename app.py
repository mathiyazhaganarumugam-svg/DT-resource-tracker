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

DEFAULT_SHEET_HEADERS = [
    "Project Name",
    "Ebook_ISBN",
    "Title Name",
    "Type",
    "Total UOM",
    "Stage",
    "Batch #",
    "InHouse/Vendor",
    "Actual Effort",
    "QC Current Status",
    "Client Due Date",
    "R1 Received from Development (Date & Time)",
    "R1 QC Completion (Date & Time)",
    "R1 Tested by",
    "R1 Status",
    "R1 Bug Count",
    "R2 Received from Development (Date & Time)",
    "R2 QC Completion (Date & Time)",
    "R2 Tested by",
    "R2 Status",
    "Introduced Defect by Dev Team",
    "ReOpen Defect",
    "Missed Defect By QC",
    "Deferred Defects",
    "Fixed Defects (R2)",
    "Invalid Defects (R2)",
    "R3 Received from Development (Date & Time)",
    "R3 QC Completion (Date & Time)",
    "R3 Tested by",
    "R3 Status",
    "Fixed Defects (R3)",
    "Invalid Defects (R3)",
    "Delivery Date & Time",
    "Delivery Status",
    "Vendor Billing Invoice (Y/N)",
    "Remarks"
]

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
    "gsheetUrl": "",
    "sheetHeaders": DEFAULT_SHEET_HEADERS,
    "sheetDropdowns": {}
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
        "inventory", "activeTasks", "logs", "gsheetUrl",
        "sheetHeaders", "sheetDropdowns"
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

def clean_header_text(h):
    return re.sub(r"\s+", " ", str(h)).strip()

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

def map_qc_to_r1_status(qc_status, existing_r1=""):
    s = str(qc_status or "").strip().lower()
    if s in ["yet to start", "yts"]:
        return "YTS"
    elif s == "r1 sent for fixes":
        return "Completed"
    elif s == "rfd":
        return "Finalized"
    elif s == "r2 sent for fixes":
        return "Completed"
    elif s == "delivered":
        return "RFD"
    return existing_r1

def sync_google_sheet_to_pg(sheet_url, replace_existing=True):
    match = re.search(r"/spreadsheets/d/([a-zA-Z0-9-_]+)", sheet_url)
    if not match:
        raise ValueError("Invalid Google Sheet URL")
    sheet_id = match.group(1)
    gid_match = re.search(r"gid=([0-9]+)", sheet_url)
    gid_param = f"&gid={gid_match.group(1)}" if gid_match else ""
    csv_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv{gid_param}"

    df = pd.read_csv(csv_url, dtype=str).fillna("")
    df = df.iloc[:, :36]

    raw_headers = [clean_header_text(c) for c in df.columns]
    seen_counts = {}
    unique_headers = []
    for h in raw_headers:
        base_h = h if h else "Column"
        if base_h in seen_counts:
            seen_counts[base_h] += 1
            unique_headers.append(f"{base_h} ({seen_counts[base_h]})")
        else:
            seen_counts[base_h] = 1
            unique_headers.append(base_h)

    while len(unique_headers) < 36:
        unique_headers.append(DEFAULT_SHEET_HEADERS[len(unique_headers)])

    col_dropdowns = {}
    for c_idx in range(36):
        if c_idx < df.shape[1]:
            vals = []
            seen_v = set()
            for raw_v in df.iloc[:, c_idx]:
                clean_v = str(raw_v).strip()
                if clean_v and clean_v not in seen_v:
                    seen_v.add(clean_v)
                    vals.append(clean_v)
            col_dropdowns[str(c_idx)] = vals
        else:
            col_dropdowns[str(c_idx)] = []

    def get_cell(row, idx):
        if idx < len(row):
            return str(row.iloc[idx]).strip()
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
        raw_proj = get_cell(row, 0)
        proj = raw_proj or default_proj
        isbn = get_cell(row, 1)
        title = get_cell(row, 2)
        if not isbn and not title:
            continue

        matched_proj = next((k for k in pm if k.strip().lower() == proj.lower()), proj)
        target_val = pm.get(matched_proj, {}).get("target", 100)
        def_task = (pm.get(matched_proj, {}).get("tasks") or ["All Task"])[0]

        item_type = get_cell(row, 3)
        uom_raw = get_cell(row, 4)
        try:
            uom_val = int(float(uom_raw)) if uom_raw else 0
        except Exception:
            uom_val = 0
        stage_val = get_cell(row, 5)
        batch_val = get_cell(row, 6)
        status_raw = get_cell(row, 9) or "YTS"
        raw_due = get_cell(row, 10)
        due_date_val = normalize_sheet_date(raw_due)
        r1_tested_by = get_cell(row, 13)
        remarks_val = get_cell(row, 35)

        row_36_values = [get_cell(row, c_i) for c_i in range(36)]
        row_36_values[10] = due_date_val or raw_due
        # Auto-map QC Current Status (J=9) -> R1 Status (O=14)
        row_36_values[14] = map_qc_to_r1_status(status_raw, row_36_values[14])

        new_item = {
            "id": f"INV-GS-{int(time.time()*1000)}-{idx}",
            "project": row_36_values[0] or matched_proj,
            "isbn": isbn,
            "title": title,
            "type": item_type,
            "uom": uom_val,
            "stage": stage_val,
            "batch": batch_val,
            "task": def_task,
            "dueDate": due_date_val,
            "assignee": r1_tested_by,
            "startTime": "",
            "endTime": "",
            "target": target_val,
            "status": status_raw,
            "remarks": remarks_val,
            "sheetCols": row_36_values
        }

        key = make_row_key(new_item)
        if key in existing_map:
            prev = existing_map[key]
            prev_st = str(prev.get("status", "")).strip().lower()
            is_wip = prev_st in ["r1 wip", "in progress"] or bool(prev.get("startTime"))

            if is_wip:
                row_36_values[9] = prev.get("status") or status_raw
                row_36_values[14] = map_qc_to_r1_status(row_36_values[9], row_36_values[14])
                if prev.get("assignee"):
                    row_36_values[13] = prev.get("assignee")

            prev.update({
                "project": row_36_values[0] or prev.get("project"),
                "type": row_36_values[3],
                "uom": uom_val,
                "stage": row_36_values[5],
                "batch": row_36_values[6],
                "dueDate": due_date_val or prev.get("dueDate"),
                "target": target_val,
                "assignee": prev.get("assignee") if is_wip else row_36_values[13],
                "status": prev.get("status") if is_wip else row_36_values[9],
                "remarks": row_36_values[35],
                "sheetCols": row_36_values
            })
            merged_map[key] = prev
        else:
            merged_map[key] = new_item

    save_pg_partial({
        "inventory": list(merged_map.values()),
        "gsheetUrl": sheet_url,
        "sheetHeaders": unique_headers,
        "sheetDropdowns": col_dropdowns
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
