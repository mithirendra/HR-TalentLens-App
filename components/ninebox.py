import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ── 9-BOX TALENT GRID ─────────────────────────────────────
def render_ninebox(data):
    role = st.session_state.user["role"]
    if role == "Manager":
        render_manager_ninebox(data)
    elif role == "HR Admin":
        render_hr_ninebox(data)
    else:
        st.warning("You do not have access to this page.")

# ── HELPER — RISK COLOUR ──────────────────────────────────
def risk_colour(risk):
    if risk >= 0.7:
        return "#c62828"
    elif risk >= 0.4:
        return "#f49052"
    else:
        return "#2e7d32"

# ── HELPER — BUILD 9-BOX PLOTLY FIGURE ───────────────────
def build_ninebox_figure(talent_df):
    fig = go.Figure()

    # Background box colours — row=performance, col=potential
    box_colours = {
        (1,1): "#fcebeb", (1,2): "#faeeda", (1,3): "#eaf3de",
        (2,1): "#faeeda", (2,2): "#faeeda", (2,3): "#eaf3de",
        (3,1): "#f1efe8", (3,2): "#faeeda", (3,3): "#eaf3de"
    }

    # Labels — perf_box is x axis, potential_box is y axis
    # perf_box 1=low, 2=mid, 3=high — left to right
    # potential_box 1=low, 2=mid, 3=high — bottom to top
    box_labels_map = {
        (1,1): "Monitor",  (2,1): "Develop",  (3,1): "Invest",
        (1,2): "Engage",   (2,2): "Core",     (3,2): "Star",
        (1,3): "Assess",   (2,3): "Maintain", (3,3): "HiPo"
    }

    # Draw background rectangles
    for (perf_col, pot_row), colour in box_colours.items():
        x0 = (perf_col - 1) * (5/3)
        x1 = perf_col * (5/3)
        y0 = (pot_row - 1) * (5/3)
        y1 = pot_row * (5/3)

        fig.add_shape(
            type="rect",
            x0=x0, y0=y0, x1=x1, y1=y1,
            fillcolor=colour,
            line=dict(color="#f0d9cc", width=1),
            layer="below"
        )

        fig.add_annotation(
            x=(x0 + x1) / 2,
            y=(y0 + y1) / 2,
            text=box_labels_map[(perf_col, pot_row)],
            showarrow=False,
            font=dict(size=11, color="#505050", family="Montserrat"),
            opacity=0.5
        )

    # Add employee dots
    for _, emp in talent_df.iterrows():
        colour = risk_colour(emp["attrition_risk"])
        risk_label = (
            "High Risk" if emp["attrition_risk"] >= 0.7
            else "Medium Risk" if emp["attrition_risk"] >= 0.4
            else "Low Risk"
        )

        fig.add_trace(go.Scatter(
            x=[emp["performance_score"]],
            y=[emp["potential_score"]],
            mode="markers+text",
            marker=dict(
                size=14,
                color=colour,
                line=dict(color="#ffffff", width=2)
            ),
            text=[emp["name"].split()[0]],
            textposition="top center",
            textfont=dict(size=9, family="Montserrat", color="#000000"),
            hovertemplate=(
                f"<b>{emp['name']}</b><br>"
                f"Role: {emp['role']}<br>"
                f"Performance: {emp['performance_score']}<br>"
                f"Potential: {emp['potential_score']}<br>"
                f"Box: {emp['box_label']}<br>"
                f"Flight Risk: {risk_label}<br>"
                f"Cost of Loss: MYR {emp['cost_of_loss_myr']:,.0f}"
                "<extra></extra>"
            ),
            showlegend=False
        ))

        fig.update_layout(
            plot_bgcolor="#ffffff",
            paper_bgcolor="#ffffff",
            height=520,
            margin=dict(l=50, r=30, t=80, b=50),
            xaxis=dict(
                title="Performance →",
                range=[-0.2, 5.2],
                showgrid=False,
                zeroline=False,
                tickfont=dict(family="Montserrat", size=11),
            ),
            yaxis=dict(
                title="Potential ↑",
                range=[-0.2, 5.2],
                showgrid=False,
                zeroline=False,
                tickfont=dict(family="Montserrat", size=11),
            ),
            font=dict(family="Montserrat"),
            title=dict(
                text=(
                    "<b style='color:#000000; font-size:16px;'>9-Box Talent Grid</b>"
                    "<br>"
                    "<span style='color:#505050; font-size:12px;'>"
                    "Green — low risk · Orange — medium · Red — high</span>"
                ),
                font=dict(family="Montserrat"),
                x=0.02,
                y=0.97,
                pad=dict(l=10, t=10)
            )
        )

    return fig
    return fig

