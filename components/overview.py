import streamlit as st
import pandas as pd


# ── OVERVIEW ──────────────────────────────────────────────
# Router — renders view based on logged in role
def render_overview(data):
    role = st.session_state.user["role"]
    if role == "Employee":
        render_employee_overview(data)
    elif role == "Manager":
        render_manager_overview(data)
    elif role == "HR Admin":
        render_hr_overview(data)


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

def rating_colour(rating):
    # 5-tier colour mapping
    if rating >= 5.0:
        return "#1b5e20"
    elif rating >= 4.0:
        return "#2e7d32"
    elif rating >= 3.0:
        return "#f49052"
    elif rating >= 2.0:
        return "#e65100"
    else:
        return "#c62828"

def rating_colour_fn(rating):
    # 5-tier colour mapping matching performance page
    if rating >= 5:
        return "#1b5e20"
    elif rating >= 4:
        return "#2e7d32"
    elif rating >= 3:
        return "#f49052"
    elif rating >= 2:
        return "#e65100"
    else:
        return "#c62828"
    
# ── EMPLOYEE OVERVIEW VIEW ────────────────────────────────
def render_employee_overview(data):
    emp_id = st.session_state.user["employee_id"]
    user_name = st.session_state.user["name"]

    # Filter data for this employee
    emp_goals = data["goals"][data["goals"]["employee_id"] == emp_id].copy()
    emp_perf = data["performance"][
        data["performance"]["employee_id"] == emp_id
    ].sort_values("review_cycle").copy()
    emp_feedback = data["feedback"][
        data["feedback"]["employee_id"] == emp_id
    ].copy()
    emp_dev = data["development"][
        data["development"]["employee_id"] == emp_id
    ].copy()
    emp_marketplace = data["marketplace"][
        data["marketplace"]["employee_id"] == emp_id
    ].copy()

    # Get current cycle values
    current_cycle = emp_goals["review_cycle"].iloc[0] if len(emp_goals) > 0 else "—"
    current_rating = emp_perf["post_calibration_rating"].iloc[-1] if len(emp_perf) > 0 else 0
    current_fy = emp_perf["review_cycle"].iloc[-1] if len(emp_perf) > 0 else "—"

    # Calculate metrics
    goals_completion = round(emp_goals["progress_pct"].mean(), 1) if len(emp_goals) > 0 else 0
    feedback_score = round(emp_feedback["avg_score"].mean(), 1) if len(emp_feedback) > 0 else 0
    dev_progress = round(emp_dev["completion_pct"].mean(), 1) if len(emp_dev) > 0 else 0

    # Welcome header
    st.markdown(
        f'<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        f'Welcome back, {user_name.split()[0]}</h2>'
        f'<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        f'margin-top:-12px;">Your talent snapshot for {current_cycle} · '
        f'Performance year {current_fy}</p>',
        unsafe_allow_html=True
    )

    # 4 key metric cards
    perf_colour = rating_colour(current_rating)
    goals_colour = "#2e7d32" if goals_completion >= 75 else "#f49052" if goals_completion >= 40 else "#c62828"
    feedback_colour = "#2e7d32" if feedback_score >= 9.0 else "#f49052" if feedback_score >= 7.0 else "#c62828"
    dev_colour = "#2e7d32" if dev_progress >= 75 else "#f49052" if dev_progress >= 40 else "#c62828"

    st.markdown(
        f'''<div style="display:flex; gap:12px; margin-bottom:1.5rem;">
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Performance Rating</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:{perf_colour};">{current_rating}
                <span style="font-size:14px; font-weight:400;
                color:#505050;">/5</span></div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050; margin-top:4px;">{current_fy} final</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Goals Progress</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:{goals_colour};">{goals_completion}%</div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050; margin-top:4px;">{len(emp_goals)} active goals</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">360 Feedback Score</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:{feedback_colour};">{feedback_score}
                <span style="font-size:14px; font-weight:400;
                color:#505050;">/10</span></div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050; margin-top:4px;">{len(emp_feedback)} raters</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Development Progress</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:{dev_colour};">{dev_progress}%</div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050; margin-top:4px;">{len(emp_dev)} courses assigned</div>
            </div>
        </div>''',
        unsafe_allow_html=True
    )

    # Three summary panels side-by-side using columns
    col1, col2, col3 = st.columns(3)

    # Panel 1 — Top Active Goals
    with col1:
        top_goals = emp_goals.sort_values("progress_pct", ascending=False).head(3)
        goals_html = ""
        for _, g in top_goals.iterrows():
            pct = g["progress_pct"]
            if pct >= 75:
                bar_colour = "#2e7d32"
            elif pct >= 40:
                bar_colour = "#f49052"
            else:
                bar_colour = "#c62828"
            goals_html += f'''
            <div style="margin-bottom:12px;">
                <div style="font-family:Montserrat; font-size:12px; 
                font-weight:600; color:#000000; margin-bottom:4px;">
                {g["description"][:40]}{'...' if len(g["description"]) > 40 else ''}</div>
                <div style="background:#f0d9cc; border-radius:6px; height:6px;">
                    <div style="background:{bar_colour}; width:{pct}%; 
                    height:6px; border-radius:6px;"></div>
                </div>
                <div style="font-family:Montserrat; font-size:10px; 
                color:#505050; margin-top:2px;">{pct}% · {g["status"]}</div>
            </div>'''

        st.markdown(
            card(panel_heading(
                "Top Active Goals",
                "Your goals for this cycle. Progress is self-reported and validated by your manager during check-ins."
            ) + goals_html),
            unsafe_allow_html=True
        )

    # Panel 2 — Latest Positive Feedback
    with col2:
        positive = emp_feedback[emp_feedback["sentiment"] == "Positive"]
        if len(positive) > 0:
            latest = positive.iloc[0]
            feedback_html = f'''
            <div style="font-family:Montserrat; font-size:12px; 
            color:#505050; font-style:italic; padding:12px; 
            background:#fffbf8; border-left:3px solid #2e7d32; 
            border-radius:4px;">
            "{latest["comment"]}"
            </div>
            <div style="font-family:Montserrat; font-size:11px; 
            color:#505050; margin-top:8px;">
            From a {latest["rater_type"]} · Score {latest["avg_score"]}/10
            </div>'''
        else:
            feedback_html = '<p style="font-family:Montserrat; font-size:12px; color:#505050;">No positive feedback received yet this cycle.</p>'

        st.markdown(
            card(panel_heading(
                "Latest Positive Feedback",
                "Most recent recognition from your raters."
            ) + feedback_html),
            unsafe_allow_html=True
        )

    # Panel 3 — Matched Opportunities
    with col3:
        top_opps = emp_marketplace.sort_values("fit_score_pct", ascending=False).head(3)
        opp_html = ""
        if len(top_opps) > 0:
            for _, o in top_opps.iterrows():
                fit = o["fit_score_pct"]
                if fit >= 85:
                    fit_colour = "#2e7d32"
                elif fit >= 70:
                    fit_colour = "#f49052"
                else:
                    fit_colour = "#505050"
                opp_html += f'''
                <div style="margin-bottom:10px; padding:8px; 
                background:#fffbf8; border-radius:6px;">
                    <div style="font-family:Montserrat; font-size:12px; 
                    font-weight:600; color:#000000;">
                    {o["opportunity_title"][:45]}{'...' if len(o["opportunity_title"]) > 45 else ''}</div>
                    <div style="font-family:Montserrat; font-size:10px; 
                    color:#505050; margin-top:2px;">
                    {o["opportunity_type"]} · 
                    <span style="color:{fit_colour}; font-weight:700;">{fit}% fit</span>
                    </div>
                </div>'''
        else:
            opp_html = '<p style="font-family:Montserrat; font-size:12px; color:#505050;">No matched opportunities yet. Check the Marketplace.</p>'

        st.markdown(
            card(panel_heading(
                "Matched Opportunities",
                "Top stretch assignments matched to your profile."
            ) + opp_html),
            unsafe_allow_html=True
        )

    # Bottom full-width panel — Readiness for next role
    if len(emp_dev) > 0:
        avg_readiness = round(emp_dev["readiness_months"].mean())
        completed_courses = len(emp_dev[emp_dev["completion_status"] == "Completed"])
        in_progress_courses = len(emp_dev[emp_dev["completion_status"] == "In Progress"])

        st.markdown(
            card(panel_heading(
                "Career Readiness Snapshot",
                "Personalised courses recommended based on your role, 9-box position and career path. Not a guaranteed promotion timeline."
            ) + f'''
            <div style="display:flex; gap:20px; align-items:center;">
                <div style="flex:1; text-align:center; padding:16px; 
                background:#ffece1; border-radius:12px;">
                    <div style="font-family:Montserrat; font-size:36px; 
                    font-weight:700; color:#f49052;">{avg_readiness}</div>
                    <div style="font-family:Montserrat; font-size:11px; 
                    color:#505050;">months · projected development timeline</div>
                </div>
                <div style="flex:1; text-align:center; padding:16px; 
                background:#e8f5e9; border-radius:12px;">
                    <div style="font-family:Montserrat; font-size:36px; 
                    font-weight:700; color:#2e7d32;">{completed_courses}</div>
                    <div style="font-family:Montserrat; font-size:11px; 
                    color:#505050;">courses completed</div>
                </div>
                <div style="flex:1; text-align:center; padding:16px; 
                background:#fff3e0; border-radius:12px;">
                    <div style="font-family:Montserrat; font-size:36px; 
                    font-weight:700; color:#e65100;">{in_progress_courses}</div>
                    <div style="font-family:Montserrat; font-size:11px; 
                    color:#505050;">courses in progress</div>
                </div>
            </div>
            <p style="font-family:Montserrat; font-size:11px; color:#505050; 
            font-style:italic; margin:12px 0 0 0;">
            Courses are automatically recommended by TalentLens based on your 
            performance rating, 9-box position, skills gap and career aspiration. 
            View full list in the Development tab.
            </p>'''),
            unsafe_allow_html=True
        )

