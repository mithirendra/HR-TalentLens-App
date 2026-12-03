import streamlit as st
import pandas as pd

# ── 360 DEGREE FEEDBACK ───────────────────────────────────
def render_feedback(data):
    role = st.session_state.user["role"]
    if role == "Employee":
        render_employee_feedback(data)
    elif role == "Manager":
        render_manager_feedback(data)


# ── HELPER FUNCTIONS ──────────────────────────────────────
def sentiment_badge(sentiment):
    colours = {
        "Positive": "#2e7d32",
        "Neutral":  "#e65100",
        "Negative": "#c62828"
    }
    colour = colours.get(sentiment, "#505050")
    return (
        f'<span style="background:{colour}; color:white; font-size:11px; '
        f'font-weight:600; padding:3px 8px; border-radius:4px; '
        f'font-family:Montserrat;">{sentiment}</span>'
    )

def card(content):
    return (
        f'<div style="background:#ffffff; border:1px solid #f0d9cc; '
        f'border-radius:12px; padding:20px; margin-bottom:1rem;">'
        f'{content}</div>'
    )

def panel_heading(title, subtitle):
    return (
        f'<h3 style="font-family:Montserrat; font-weight:600; font-size:16px; '
        f'color:#000000; margin-bottom:4px;">{title}</h3>'
        f'<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        f'margin-bottom:16px;">{subtitle}</p>'
    )

# ── EMPLOYEE FEEDBACK VIEW ────────────────────────────────
def render_employee_feedback(data):
    emp_id = st.session_state.user["employee_id"]

    # Filter feedback received by this employee
    emp_feedback = data["feedback"][
        data["feedback"]["employee_id"] == emp_id
    ].copy()

    # Page header
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'My 360 Feedback</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Feedback received from your manager, peers, '
        'direct reports and self assessment.</p>',
        unsafe_allow_html=True
    )

    if len(emp_feedback) == 0:
        st.info("No feedback received yet for this review cycle.")
        return

    # Metric cards
    total_raters = len(emp_feedback)
    avg_score = round(emp_feedback["avg_score"].mean(), 1)
    positive = len(emp_feedback[emp_feedback["sentiment"] == "Positive"])
    negative = len(emp_feedback[emp_feedback["sentiment"] == "Negative"])

    st.markdown(
        f'''<div style="display:flex; gap:12px; margin-bottom:1.5rem;">
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Total Raters</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#000000;">{total_raters}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Overall Score</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#f49052;">{avg_score}
                <span style="font-size:14px; font-weight:400; 
                color:#505050;">/10</span></div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Positive</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#2e7d32;">{positive}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Needs Attention</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#c62828;">{negative}</div>
            </div>
        </div>''',
        unsafe_allow_html=True
    )

    # Score by rater type
    rater_rows = ""
    for rater_type in ["Manager", "Peer", "Direct Report", "Self"]:
        rater_data = emp_feedback[emp_feedback["rater_type"] == rater_type]
        if len(rater_data) == 0:
            continue
        score = round(rater_data["avg_score"].mean(), 1)
        count = len(rater_data)

        # Score bar width out of 5
        # Scale bar to 1-10
        bar_pct = round((score / 10) * 100)
        if score >= 9.0:
            bar_colour = "#2e7d32"
        elif score >= 7.0:
            bar_colour = "#f49052"
        else:
            bar_colour = "#c62828"

        rater_rows += f'''
        <div style="display:flex; align-items:center; gap:16px;
        padding:12px 0; border-bottom:1px solid #f0d9cc;">
            <div style="flex:2; font-family:Montserrat; font-size:13px;
            font-weight:600; color:#000000;">{rater_type}</div>
            <div style="flex:1; font-family:Montserrat; font-size:12px;
            color:#505050;">{count} rater(s)</div>
            <div style="flex:3;">
                <div style="background:#f0d9cc; border-radius:6px; height:10px;">
                    <div style="background:{bar_colour}; width:{bar_pct}%;
                    height:10px; border-radius:6px;"></div>
                </div>
            </div>
            <div style="flex:1; font-family:Montserrat; font-size:16px;
            font-weight:700; color:#000000; text-align:right;">{score}</div>
        </div>'''

    st.markdown(
        card(panel_heading(
            "Score by Rater Type",
            "How different groups rated you across all competencies."
        ) + rater_rows),
        unsafe_allow_html=True
    )

    # Feedback comments
    comments_html = ""
    for _, row in emp_feedback.iterrows():
        comments_html += f'''
        <div style="padding:12px 0; border-bottom:1px solid #f0d9cc;">
            <div style="display:flex; justify-content:space-between;
            align-items:center; margin-bottom:6px;">
                <span style="font-family:Montserrat; font-size:12px;
                font-weight:600; color:#000000;">{row["rater_type"]}</span>
                {sentiment_badge(row["sentiment"])}
            </div>
            <div style="font-family:Montserrat; font-size:13px;
            color:#505050; font-style:italic;">"{row["comment"]}"</div>
        </div>'''

    st.markdown(
        card(panel_heading(
            "Feedback Comments",
            "Written feedback from your raters. Themes are analysed automatically."
        ) + comments_html),
        unsafe_allow_html=True
    )

