import streamlit as st
import pandas as pd


# ── TALENT MARKETPLACE ────────────────────────────────────
# Router — renders view based on logged in role
def render_marketplace(data):
    role = st.session_state.user["role"]
    if role == "Employee":
        render_employee_marketplace(data)
    elif role == "Manager":
        render_manager_marketplace(data)
    elif role == "HR Admin":
        render_hr_marketplace(data)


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

def opportunity_type_badge(opp_type):
    colours = {
        "Stretch Assignment":       "#f49052",
        "Cross Functional Project": "#185fa5",
        "Job Rotation":             "#2e7d32",
        "Mentoring Opportunity":    "#e65100",
        "Innovation Project":       "#1b5e20",
        "Volunteer Initiative":     "#c62828",
        "Taskforce Membership":     "#505050",
        "Shadow Programme":         "#000000"
    }
    colour = colours.get(opp_type, "#505050")
    return (
        f'<span style="background:{colour}; color:white; font-size:10px; '
        f'font-weight:600; padding:2px 8px; border-radius:4px; '
        f'font-family:Montserrat;">{opp_type}</span>'
    )

def fit_colour(pct):
    if pct >= 85:
        return "#2e7d32"
    elif pct >= 70:
        return "#f49052"
    else:
        return "#505050"


# ── EMPLOYEE MARKETPLACE VIEW ─────────────────────────────
def render_employee_marketplace(data):
    emp_id = st.session_state.user["employee_id"]

    # Filter opportunities matched to this employee
    emp_matches = data["marketplace"][
        data["marketplace"]["employee_id"] == emp_id
    ].copy()

    # Page header
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Talent Marketplace</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Internal opportunities matched to your profile — '
        'stretch assignments, rotations, projects and mentoring beyond your current role.</p>',
        unsafe_allow_html=True
    )

    if len(emp_matches) == 0:
        st.info("No opportunities matched to your profile this cycle. "
                "Focus on developing skills in your Development plan to unlock matches.")
        return

    # Metric cards
    total = len(emp_matches)
    high_fit = len(emp_matches[emp_matches["fit_score_pct"] >= 85])
    applied = len(emp_matches[
        emp_matches["participation_status"].isin(
            ["Expressions of Interest", "In Progress"]
        )
    ])
    completed = len(emp_matches[emp_matches["participation_status"] == "Completed"])

    st.markdown(
        f'''<div style="display:flex; gap:12px; margin-bottom:1.5rem;">
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Matched Opportunities</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#000000;">{total}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">High Fit (≥85%)</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#2e7d32;">{high_fit}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Applied / Active</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#f49052;">{applied}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Completed</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#1b5e20;">{completed}</div>
            </div>
        </div>''',
        unsafe_allow_html=True
    )

    # Group opportunities by status — one container per category
    status_order = ["Open", "Expressions of Interest", "In Progress", "Completed"]
    status_descriptions = {
        "Open":                     "Opportunities you can express interest in.",
        "Expressions of Interest":  "Opportunities where you have registered interest.",
        "In Progress":              "Opportunities you are currently participating in.",
        "Completed":                "Opportunities you have completed."
    }

    for status in status_order:
        status_matches = emp_matches[
            emp_matches["participation_status"] == status
        ].sort_values("fit_score_pct", ascending=False)

        if len(status_matches) == 0:
            continue

        opp_rows = ""
        for _, opp in status_matches.iterrows():
            fit = opp["fit_score_pct"]
            f_colour = fit_colour(fit)

            opp_rows += f'''
            <div style="padding:16px 0; border-bottom:1px solid #f0d9cc;">
                <div style="display:flex; align-items:center; gap:12px; 
                margin-bottom:6px;">
                    <div style="flex:1; font-family:Montserrat; font-size:14px; 
                    font-weight:600; color:#000000;">{opp["opportunity_title"]}</div>
                    <div>{opportunity_type_badge(opp["opportunity_type"])}</div>
                </div>
                <div style="font-family:Montserrat; font-size:12px; color:#505050; 
                margin-bottom:10px;">
                    <strong>Skills developed:</strong> {opp["skills_developed"]}
                </div>
                <div style="display:flex; align-items:center; gap:16px;">
                    <div style="flex:1;">
                        <div style="font-family:Montserrat; font-size:10px; 
                        color:#505050; text-transform:uppercase; letter-spacing:0.5px;">Fit Score</div>
                        <div style="font-family:Montserrat; font-size:18px; 
                        font-weight:700; color:{f_colour};">{fit}%</div>
                    </div>
                </div>
            </div>'''

        panel_title = f"{status} Opportunities ({len(status_matches)} projects)"

        st.markdown(
            card(panel_heading(
                panel_title,
                status_descriptions[status]
            ) + opp_rows),
            unsafe_allow_html=True
        )


