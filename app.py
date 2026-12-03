app_py_code = r'''import streamlit as st
import pandas as pd
from datetime import datetime
import io

st.set_page_config(page_title="DT(eBook) - Productivity Tracker", layout="wide")

# ==================== MASTER DROPDOWNS & TEAM ====================
TYPE_OPTIONS = [
    "Pages",
    "Slides",
    "Chapters",
    "Questions",
    "Assets - Audio/Video",
    "Assets - Audio",
    "Assets - Video",
    "Assets - Spreadsheets",
    "Corrections",
    "Activities"
]

STAGE_OPTIONS = [
    "Alpha",
    "Beta",
    "Gold",
    "Alpha Update"
]

TASK_OPTIONS = [
    "Pagination",
    "TOC(content & Navigation)",
    "Image Popup",
    "Content",
    "Audio",
    "Video",
    "Reading Order",
    "Audio Sync",
    "Accessibility(NVDA)",
    "CCA",
    "Alt Text"
]

ASSIGNEE_LIST = [
    "Mathiyazhagan",
    "Sridharshan",
    "Nusrath",
    "Sharmila",
    "Rasiga",
    "Suguna",
    "Divya",
    "Delith"
]

PRODUCTION_TEAM = [
    "Sridharshan",
    "Nusrath",
    "Sharmila",
    "Rasiga",
    "Suguna",
    "Divya",
    "Delith"
]

PROJECT_BENCHMARKS = {
    "Scholastic_Magazine_26_27": 100,
    "BH365_50Stars_Reading_Order": 350,
    "IWB_Prime_Scholastic_2026": 100,
    "Haremi_FL_ePub_WCAG_2024": 80,
    "New Literacy DL CA28 GK-5 FPL Project": 1000,
    "OUP_Phase8_2026-2027": 100,
}

# ==================== SHARED DATABASE STATE ====================
@st.cache_resource
def get_shared_db():
    return {
        "inventory": pd.DataFrame([
            {"Project ID& Name": "Scholastic_Magazine_26_27", "Ebook_ISBN": "978-1-338-90101", "Title Name": "Scholastic Scope Nov - Full Issue", "Type": "Pages", "Total UOM": 24, "Stage": "Alpha", "Task": "Pagination", "Due Date": "2026-12-04", "Assignee": "", "Start Time": "", "End Time": "", "Status": "Pending", "Target": 100},
            {"Project ID& Name": "Scholastic_Magazine_26_27", "Ebook_ISBN": "978-1-338-90102", "Title Name": "Scholastic Action Dec - Feature Articles", "Type": "Pages", "Total UOM": 24, "Stage": "Alpha", "Task": "Content", "Due Date": "2026-12-04", "Assignee": "", "Start Time": "", "End Time": "", "Status": "Pending", "Target": 100},
            {"Project ID& Name": "BH365_50Stars_Reading_Order", "Ebook_ISBN": "978-0-544-77210", "Title Name": "BH365 50 Stars Anthology - Part 1", "Type": "Pages", "Total UOM": 420, "Stage": "Beta", "Task": "Reading Order", "Due Date": "2026-12-03", "Assignee": "", "Start Time": "", "End Time": "", "Status": "Pending", "Target": 350},
            {"Project ID& Name": "BH365_50Stars_Reading_Order", "Ebook_ISBN": "978-0-544-77210", "Title Name": "BH365 50 Stars Anthology - Part 2", "Type": "Pages", "Total UOM": 420, "Stage": "Beta", "Task": "Reading Order", "Due Date": "2026-12-04", "Assignee": "", "Start Time": "", "End Time": "", "Status": "Pending", "Target": 350},
            {"Project ID& Name": "IWB_Prime_Scholastic_2026", "Ebook_ISBN": "978-9-814-88201", "Title Name": "Prime Mathematics Grade 4 - Unit 1-4", "Type": "Pages", "Total UOM": 198, "Stage": "Alpha", "Task": "TOC(content & Navigation)", "Due Date": "2026-12-04", "Assignee": "", "Start Time": "", "End Time": "", "Status": "Pending", "Target": 100},
            {"Project ID& Name": "Haremi_FL_ePub_WCAG_2024", "Ebook_ISBN": "978-1-789-44112", "Title Name": "Florida Science Grade 6 WCAG - Ch 1-3", "Type": "Pages", "Total UOM": 208, "Stage": "Gold", "Task": "Accessibility(NVDA)", "Due Date": "2026-12-04", "Assignee": "", "Start Time": "", "End Time": "", "Status": "Pending", "Target": 80},
            {"Project ID& Name": "Haremi_FL_ePub_WCAG_2024", "Ebook_ISBN": "978-1-789-44113", "Title Name": "Florida History Grade 7 WCAG - Ch 4-6", "Type": "Pages", "Total UOM": 248, "Stage": "Gold", "Task": "Alt Text", "Due Date": "2026-12-05", "Assignee": "", "Start Time": "", "End Time": "", "Status": "Pending", "Target": 80},
            {"Project ID& Name": "New Literacy DL CA28 GK-5 FPL Project", "Ebook_ISBN": "978-1-642-33001", "Title Name": "CA28 GK-5 Literacy Reader A", "Type": "Pages", "Total UOM": 1000, "Stage": "Alpha", "Task": "Pagination", "Due Date": "2026-12-05", "Assignee": "", "Start Time": "", "End Time": "", "Status": "Pending", "Target": 1000},
            {"Project ID& Name": "OUP_Phase8_2026-2027", "Ebook_ISBN": "OUP-P8-BATCH-01", "Title Name": "OUP Digital Assessment Audio/Video Pack", "Type": "Assets - Audio/Video", "Total UOM": 3, "Stage": "Alpha Update", "Task": "Audio Sync", "Due Date": "2026-12-04", "Assignee": "", "Start Time": "", "End Time": "", "Status": "Pending", "Target": 100},
        ]),
        "active_tasks": {},  # {assignee_name: task_dict}
        "logs": pd.DataFrame(columns=[
            "Date", "Project ID& Name", "Ebook_ISBN", "Title Name", "Type", "Total UOM",
            "Stage", "Task", "Due Date", "Assignee", "Start Time", "End Time", "Hours", "Efficiency %", "Remarks"
        ])
    }

db = get_shared_db()

# ==================== LOGIN SCREEN ====================
if "user" not in st.session_state:
    st.title("DT(eBook) - Productivity Tracker")
    st.caption("Production Team Login (Default PIN: 1234)")
    col1, col2 = st.columns([1, 1])
    with col1:
        user_choice = st.selectbox("Select Assignee", ASSIGNEE_LIST)
        pin = st.text_input("Enter PIN", type="password", placeholder="1234")
        if st.button("Sign In to Workspace", type="primary"):
            if pin == "1234":
                st.session_state["user"] = user_choice
                st.rerun()
            else:
                st.error("Invalid PIN. Default PIN is 1234.")
    st.stop()

current_user = st.session_state["user"]

# ==================== TOP HEADER ====================
top_c1, top_c2 = st.columns([5, 1])
with top_c1:
    st.title("DT(eBook) - Productivity Tracker")
    role_label = "Team Lead" if current_user == "Mathiyazhagan" else "Production Resource"
    st.caption(f"Logged in as: **{current_user}** ({role_label})")
with top_c2:
    if st.button("Logout"):
        del st.session_state["user"]
        st.rerun()

tab1, tab2, tab3 = st.tabs(["Task Workspace", "Inventory Sheet", "Productivity Reports"])

# ==================== TAB 1: TASK WORKSPACE ====================
with tab1:
    occupied = sum(1 for r in PRODUCTION_TEAM if r in db["active_tasks"])
    idle = 7 - occupied

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Production Team Size", "7 Resources")
    k2.metric("Occupied Resources", f"{occupied} / 7")
    k3.metric("Idle / Free Resources", f"{idle} / 7")
    k4.metric("Completed Tasks", len(db["logs"]))

    st.divider()
    st.subheader("Start / Complete Task")

    # Horizontal Row 1: Assignee | Project ID& Name | Ebook_ISBN
    r1_c1, r1_c2, r1_c3 = st.columns([1.2, 2, 1.5])
    worker = r1_c1.selectbox(
        "Assignee",
        ASSIGNEE_LIST,
        index=ASSIGNEE_LIST.index(current_user),
        disabled=(current_user != "Mathiyazhagan")
    )

    if worker in db["active_tasks"]:
        task = db["active_tasks"][worker]
        st.info(
            f"**Running:** {task['Project ID& Name']} | {task['Ebook_ISBN']} — {task['Title Name']} "
            f"({task['Stage']} / {task['Task']}) | Started at: {task['Start Time']}"
        )
        c_u, c_r, c_btn = st.columns([1.2, 2, 1.3])
        done_uom = c_u.number_input("Completed UOM", min_value=1, value=int(task["Total UOM"]))
        remarks = c_r.text_input("Remarks (Optional)", placeholder="e.g., QA verified")
        c_btn.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
        if c_btn.button("Complete Task & Log End Time", type="primary", use_container_width=True):
            end_dt = datetime.now()
            start_dt = datetime.strptime(task["Start Full"], "%Y-%m-%d %H:%M:%S")
            hrs = max(0.05, round((end_dt - start_dt).total_seconds() / 3600, 2))
            expected = (task["Target"] / 8.0) * hrs
            eff = min(250, round((done_uom / expected) * 100))

            new_log = pd.DataFrame([{
                "Date": end_dt.strftime("%Y-%m-%d"),
                "Project ID& Name": task["Project ID& Name"],
                "Ebook_ISBN": task["Ebook_ISBN"],
                "Title Name": task["Title Name"],
                "Type": task["Type"],
                "Total UOM": done_uom,
                "Stage": task["Stage"],
                "Task": task["Task"],
                "Due Date": task["Due Date"],
                "Assignee": worker,
                "Start Time": task["Start Time"],
                "End Time": end_dt.strftime("%H:%M:%S"),
                "Hours": hrs,
                "Efficiency %": eff,
                "Remarks": remarks or "Completed"
            }])
            db["logs"] = pd.concat([new_log, db["logs"]], ignore_index=True)

            idx = task["row_idx"]
            db["inventory"].loc[idx, "Status"] = "Completed"
            db["inventory"].loc[idx, "End Time"] = end_dt.strftime("%H:%M:%S")
            del db["active_tasks"][worker]
            st.success("Task completed & logged!")
            st.rerun()
    else:
        pending_df = db["inventory"][db["inventory"]["Status"] == "Pending"]
        if pending_df.empty:
            st.warning("No pending items in Inventory Sheet. Upload or add rows in the Inventory Sheet tab.")
        else:
            proj = r1_c2.selectbox("1. Project ID& Name", pending_df["Project ID& Name"].unique())
            isbn_df = pending_df[pending_df["Project ID& Name"] == proj]
            isbn = r1_c3.selectbox("2. Ebook_ISBN", isbn_df["Ebook_ISBN"].unique())

            # Horizontal Row 2: Title Name | Stage | Task
            r2_c1, r2_c2, r2_c3 = st.columns([2.2, 1.1, 1.4])
            title_df = isbn_df[isbn_df["Ebook_ISBN"] == isbn]
            title_choice = r2_c1.selectbox("3. Title Name", title_df["Title Name"].tolist())

            row_idx = title_df[title_df["Title Name"] == title_choice].index[0]
            row_data = db["inventory"].loc[row_idx]

            stage_idx = STAGE_OPTIONS.index(row_data["Stage"]) if row_data["Stage"] in STAGE_OPTIONS else 0
            task_idx = TASK_OPTIONS.index(row_data["Task"]) if row_data["Task"] in TASK_OPTIONS else 0
            stage_val = r2_c2.selectbox("4. Stage", STAGE_OPTIONS, index=stage_idx)
            task_val = r2_c3.selectbox("5. Task", TASK_OPTIONS, index=task_idx)

            # Horizontal Row 3: Metadata summary on left + Start Button on right
            r3_c1, r3_c2 = st.columns([3.2, 1.5])
            r3_c1.info(
                f"Type: **{row_data['Type']}**  |  Total UOM: **{row_data['Total UOM']}**  |  "
                f"Due Date: **{row_data['Due Date']}**  |  1-Shift Target: **{row_data['Target']}**"
            )
            r3_c2.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
            if r3_c2.button("▶ Start Task & Log Start Time", type="primary", use_container_width=True):
                now_dt = datetime.now()
                db["inventory"].loc[row_idx, "Status"] = "In Progress"
                db["inventory"].loc[row_idx, "Assignee"] = worker
                db["inventory"].loc[row_idx, "Stage"] = stage_val
                db["inventory"].loc[row_idx, "Task"] = task_val
                db["inventory"].loc[row_idx, "Start Time"] = now_dt.strftime("%H:%M:%S")

                db["active_tasks"][worker] = {
                    "row_idx": row_idx,
                    "Project ID& Name": proj,
                    "Ebook_ISBN": isbn,
                    "Title Name": title_choice,
                    "Type": row_data["Type"],
                    "Total UOM": row_data["Total UOM"],
                    "Stage": stage_val,
                    "Task": task_val,
                    "Due Date": row_data["Due Date"],
                    "Target": row_data["Target"],
                    "Start Time": now_dt.strftime("%H:%M:%S"),
                    "Start Full": now_dt.strftime("%Y-%m-%d %H:%M:%S"),
                }
                st.rerun()

    # ==================== BOTTOM SECTION: LIVE TEAM OCCUPANCY ====================
    st.divider()
    st.subheader("Live Team Occupancy (Occupied vs Idle)")

    occ_rows = []
    for person in ASSIGNEE_LIST:
        role_txt = "Team Lead" if person == "Mathiyazhagan" else "Resource"
        if person in db["active_tasks"]:
            t = db["active_tasks"][person]
            occ_rows.append({
                "Assignee": person,
                "Role": role_txt,
                "Status": "OCCUPIED",
                "Project ID& Name": t["Project ID& Name"],
                "Ebook_ISBN": t["Ebook_ISBN"],
                "Title Name": t["Title Name"],
                "Stage": t["Stage"],
                "Task": t["Task"],
                "Start Time": t["Start Time"]
            })
        else:
            occ_rows.append({
                "Assignee": person,
                "Role": role_txt,
                "Status": "IDLE",
                "Project ID& Name": "-",
                "Ebook_ISBN": "-",
                "Title Name": "-",
                "Stage": "-",
                "Task": "-",
                "Start Time": "-"
            })

    occ_df = pd.DataFrame(occ_rows)
    st.dataframe(occ_df, use_container_width=True, hide_index=True)

# ==================== TAB 2: INVENTORY SHEET ====================
with tab2:
    st.subheader("Production Inventory Sheet")

    sample_df = pd.DataFrame([
        {
            "Project ID& Name": "Scholastic_Magazine_26_27",
            "Ebook_ISBN": "978-1-338-90105",
            "Title Name": "Scholastic Science Jan - Issue 04",
            "Type": "Pages",
            "Total UOM": 32,
            "Stage": "Alpha",
            "Task": "Pagination",
            "Due Date": "2026-12-06",
            "Assignee": "",
            "Start Time": "",
            "End Time": ""
        }
    ])
    buf_tpl = io.BytesIO()
    with pd.ExcelWriter(buf_tpl, engine="openpyxl") as writer:
        sample_df.to_excel(writer, index=False, sheet_name="Inventory")
    st.download_button(
        label="Download Sample Inventory Template (.xlsx)",
        data=buf_tpl.getvalue(),
        file_name="DT_eBook_Inventory_Template.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    uploaded = st.file_uploader("Upload Inventory Excel (.xlsx) or CSV (.csv)", type=["xlsx", "csv"])
    if uploaded:
        new_df = pd.read_csv(uploaded) if uploaded.name.endswith(".csv") else pd.read_excel(uploaded)
        new_df["Status"] = "Pending"
        if "Target" not in new_df.columns:
            new_df["Target"] = new_df["Project ID& Name"].map(PROJECT_BENCHMARKS).fillna(100)
        db["inventory"] = pd.concat([db["inventory"], new_df], ignore_index=True)
        st.success(f"Imported {len(new_df)} rows into Inventory!")

    with st.expander("+ Add Single Title Row Manually"):
        with st.form("add_row_form"):
            c1, c2, c3 = st.columns(3)
            p_in = c1.text_input("Project ID& Name", value="Scholastic_Magazine_26_27")
            i_in = c2.text_input("Ebook_ISBN", placeholder="978-1-338-90110")
            t_in = c3.text_input("Title Name", placeholder="Chapter 01")

            c4, c5, c6 = st.columns(3)
            tp_in = c4.selectbox("Type", TYPE_OPTIONS)
            uom_in = c5.number_input("Total UOM", min_value=1, value=24)
            tgt_in = c6.number_input("1-Shift Target", min_value=1, value=100)

            c7, c8, c9 = st.columns(3)
            st_in = c7.selectbox("Stage", STAGE_OPTIONS)
            tk_in = c8.selectbox("Task", TASK_OPTIONS)
            dd_in = c9.date_input("Due Date")

            if st.form_submit_button("Add to Inventory"):
                new_row = pd.DataFrame([{
                    "Project ID& Name": p_in.strip(),
                    "Ebook_ISBN": i_in.strip(),
                    "Title Name": t_in.strip(),
                    "Type": tp_in,
                    "Total UOM": int(uom_in),
                    "Stage": st_in,
                    "Task": tk_in,
                    "Due Date": str(dd_in),
                    "Assignee": "",
                    "Start Time": "",
                    "End Time": "",
                    "Status": "Pending",
                    "Target": int(tgt_in)
                }])
                db["inventory"] = pd.concat([db["inventory"], new_row], ignore_index=True)
                st.success("Row added!")
                st.rerun()

    display_cols = [
        "Project ID& Name", "Ebook_ISBN", "Title Name", "Type", "Total UOM",
        "Stage", "Task", "Due Date", "Assignee", "Start Time", "End Time", "Status"
    ]
    st.dataframe(db["inventory"][display_cols], use_container_width=True, hide_index=True)

# ==================== TAB 3: PRODUCTIVITY REPORTS ====================
with tab3:
    st.subheader("Productivity Report (Daily / Weekly / Monthly)")
    c_p, c_a = st.columns([2, 1])
    period = c_p.radio("Report Period", ["Daily", "Weekly", "Monthly"], horizontal=True)
    assignee_filter = c_a.selectbox("Filter by Assignee", ["ALL"] + ASSIGNEE_LIST)

    logs_df = db["logs"].copy()
    if not logs_df.empty:
        today = pd.Timestamp.today().normalize()
        logs_df["Date_dt"] = pd.to_datetime(logs_df["Date"])
        if period == "Daily":
            logs_df = logs_df[logs_df["Date_dt"] == today]
        elif period == "Weekly":
            logs_df = logs_df[(today - logs_df["Date_dt"]).dt.days <= 7]
        elif period == "Monthly":
            logs_df = logs_df[(today - logs_df["Date_dt"]).dt.days <= 31]

        if assignee_filter != "ALL":
            logs_df = logs_df[logs_df["Assignee"] == assignee_filter]

        export_df = logs_df.drop(columns=["Date_dt"])
        st.dataframe(export_df, use_container_width=True, hide_index=True)

        buf = io.BytesIO()
        with pd.ExcelWriter(buf, engine="openpyxl") as writer:
            export_df.to_excel(writer, index=False, sheet_name="Productivity_Report")
        st.download_button(
            label=f"Download {period} Report (.xlsx)",
            data=buf.getvalue(),
            file_name=f"DT_eBook_{period}_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    else:
        st.info("No completed tasks logged yet. Complete a task in Task Workspace to see reports.")
'''

with open("app-v2.py", "w", encoding="utf-8") as f:
    f.write(app_py_code)

print("Generated app-v2.py successfully!")
