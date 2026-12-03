import streamlit as st
import pandas as pd
from data_writer import update_goal_progress


# ── GOALS ─────────────────────────────────────────────────
# Router — renders view based on logged in role
def render_goals(data):
    role = st.session_state.user["role"]
    if role == "Employee":
        render_employee_goals(data)
    elif role == "Manager":
        render_manager_goals(data)


# ── HELPERS ───────────────────────────────────────────────
def card(content):
    return (
        f'<div style="background:#ffffff; border:1px solid #f0d9cc; '
        f'border-radius:12px; padding:20px; margin-bottom:1rem;">'
        f'{content}</div>'
    )

def panel_heading(title, subtitle):
    return (
        f'<h3 style="font-family:Montserrat; font-weight:600; font-size:16px; '
        f'color:#000000; margin:0 0 4px 0;">{title}</h3>'
        f'<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        f'margin:0 0 16px 0;">{subtitle}</p>'
    )

def progress_colour_from_status(status):
    # Bar colour matches the status badge — single source of truth
    colours = {
        "Complete":    "#2e7d32",   # green
        "On Track":    "#2e7d32",   # green
        "In Progress": "#f49052",   # orange
        "At Risk":     "#c62828"    # red
    }
    return colours.get(status, "#505050")

def status_badge(status):
    # Match the bar colours exactly
    colours = {
        "Complete":    "#2e7d32",
        "On Track":    "#2e7d32",
        "In Progress": "#f49052",
        "At Risk":     "#c62828"
    }
    return colours.get(status, "#505050")