# ── MANAGER OVERVIEW VIEW ─────────────────────────────────
def render_manager_overview(data):
    manager_id = st.session_state.user["employee_id"]
    user_name = st.session_state.user["name"]

    # Filter team members for this manager
    team = data["employees"][
        data["employees"]["manager_id"] == manager_id
    ].copy()
    team_ids = team["employee_id"].tolist()

    # Filter data to team
    team_goals = data["goals"][data["goals"]["employee_id"].isin(team_ids)]
    team_perf = data["performance"][
        (data["performance"]["employee_id"].isin(team_ids)) &
        (data["performance"]["review_cycle"] == data["performance"]["review_cycle"].max())
    ]
    team_talent = data["talent"][data["talent"]["employee_id"].isin(team_ids)]
    team_dev = data["development"][data["development"]["employee_id"].isin(team_ids)]
    team_feedback = data["feedback"][data["feedback"]["employee_id"].isin(team_ids)]

    # Welcome header
    st.markdown(
        f'<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        f'Team Overview</h2>'
        f'<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        f'margin-top:-12px;">Welcome back, {user_name.split()[0]}. '
        f'Here is your team snapshot for the current cycle.</p>',
        unsafe_allow_html=True
    )

    # Core metrics
    team_size = len(team)
    avg_rating = round(team_perf["post_calibration_rating"].mean(), 1) if len(team_perf) > 0 else 0
    avg_goals = round(team_goals["progress_pct"].mean(), 1) if len(team_goals) > 0 else 0
    hipo_count = len(team_talent[team_talent["box_label"] == "HiPo"])
    high_risk = len(team_talent[team_talent["attrition_risk"] >= 0.7])
    pip_active = len(team_perf[team_perf["pip_status"] == "Active"])

    rating_colour = rating_colour_fn(avg_rating)
    goals_colour = "#2e7d32" if avg_goals >= 75 else "#f49052" if avg_goals >= 40 else "#c62828"

    st.markdown(
        f'''<div style="display:flex; gap:12px; margin-bottom:1.5rem;">
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Team Size</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#000000;">{team_size}</div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050; margin-top:4px;">direct reports</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Avg Team Rating</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:{rating_colour};">{avg_rating}
                <span style="font-size:14px; font-weight:400;
                color:#505050;">/5</span></div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050; margin-top:4px;">post-calibration</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Goals Progress</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:{goals_colour};">{avg_goals}%</div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050; margin-top:4px;">average across team</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">HiPos</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#f49052;">{hipo_count}</div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050; margin-top:4px;">high potential</div>
            </div>
        </div>''',
        unsafe_allow_html=True
    )

    # Attention panel — PIPs and high flight risk
    st.markdown(
        card(panel_heading(
            "Immediate Attention",
            "Team members requiring active management intervention this cycle."
        ) + f'''
        <div style="display:flex; gap:12px;">
            <div style="flex:1; text-align:center; padding:16px; 
            background:{"#fcebeb" if pip_active > 0 else "#e8f5e9"}; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:36px; 
                font-weight:700; color:{"#c62828" if pip_active > 0 else "#2e7d32"};">{pip_active}</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">active PIP cases</div>
            </div>
            <div style="flex:1; text-align:center; padding:16px; 
            background:{"#fff3e0" if high_risk > 0 else "#e8f5e9"}; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:36px; 
                font-weight:700; color:{"#e65100" if high_risk > 0 else "#2e7d32"};">{high_risk}</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">high flight risk</div>
            </div>
            <div style="flex:1; text-align:center; padding:16px; 
            background:#ffece1; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:36px; 
                font-weight:700; color:#f49052;">{hipo_count}</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">HiPos to retain</div>
            </div>
        </div>'''),
        unsafe_allow_html=True
    )

    # Two-column panels
    col1, col2 = st.columns(2)

    # Top performers
    with col1:
        top_performers = team_talent.merge(
            data["employees"][["employee_id", "name", "role"]],
            on="employee_id"
        ).sort_values("performance_score", ascending=False).head(5)

        rows = ""
        for _, p in top_performers.iterrows():
            colour = rating_colour_fn(p["performance_score"])
            rows += f'''
            <div style="display:flex; align-items:center; gap:12px; 
            padding:10px 0; border-bottom:1px solid #f0d9cc;">
                <div style="flex:3;">
                    <div style="font-family:Montserrat; font-size:13px; 
                    font-weight:600; color:#000000;">{p["name"]}</div>
                    <div style="font-family:Montserrat; font-size:11px; 
                    color:#505050;">{p["role"]}</div>
                </div>
                <div style="font-family:Montserrat; font-size:18px; 
                font-weight:700; color:{colour};">{p["performance_score"]}</div>
            </div>'''

        st.markdown(
            card(panel_heading(
                "Top Performers",
                "Your top-rated team members this cycle."
            ) + rows),
            unsafe_allow_html=True
        )

    # Attention needed
    with col2:
        at_risk_team = team_talent.merge(
            data["employees"][["employee_id", "name", "role"]],
            on="employee_id"
        )
        at_risk_team = at_risk_team[
            (at_risk_team["performance_score"] <= 2) |
            (at_risk_team["attrition_risk"] >= 0.7)
        ].head(5)

        if len(at_risk_team) > 0:
            rows = ""
            for _, p in at_risk_team.iterrows():
                issue = []
                if p["performance_score"] <= 2:
                    issue.append("Low rating")
                if p["attrition_risk"] >= 0.7:
                    issue.append("Flight risk")
                issue_text = " · ".join(issue)

                perf_colour = rating_colour_fn(p["performance_score"])
                risk_pct = int(p["attrition_risk"] * 100)
                risk_colour = "#c62828" if risk_pct >= 70 else "#e65100" if risk_pct >= 40 else "#2e7d32"

                rows += f'''
                <div style="display:flex; align-items:center; gap:12px; 
                padding:10px 0; border-bottom:1px solid #f0d9cc;">
                    <div style="flex:3;">
                        <div style="font-family:Montserrat; font-size:13px; 
                        font-weight:600; color:#000000;">{p["name"]}</div>
                        <div style="font-family:Montserrat; font-size:11px; 
                        color:#c62828;">{issue_text}</div>
                    </div>
                    <div style="text-align:center; min-width:60px;">
                        <div style="font-family:Montserrat; font-size:10px; 
                        color:#505050; text-transform:uppercase;">Rating</div>
                        <div style="font-family:Montserrat; font-size:16px; 
                        font-weight:700; color:{perf_colour};">{p["performance_score"]}</div>
                    </div>
                    <div style="text-align:center; min-width:60px;">
                        <div style="font-family:Montserrat; font-size:10px; 
                        color:#505050; text-transform:uppercase;">Risk</div>
                        <div style="font-family:Montserrat; font-size:16px; 
                        font-weight:700; color:{risk_colour};">{risk_pct}%</div>
                    </div>
                </div>'''
            content = rows
        else:
            content = '<p style="font-family:Montserrat; font-size:13px; color:#2e7d32;">No team members flagged this cycle.</p>'

        st.markdown(
            card(panel_heading(
                "Attention Needed",
                "Team members with low performance or high flight risk."
            ) + content),
            unsafe_allow_html=True
        )

    # Team development snapshot
    completed_courses = len(team_dev[team_dev["completion_status"] == "Completed"])
    in_progress_courses = len(team_dev[team_dev["completion_status"] == "In Progress"])
    total_courses = len(team_dev)

    st.markdown(
        card(panel_heading(
            "Team Development Snapshot",
            "Course completion across your team this cycle."
        ) + f'''
        <div style="display:flex; gap:12px;">
            <div style="flex:1; text-align:center; padding:16px; 
            background:#e8f5e9; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:36px; 
                font-weight:700; color:#2e7d32;">{completed_courses}</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">completed</div>
            </div>
            <div style="flex:1; text-align:center; padding:16px; 
            background:#fff3e0; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:36px; 
                font-weight:700; color:#e65100;">{in_progress_courses}</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">in progress</div>
            </div>
            <div style="flex:1; text-align:center; padding:16px; 
            background:#ffece1; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:36px; 
                font-weight:700; color:#f49052;">{total_courses}</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">total assigned</div>
            </div>
        </div>'''),
        unsafe_allow_html=True
    )