# ── MANAGER MARKETPLACE VIEW ──────────────────────────────
def render_manager_marketplace(data):
    manager_id = st.session_state.user["employee_id"]

    # Team members
    team = data["employees"][
        data["employees"]["manager_id"] == manager_id
    ].copy()
    team_ids = team["employee_id"].tolist()

    # Opportunities where team members are actively engaged or have completed
    team_matches = data["marketplace"][
        (data["marketplace"]["employee_id"].isin(team_ids)) &
        (data["marketplace"]["participation_status"].isin(["In Progress", "Completed"]))
    ].copy()

    # Page header
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Team Marketplace</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Your team members matched to internal opportunities '
        'across the organisation.</p>',
        unsafe_allow_html=True
    )

    if len(team_matches) == 0:
        st.info("No team members matched to internal opportunities this cycle.")
        return

    # Metric cards
    total_matches = len(team_matches)
    unique_opps = team_matches["opportunity_id"].nunique()
    unique_emps = team_matches["employee_id"].nunique()
    active = len(team_matches[
        team_matches["participation_status"].isin(
            ["Expressions of Interest", "In Progress"]
        )
    ])

    st.markdown(
        f'''<div style="display:flex; gap:12px; margin-bottom:1.5rem;">
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Total Matches</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#000000;">{total_matches}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Opportunities</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#185fa5;">{unique_opps}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Team Members Matched</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#f49052;">{unique_emps}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Active Engagements</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#2e7d32;">{active}</div>
            </div>
        </div>''',
        unsafe_allow_html=True
    )

    # Group by opportunity — show which team members matched to each
    team_matches_merged = team_matches.merge(
        team[["employee_id", "name", "role"]],
        on="employee_id",
        how="left"
    )

    opportunities = team_matches_merged["opportunity_id"].unique()

    for opp_id in opportunities:
        opp_data = team_matches_merged[
            team_matches_merged["opportunity_id"] == opp_id
        ].sort_values("fit_score_pct", ascending=False)

        opp_title = opp_data.iloc[0]["opportunity_title"]
        opp_type = opp_data.iloc[0]["opportunity_type"]
        skills = opp_data.iloc[0]["skills_developed"]

        candidate_rows = ""
        for _, cand in opp_data.iterrows():
            # fit = cand["fit_score_pct"]
            # f_col = fit_colour(fit)

            # Status badge
            status_colours = {
                "Open":                     "#185fa5",
                "Expressions of Interest":  "#f49052",
                "In Progress":              "#e65100",
                "Completed":                "#2e7d32"
            }
            s_col = status_colours.get(cand["participation_status"], "#505050")

            candidate_rows += (
                f'<div style="display:flex;align-items:center;gap:16px;padding:10px 0;border-bottom:1px solid #f0d9cc;">'
                f'<div style="flex:3;"><div style="font-family:Montserrat;font-size:13px;font-weight:600;color:#000000;">{cand["name"]}</div>'
                f'<div style="font-family:Montserrat;font-size:11px;color:#505050;">{cand["role"]}</div></div>'
                f'<div style="flex:2;"><span style="background:{s_col};color:white;font-size:11px;font-weight:600;padding:3px 10px;border-radius:4px;font-family:Montserrat;">{cand["participation_status"]}</span></div>'
                f'</div>'
            )

        opp_content = f'''
        <div style="display:flex; align-items:center; gap:12px; margin-bottom:8px;">
            {opportunity_type_badge(opp_type)}
        </div>
        <div style="font-family:Montserrat; font-size:12px; color:#505050; 
        margin-bottom:12px;"><strong>Skills developed:</strong> {skills}</div>
        {candidate_rows}
        '''

        st.markdown(
            card(panel_heading(
                opp_title,
                f"{len(opp_data)} team member(s) matched."
            ) + opp_content),
            unsafe_allow_html=True
        )


# ── HR MARKETPLACE VIEW ───────────────────────────────────
def render_hr_marketplace(data):
    from components.lock import locked_section
    
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Organisation Talent Marketplace</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Organisation-wide marketplace activity and participation.</p>',
        unsafe_allow_html=True
    )
    
    locked_section("Organisation Talent Marketplace — opportunity performance, department participation rates and conversion metrics are available in the full version.")
    return
    