# ── EMPLOYEE GOALS VIEW ───────────────────────────────────
def render_employee_goals(data):
    emp_id = st.session_state.user["employee_id"]

    # Filter goals for this employee
    emp_goals = data["goals"][
        data["goals"]["employee_id"] == emp_id
    ].copy()

    # Page header
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'My Goals</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Your active goals for this cycle. '
        'Update progress yourself. Validated by your manager during check-ins.</p>',
        unsafe_allow_html=True
    )

    if len(emp_goals) == 0:
        st.info("No goals assigned yet.")
        return

    # Metric cards at top
    total = len(emp_goals)
    completed = len(emp_goals[emp_goals["status"] == "Complete"])
    avg_progress = round(emp_goals["progress_pct"].mean(), 1)
    at_risk = len(emp_goals[emp_goals["status"] == "At Risk"])

    st.markdown(
        f'''<div style="display:flex; gap:12px; margin-bottom:1.5rem;">
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Total Goals</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#000000;">{total}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Completed</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#2e7d32;">{completed}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Avg Progress</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#f49052;">{avg_progress}%</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">At Risk</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#c62828;">{at_risk}</div>
            </div>
        </div>''',
        unsafe_allow_html=True
    )

    # Active Goals panel heading
    st.markdown(
        '''<div style="background:#ffffff; border:1px solid #f0d9cc; 
        border-radius:12px; padding:20px 20px 12px 20px; margin-bottom:0;">
            <h3 style="font-family:Montserrat; font-weight:600; font-size:16px; 
            color:#000000; margin:0 0 4px 0;">Active Goals</h3>
            <p style="font-family:Montserrat; font-size:12px; color:#505050; 
            margin:0;">Click Update to self-report your current progress.</p>
        </div>''',
        unsafe_allow_html=True
    )

    # All goals inside one bordered container
    with st.container(border=True):
        for df_index, goal in emp_goals.iterrows():
            pct = goal["progress_pct"]
            bar_colour = progress_colour_from_status(goal["status"])
            badge_colour = status_badge(goal["status"])

            # Each goal row — info columns + inline Update button
            c1, c2, c3, c4 = st.columns([3, 3, 1, 1])

            with c1:
                # Only show KPI badge for KPI goals — other types show nothing
                if goal["goal_type"] == "KPI":
                    type_label = '<span style="background:#f49052;color:white;font-size:10px;font-weight:700;padding:2px 8px;border-radius:4px;font-family:Montserrat;letter-spacing:0.5px;margin-right:8px;">KPI</span>'
                else:
                    type_label = ""

                st.markdown(
                    f'<div style="padding:12px 0;"><div style="font-family:Montserrat;font-size:13px;font-weight:600;color:#000000;">{type_label}{goal["description"]}</div></div>',
                    unsafe_allow_html=True
                )

            with c2:
                st.markdown(
                    f'''<div style="padding:16px 0;">
                        <div style="background:#f0d9cc; border-radius:6px; height:10px;">
                            <div style="background:{bar_colour}; width:{pct}%; 
                            height:10px; border-radius:6px;"></div>
                        </div>
                        <div style="font-family:Montserrat; font-size:11px; 
                        color:#505050; margin-top:4px;">{pct}%</div>
                    </div>''',
                    unsafe_allow_html=True
                )

            with c3:
                st.markdown(
                    f'''<div style="padding:16px 0;">
                        <span style="background:{badge_colour}; color:white; 
                        font-size:11px; font-weight:600; padding:3px 8px; 
                        border-radius:4px; font-family:Montserrat;">
                        {goal["status"]}</span>
                    </div>''',
                    unsafe_allow_html=True
                )

            with c4:
                st.markdown('<div style="margin-top:14px;"></div>', 
                           unsafe_allow_html=True)
                if st.button("Self Update", key=f"update_btn_{df_index}", 
                            type="primary", use_container_width=True):
                    edit_key = f"editing_{df_index}"
                    if edit_key in st.session_state:
                        del st.session_state[edit_key]
                    else:
                        st.session_state[edit_key] = True
                    st.rerun()

            # Thin divider between goals
            st.markdown(
                '<hr style="border:none; border-top:1px solid #f0d9cc; margin:0;">',
                unsafe_allow_html=True
            )

            # Editor if in edit mode
            if st.session_state.get(f"editing_{df_index}", False):
                st.markdown(
                    f'<p style="font-family:Montserrat; font-size:13px; '
                    f'font-weight:600; color:#000000; margin:12px 0 8px 0;">'
                    f'Update progress for: {goal["description"]}</p>',
                    unsafe_allow_html=True
                )

                new_pct = st.slider(
                    "Progress %",
                    min_value=0,
                    max_value=100,
                    value=int(pct),
                    step=5,
                    key=f"slider_{df_index}"
                )

                existing_comment = goal["employee_comment"] if "employee_comment" in goal and pd.notna(goal.get("employee_comment", "")) else ""

                new_comment = st.text_area(
                    "Comment (optional)",
                    value=existing_comment,
                    placeholder="What's the latest update on this goal?",
                    key=f"comment_{df_index}",
                    height=80
                )

                btn_col1, btn_col2, btn_col3 = st.columns([1, 1, 4])
                with btn_col1:
                    if st.button("Save", key=f"save_{df_index}", 
                               type="primary", use_container_width=True):
                        update_goal_progress(df_index, new_pct, new_comment)
                        del st.session_state[f"editing_{df_index}"]
                        st.success("Goal updated successfully.")
                        st.rerun()
                with btn_col2:
                    if st.button("Cancel", key=f"cancel_{df_index}", 
                               use_container_width=True):
                        del st.session_state[f"editing_{df_index}"]
                        st.rerun()

                st.markdown(
                    '<hr style="border:none; border-top:1px solid #f0d9cc; '
                    'margin:12px 0 0 0;">',
                    unsafe_allow_html=True
                )


# ── MANAGER GOALS VIEW ────────────────────────────────────
def render_manager_goals(data):
    from components.lock import locked_section
    
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Team Goals</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Goal progress across your team this cycle.</p>',
        unsafe_allow_html=True
    )
    
    locked_section("Team Goals — KPI tracking, status-grouped goal views and team-level goal summary are available in the full version.")
    return