# ── HR OVERVIEW VIEW (Talent Health) ──────────────────────
def render_hr_overview(data):
    employees = data["employees"]
    talent = data["talent"]
    current_cycle = data["performance"]["review_cycle"].max()
    perf = data["performance"][data["performance"]["review_cycle"] == current_cycle]
    cal = data["calibration"]
    hipo = data["hipo"]
    succession = data["succession"]
    feedback = data["feedback"]
    dev = data["development"]

    total_employees = len(employees)

    # Composite talent health score (0-100)
    avg_rating = perf["post_calibration_rating"].mean()
    hipo_pct = len(hipo) / total_employees
    high_risk_count = len(talent[talent["attrition_risk"] >= 0.7])
    high_risk_pct = high_risk_count / total_employees
    succession_coverage = len(succession[
        succession["readiness_level"] != "No Successor"
    ]) / len(succession) if len(succession) > 0 else 0

    health_score = int(
        (avg_rating / 5 * 30) +
        (hipo_pct * 100 * 0.25) +
        ((1 - high_risk_pct) * 25) +
        (succession_coverage * 20)
    )
    health_score = max(0, min(100, health_score))

    health_colour = (
        "#2e7d32" if health_score >= 75
        else "#f49052" if health_score >= 50
        else "#c62828"
    )
    health_label = (
        "Healthy" if health_score >= 75
        else "At Watch" if health_score >= 50
        else "At Risk"
    )

    # Page header
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Organisation Talent Health</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Executive snapshot of workforce health — '
        'performance, HiPo pipeline, flight risk, succession and development.</p>',
        unsafe_allow_html=True
    )

    # Headline metric cards
    pip_active_count = len(perf[perf["pip_status"] == "Active"])
    avg_perf = round(perf["post_calibration_rating"].mean(), 1)

    st.markdown(
        f'''<div style="display:flex; gap:12px; margin-bottom:1.5rem;">
            <div style="flex:1; background:#ffffff; border:2px solid {health_colour};
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Talent Health Score</div>
                <div style="font-family:Montserrat; font-size:36px;
                font-weight:700; color:{health_colour};">{health_score}
                <span style="font-size:16px; color:#505050;">/100</span></div>
                <div style="font-family:Montserrat; font-size:11px;
                color:{health_colour}; font-weight:600; margin-top:4px;">{health_label}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Total Workforce</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#000000;">{total_employees}</div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050; margin-top:4px;">across 6 departments</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Avg Performance</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#f49052;">{avg_perf}
                <span style="font-size:14px; color:#505050;">/5</span></div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050; margin-top:4px;">post-calibration</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Active PIPs</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#c62828;">{pip_active_count}</div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050; margin-top:4px;">underperforming</div>
            </div>
        </div>''',
        unsafe_allow_html=True
    )

    # Three-column dashboard
    col1, col2, col3 = st.columns(3)

    # Workforce composition
    with col1:
        hipos_total = len(hipo)
        high_risk_hipos = len(hipo[hipo["flight_risk"] >= 0.7])
        
        st.markdown(
            card(panel_heading(
                "HiPo Pipeline",
                "High potential talent bench strength."
            ) + f'''
            <div style="text-align:center; padding:16px 0;">
                <div style="font-family:Montserrat; font-size:42px; 
                font-weight:700; color:#f49052;">{hipos_total}</div>
                <div style="font-family:Montserrat; font-size:12px; 
                color:#505050;">HiPos identified</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#c62828; margin-top:8px;">{high_risk_hipos} at high flight risk</div>
            </div>'''),
            unsafe_allow_html=True
        )

    # Flight risk
    with col2:
        high_risk = len(talent[talent["attrition_risk"] >= 0.7])
        med_risk = len(talent[(talent["attrition_risk"] >= 0.4) & (talent["attrition_risk"] < 0.7)])
        low_risk = len(talent[talent["attrition_risk"] < 0.4])

        st.markdown(
            card(panel_heading(
                "Flight Risk",
                "Workforce attrition risk distribution."
            ) + f'''
            <div style="padding:8px 0;">
                <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
                    <span style="font-family:Montserrat; font-size:12px; color:#c62828; font-weight:600;">High</span>
                    <span style="font-family:Montserrat; font-size:14px; color:#c62828; font-weight:700;">{high_risk}</span>
                </div>
                <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
                    <span style="font-family:Montserrat; font-size:12px; color:#f49052; font-weight:600;">Medium</span>
                    <span style="font-family:Montserrat; font-size:14px; color:#f49052; font-weight:700;">{med_risk}</span>
                </div>
                <div style="display:flex; justify-content:space-between;">
                    <span style="font-family:Montserrat; font-size:12px; color:#2e7d32; font-weight:600;">Low</span>
                    <span style="font-family:Montserrat; font-size:14px; color:#2e7d32; font-weight:700;">{low_risk}</span>
                </div>
            </div>'''),
            unsafe_allow_html=True
        )

    # Succession coverage
    with col3:
        no_successor = len(succession[succession["readiness_level"] == "No Successor"])
        ready_now = len(succession[succession["readiness_level"] == "Ready Now"])
        in_pipeline = len(succession[succession["readiness_level"].isin(["1-2 Years", "3-5 Years"])])

        st.markdown(
            card(panel_heading(
                "Succession Coverage",
                "Critical role bench strength."
            ) + f'''
            <div style="padding:8px 0;">
                <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
                    <span style="font-family:Montserrat; font-size:12px; color:#2e7d32; font-weight:600;">Ready Now</span>
                    <span style="font-family:Montserrat; font-size:14px; color:#2e7d32; font-weight:700;">{ready_now}</span>
                </div>
                <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
                    <span style="font-family:Montserrat; font-size:12px; color:#f49052; font-weight:600;">In Pipeline</span>
                    <span style="font-family:Montserrat; font-size:14px; color:#f49052; font-weight:700;">{in_pipeline}</span>
                </div>
                <div style="display:flex; justify-content:space-between;">
                    <span style="font-family:Montserrat; font-size:12px; color:#c62828; font-weight:600;">No Successor</span>
                    <span style="font-family:Montserrat; font-size:14px; color:#c62828; font-weight:700;">{no_successor}</span>
                </div>
            </div>'''),
            unsafe_allow_html=True
        )

    # Calibration status
    cal_complete = len(cal[cal["calibration_status"] == "Complete"])
    cal_pending = len(cal[cal["calibration_status"] == "Pending"])
    cal_discussion = len(cal[cal["calibration_status"] == "In Discussion"])
    cal_total = len(cal)
    cal_complete_pct = round((cal_complete / cal_total) * 100, 1) if cal_total > 0 else 0

    st.markdown(
        card(panel_heading(
            "Calibration Completion",
            "Organisation-wide performance calibration status for the current cycle."
        ) + f'''
        <div style="display:flex; gap:12px;">
            <div style="flex:2; text-align:center; padding:16px; 
            background:#e8f5e9; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:36px; 
                font-weight:700; color:#2e7d32;">{cal_complete_pct}%</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">calibrated ({cal_complete} of {cal_total})</div>
            </div>
            <div style="flex:1; text-align:center; padding:16px; 
            background:#fff3e0; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:36px; 
                font-weight:700; color:#e65100;">{cal_pending}</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">pending</div>
            </div>
            <div style="flex:1; text-align:center; padding:16px; 
            background:#fcebeb; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:36px; 
                font-weight:700; color:#c62828;">{cal_discussion}</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">in discussion</div>
            </div>
        </div>'''),
        unsafe_allow_html=True
    )

    # Development ROI
    total_dev_budget = int(dev.groupby("employee_id")["development_budget_myr"].first().sum())
    completed_courses = len(dev[dev["completion_status"] == "Completed"])
    avg_dev_progress = round(dev["completion_pct"].mean(), 1)

    st.markdown(
        card(panel_heading(
            "Development Investment",
            "Organisation-wide L&D investment and uptake."
        ) + f'''
        <div style="display:flex; gap:12px;">
            <div style="flex:1; text-align:center; padding:16px; 
            background:#ffece1; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:28px; 
                font-weight:700; color:#f49052;">MYR {total_dev_budget:,}</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">annual L&D budget</div>
            </div>
            <div style="flex:1; text-align:center; padding:16px; 
            background:#e8f5e9; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:36px; 
                font-weight:700; color:#2e7d32;">{completed_courses}</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">courses completed</div>
            </div>
            <div style="flex:1; text-align:center; padding:16px; 
            background:#ffece1; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:36px; 
                font-weight:700; color:#f49052;">{avg_dev_progress}%</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">avg completion rate</div>
            </div>
        </div>'''),
        unsafe_allow_html=True
    )