# ── HELPER — METRIC CARDS ─────────────────────────────────
def metric_cards(total, hipo_count, high_risk, avg_perf):
    return f'''
    <div style="display:flex; gap:12px; margin-bottom:1.5rem;">
        <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
        border-radius:12px; padding:20px;">
            <div style="font-family:Montserrat; font-size:12px;
            color:#505050;">Total Employees</div>
            <div style="font-family:Montserrat; font-size:28px;
            font-weight:700; color:#000000;">{total}</div>
        </div>
        <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
        border-radius:12px; padding:20px;">
            <div style="font-family:Montserrat; font-size:12px;
            color:#505050;">HiPos</div>
            <div style="font-family:Montserrat; font-size:28px;
            font-weight:700; color:#f49052;">{hipo_count}</div>
        </div>
        <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
        border-radius:12px; padding:20px;">
            <div style="font-family:Montserrat; font-size:12px;
            color:#505050;">High Flight Risk</div>
            <div style="font-family:Montserrat; font-size:28px;
            font-weight:700; color:#c62828;">{high_risk}</div>
        </div>
        <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
        border-radius:12px; padding:20px;">
            <div style="font-family:Montserrat; font-size:12px;
            color:#505050;">Avg Performance</div>
            <div style="font-family:Montserrat; font-size:28px;
            font-weight:700; color:#000000;">{avg_perf}</div>
        </div>
    </div>'''

# ── HELPER — TEAM LIST BY BOX ─────────────────────────────
def team_list_by_box(talent_df):
    # Column headers
    box_rows = (
        '<div style="display:flex;align-items:center;gap:16px;padding:8px 0;border-bottom:1px solid #f0d9cc;font-family:Montserrat;font-size:10px;font-weight:700;color:#505050;text-transform:uppercase;letter-spacing:0.5px;">'
        '<div style="flex:2;">Employee</div>'
        '<div style="flex:1;">Box</div>'
        '<div style="flex:1;">Performance</div>'
        '<div style="flex:1;">Potential</div>'
        '<div style="flex:1;">Flight Risk</div>'
        '<div style="flex:1;">Cost of Loss</div>'
        '</div>'
    )
    
    for box in ["HiPo", "Star", "Invest", "Core", "Develop",
                "Engage", "Maintain", "Assess", "Monitor"]:
        box_members = talent_df[talent_df["box_label"] == box]
        if len(box_members) == 0:
            continue
        for _, emp in box_members.iterrows():
            colour = risk_colour(emp["attrition_risk"])
            risk_label = (
                "High Risk" if emp["attrition_risk"] >= 0.7
                else "Medium Risk" if emp["attrition_risk"] >= 0.4
                else "Low Risk"
            )
            box_rows += f'''
            <div style="display:flex; align-items:center; gap:16px;
            padding:10px 0; border-bottom:1px solid #f0d9cc;">
                <div style="flex:2;">
                    <div style="font-family:Montserrat; font-size:13px;
                    font-weight:600; color:#000000;">{emp["name"]}</div>
                    <div style="font-family:Montserrat; font-size:11px;
                    color:#505050;">{emp["role"]}</div>
                </div>
                <div style="flex:1;">
                    <span style="background:#f49052; color:white; font-size:11px;
                    font-weight:600; padding:3px 8px; border-radius:4px;
                    font-family:Montserrat;">{box}</span>
                </div>
                <div style="flex:1; font-family:Montserrat; font-size:12px;
                color:#505050;">Perf: {emp["performance_score"]}</div>
                <div style="flex:1; font-family:Montserrat; font-size:12px;
                color:#505050;">Potential: {emp["potential_score"]}</div>
                <div style="flex:1;">
                    <span style="background:{colour}; color:white; font-size:11px;
                    font-weight:600; padding:3px 8px; border-radius:4px;
                    font-family:Montserrat;">{risk_label}</span>
                </div>
                <div style="flex:1; font-family:Montserrat; font-size:12px;
                color:#505050;">MYR {emp["cost_of_loss_myr"]:,.0f}</div>
            </div>'''
    return box_rows

