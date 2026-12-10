import streamlit as st
import streamlit.components.v1 as components
import json
import os
import threading
import time

st.set_page_config(
    page_title="DT(eBook) - Productivity Tracker",
    layout="wide",
    initial_sidebar_state="collapsed"
)

DATA_FILE = "tracker_data.json"
FILE_LOCK = threading.Lock()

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
    "inventory": [
        {"id": "INV-05", "project": "P27335904_BH365_50Stars_Reading_Order", "isbn": "978-0-544-77210", "title": "BH365 50 Stars Anthology", "type": "Pages", "uom": 420, "stage": "Gold", "task": "Accessibility(NVDA)", "dueDate": "2026-12-05", "assignee": "", "startTime": "", "endTime": "", "target": 350, "status": "YTS"},
        {"id": "INV-01", "project": "P16335375_Haremi Ltd : Haremi_FL_ePub_Remediation", "isbn": "978-1-789-44112", "title": "Florida Science Grade 6 WCAG", "type": "Pages", "uom": 208, "stage": "Alpha", "task": "Pagination", "dueDate": "2026-12-06", "assignee": "", "startTime": "", "endTime": "", "target": 80, "status": "YTS"},
        {"id": "INV-02", "project": "P27335887_Canadian_Scholars_QTI_Oct2026", "isbn": "978-1-773-38101", "title": "Canadian Scholars Sociology QTI Pack", "type": "Questions", "uom": 120, "stage": "Alpha", "task": "Canvas", "dueDate": "2026-12-07", "assignee": "", "startTime": "", "endTime": "", "target": 100, "status": "YTS"},
        {"id": "INV-03", "project": "P27335773_MHE_NA_B-Print_GK-G5_SC_FPL", "isbn": "978-0-076-88201", "title": "MHE GK-G5 Science Print-to-FPL", "type": "Pages", "uom": 320, "stage": "Alpha", "task": "Pagination", "dueDate": "2026-12-08", "assignee": "", "startTime": "", "endTime": "", "target": 150, "status": "YTS"},
        {"id": "INV-04", "project": "P27335912_MHE_DL_FPL_eBook_CA_NA", "isbn": "978-0-076-99105", "title": "MHE DL FPL eBook CA/NA Grade 4", "type": "Pages", "uom": 280, "stage": "Beta", "task": "Image Popup", "dueDate": "2026-12-09", "assignee": "", "startTime": "", "endTime": "", "target": 150, "status": "YTS"}
    ],
    "activeTasks": {},
    "logs": [],
    "gsheetUrl": ""
}

def load_json_db():
    with FILE_LOCK:
        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(DEFAULT_DATA, f, indent=2, ensure_ascii=False)
            return DEFAULT_DATA
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return DEFAULT_DATA

def save_json_db(new_data):
    with FILE_LOCK:
        new_data["updatedAt"] = int(time.time() * 1000)
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(new_data, f, indent=2, ensure_ascii=False)

# --- JSON API ENDPOINT VIA QUERY PARAMS ---
params = st.query_params
if "api" in params:
    action = params.get("api")
    if action == "get":
        st.json(load_json_db())
        st.stop()
    elif action == "save" and "payload" in params:
        try:
            incoming = json.loads(params.get("payload"))
            current = load_json_db()
            # Merge incoming keys safely into tracker_data.json
            for key in ["teamMembers", "projectMaster", "inventory", "activeTasks", "logs", "gsheetUrl"]:
                if key in incoming:
                    current[key] = incoming[key]
            save_json_db(current)
            st.json({"status": "ok", "updatedAt": current["updatedAt"]})
        except Exception as e:
            st.json({"status": "error", "message": str(e)})
        st.stop()

# --- FULLSCREEN UI RENDERING ---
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
        [data-testid="stVerticalBlock"] {
            gap: 0 !important;
        }
        [data-testid="stElementContainer"]:first-child {
            display: none !important;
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

# Inject initial JSON DB directly into HTML so first load is instant
initial_db_json = json.dumps(load_json_db(), ensure_ascii=False)

with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read().replace("__INITIAL_SERVER_JSON__", initial_db_json)

components.html(html_code, height=900, scrolling=True)