def render_manager_feedback(data):
    manager_id = st.session_state.user["employee_id"]

    # Get all employees who report to this manager
    team = data["employees"][
        data["employees"]["manager_id"] == manager_id
    ].copy()
    team_ids = team["employee_id"].tolist()

    # Filter feedback for team members only
    team_feedback = data["feedback"][
        data["feedback"]["employee_id"].isin(team_ids)
    ].copy()

    # Page header
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Team 360 Feedback</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">360 degree feedback summary for your team. '
        'Scores are aggregated across all rater types.</p>',
        unsafe_allow_html=True
    )

    if len(team_feedback) == 0:
        st.info("No feedback data available for your team.")
        return

    # Metric cards
    avg_score = round(team_feedback["avg_score"].mean(), 1)
    positive = len(team_feedback[team_feedback["sentiment"] == "Positive"])
    neutral = len(team_feedback[team_feedback["sentiment"] == "Neutral"])
    negative = len(team_feedback[team_feedback["sentiment"] == "Negative"])

    st.markdown(
        f'''<div style="display:flex; gap:12px; margin-bottom:1.5rem;">
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Team Size</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#000000;">{len(team)}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Neutral</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#e65100;">{neutral}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Positive</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#2e7d32;">{positive}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Needs Attention</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#c62828;">{negative}</div>
            </div>
        </div>''',
        unsafe_allow_html=True
    )

    # Column headers
    header_row = (
        '<div style="display:flex;align-items:center;gap:16px;padding:8px 0;border-bottom:1px solid #f0d9cc;font-family:Montserrat;font-size:10px;font-weight:700;color:#505050;text-transform:uppercase;letter-spacing:0.5px;">'
        '<div style="flex:2;">Employee</div>'
        '<div style="flex:1;">Raters</div>'
        '<div style="flex:2;">Dominant Sentiment</div>'
        '<div style="flex:3;text-align:right;">Sentiment Breakdown</div>'
        '</div>'
    )

    # Team feedback summary — one row per employee
    team_rows = ""
    for emp_id in team_ids:
        emp_data = data["employees"][
            data["employees"]["employee_id"] == emp_id
        ]
        if len(emp_data) == 0:
            continue

        emp_name = emp_data.iloc[0]["name"]
        emp_role = emp_data.iloc[0]["role"]
        emp_feedback = team_feedback[
            team_feedback["employee_id"] == emp_id
        ]

        if len(emp_feedback) == 0:
            continue

        score = round(emp_feedback["avg_score"].mean(), 1)
        rater_count = len(emp_feedback)

        pos = len(emp_feedback[emp_feedback["sentiment"] == "Positive"])
        neu = len(emp_feedback[emp_feedback["sentiment"] == "Neutral"])
        neg = len(emp_feedback[emp_feedback["sentiment"] == "Negative"])

        if score >= 9.0:
            score_colour = "#2e7d32"
        elif score >= 7.0:
            score_colour = "#f49052"
        else:
            score_colour = "#c62828"

        bar_pct = round((score / 10) * 100)

        # Determine dominant sentiment (most common rater classification)
        sentiment_counts = {"Positive": pos, "Neutral": neu, "Negative": neg}
        dominant = max(sentiment_counts, key=sentiment_counts.get)
        
        dom_colours = {
            "Positive": "#2e7d32",
            "Neutral":  "#e65100",
            "Negative": "#c62828"
        }
        dom_colour = dom_colours[dominant]

        team_rows += f'''
        <div style="display:flex; align-items:center; gap:16px;
        padding:12px 0; border-bottom:1px solid #f0d9cc;">
            <div style="flex:2;">
                <div style="font-family:Montserrat; font-size:13px;
                font-weight:600; color:#000000;">{emp_name}</div>
                <div style="font-family:Montserrat; font-size:11px;
                color:#505050;">{emp_role}</div>
            </div>
            <div style="flex:1; font-family:Montserrat; font-size:12px;
            color:#505050;">{rater_count} raters</div>
            <div style="flex:2;">
                <span style="background:{dom_colour}; color:white; 
                font-family:Montserrat; font-size:13px; font-weight:700; 
                padding:6px 14px; border-radius:6px;">{dominant}</span>
            </div>
            <div style="flex:3; display:flex; gap:6px; justify-content:flex-end;">
                <span style="background:#2e7d32; color:white; font-size:10px;
                font-weight:600; padding:2px 8px; border-radius:4px;">{pos} Positive</span>
                <span style="background:#e65100; color:white; font-size:10px;
                font-weight:600; padding:2px 8px; border-radius:4px;">{neu} Neutral</span>
                <span style="background:#c62828; color:white; font-size:10px;
                font-weight:600; padding:2px 8px; border-radius:4px;">{neg} Negative</span>
            </div>
        </div>'''

    st.markdown(
        card(panel_heading(
            "Team Feedback Summary",
            "Aggregated 360 scores per team member. Sentiment badges show positive, neutral and negative feedback counts."
        ) + header_row + team_rows),
        unsafe_allow_html=True
    )

    # Bias detection alert
    bias_alerts = ""
    for emp_id in team_ids:
        emp_feedback = team_feedback[team_feedback["employee_id"] == emp_id]
        manager_score = emp_feedback[
            emp_feedback["rater_type"] == "Manager"
        ]["avg_score"].mean()
        peer_score = emp_feedback[
            emp_feedback["rater_type"] == "Peer"
        ]["avg_score"].mean()

        if pd.isna(manager_score) or pd.isna(peer_score):
            continue

        divergence = abs(manager_score - peer_score)
        if divergence >= 2.0:
            emp_name = data["employees"][
                data["employees"]["employee_id"] == emp_id
            ].iloc[0]["name"]
            bias_alerts += f'''
            <div style="padding:10px 0; border-bottom:1px solid #f0d9cc;">
                <div style="font-family:Montserrat; font-size:13px;
                font-weight:600; color:#c62828;">{emp_name}</div>
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Manager score {round(manager_score,1)} vs 
                Peer score {round(peer_score,1)} — 
                divergence of {round(divergence,1)} points. Review recommended.</div>
            </div>'''

    if bias_alerts:
        st.markdown(
            card(panel_heading(
                "Bias Detection Alerts",
                "Employees where manager ratings diverge significantly from peer ratings by 2 or more points."
            ) + bias_alerts),
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            card(panel_heading(
                "Bias Detection Alerts",
                "Employees where manager ratings diverge significantly from peer ratings by 2 or more points."
            ) + '<p style="font-family:Montserrat; font-size:13px; color:#2e7d32;">No significant bias detected in this review cycle.</p>'),
            unsafe_allow_html=True
        )