# ── MANAGER 9-BOX VIEW ────────────────────────────────────
def render_manager_ninebox(data):
    manager_id = st.session_state.user["employee_id"]

    # Get team members for this manager
    team = data["employees"][
        data["employees"]["manager_id"] == manager_id
    ].copy()
    team_ids = team["employee_id"].tolist()

    # Get talent grid data for team only
    team_talent = data["talent"][
        data["talent"]["employee_id"].isin(team_ids)
    ].copy()

    # Merge with employee names and roles
    team_talent = team_talent.merge(
        data["employees"][["employee_id", "name", "role", "department"]],
        on="employee_id",
        how="left"
    )

    # Page header
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Team 9-Box Talent Grid</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Performance versus potential matrix for your team. '
        'Hover over dots for details. Colour indicates flight risk.</p>',
        unsafe_allow_html=True
    )

    if len(team_talent) == 0:
        st.info("No talent grid data available for your team.")
        return

    # Metric cards
    total = len(team_talent)
    hipo_count = len(team_talent[team_talent["box_label"] == "HiPo"])
    high_risk = len(team_talent[team_talent["attrition_risk"] >= 0.7])
    avg_perf = round(team_talent["performance_score"].mean(), 1)
    st.markdown(
        metric_cards(total, hipo_count, high_risk, avg_perf),
        unsafe_allow_html=True
    )


    # Plotly chart
    fig = build_ninebox_figure(team_talent)
    st.plotly_chart(fig, width='stretch')

    # Team list
    box_rows = team_list_by_box(team_talent)
    st.markdown(
        '<div style="background:#ffffff; border:1px solid #f0d9cc; '
        'border-radius:12px; padding:20px; margin-top:1rem;">'
        '<h3 style="font-family:Montserrat; font-weight:600; font-size:16px; '
        'color:#000000; margin:0 0 4px 0;">Team Members by Box</h3>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin:0 0 16px 0;">Sorted by 9-box position with flight risk '
        'and cost of loss.</p>'
        + box_rows +
        '</div>',
        unsafe_allow_html=True
    )

# ── HR 9-BOX VIEW ─────────────────────────────────────────
def render_hr_ninebox(data):

    # Merge talent with employee data
    org_talent = data["talent"].merge(
        data["employees"][["employee_id", "name", "role", "department", "grade"]],
        on="employee_id",
        how="left"
    )

    # Page header
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Organisation 9-Box Talent Grid</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Full organisation talent grid. '
        'Filter by department to drill down.</p>',
        unsafe_allow_html=True
    )

    # Department filter
    departments = ["All Departments"] + sorted(
        org_talent["department"].unique().tolist()
    )
    selected_dept = st.selectbox(
        "Filter by department",
        departments,
        key="ninebox_dept_filter"
    )

    if selected_dept != "All Departments":
        filtered = org_talent[org_talent["department"] == selected_dept].copy()
    else:
        filtered = org_talent.copy()

    # Metric cards
    total = len(filtered)
    hipo_count = len(filtered[filtered["box_label"] == "HiPo"])
    high_risk = len(filtered[filtered["attrition_risk"] >= 0.7])
    avg_perf = round(filtered["performance_score"].mean(), 1)
    st.markdown(
        metric_cards(total, hipo_count, high_risk, avg_perf),
        unsafe_allow_html=True
    )

    # Plotly chart
    fig = build_ninebox_figure(filtered)
    st.plotly_chart(fig, width='stretch')

    # Box distribution summary
    box_order = ["HiPo", "Star", "Invest", "Core", "Develop",
                 "Engage", "Maintain", "Assess", "Monitor"]
    box_summary = filtered.groupby("box_label").agg(
        count=("employee_id", "count"),
        avg_perf=("performance_score", "mean"),
        avg_potential=("potential_score", "mean"),
        high_risk=("attrition_risk", lambda x: (x >= 0.7).sum())
    ).reset_index()
    box_summary["box_label"] = pd.Categorical(
        box_summary["box_label"], categories=box_order, ordered=True
    )
    box_summary = box_summary.sort_values("box_label")

    summary_rows = ""
    for _, row in box_summary.iterrows():
        summary_rows += f'''
        <div style="display:flex; align-items:center; gap:16px;
        padding:10px 0; border-bottom:1px solid #f0d9cc;">
            <div style="flex:1;">
                <span style="background:#f49052; color:white; font-size:11px;
                font-weight:600; padding:3px 8px; border-radius:4px;
                font-family:Montserrat;">{row["box_label"]}</span>
            </div>
            <div style="flex:1; font-family:Montserrat; font-size:13px;
            font-weight:600; color:#000000;">{int(row["count"])} employees</div>
            <div style="flex:1; font-family:Montserrat; font-size:12px;
            color:#505050;">Avg Perf: {round(row["avg_perf"], 1)}</div>
            <div style="flex:1; font-family:Montserrat; font-size:12px;
            color:#505050;">Avg Potential: {round(row["avg_potential"], 1)}</div>
            <div style="flex:1; font-family:Montserrat; font-size:12px;
            color:#c62828;">High Risk: {int(row["high_risk"])}</div>
        </div>'''

    st.markdown(
        '<div style="background:#ffffff; border:1px solid #f0d9cc; '
        'border-radius:12px; padding:20px; margin-top:1rem;">'
        '<h3 style="font-family:Montserrat; font-weight:600; font-size:16px; '
        'color:#000000; margin-bottom:4px;">Box Distribution Summary</h3>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-bottom:16px;">Headcount, average scores and flight risk '
        'per 9-box category.</p>'
        + summary_rows +
        '</div>',
        unsafe_allow_html=True
    )