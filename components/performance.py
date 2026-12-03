import streamlit as st
import pandas as pd
import plotly.graph_objects as go


# ── PERFORMANCE ───────────────────────────────────────────
# Router — renders view based on logged in role
def render_performance(data):
    role = st.session_state.user["role"]
    if role == "Employee":
        render_employee_performance(data)
    elif role == "Manager":
        render_manager_performance(data)
    elif role == "HR Admin":
        render_hr_performance(data)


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
    # 5-tier colour mapping — strict thresholds matching corporate practice
    if rating >= 5.0:
        return "#1b5e20"   # 5 Exceptional — dark green
    elif rating >= 4.0:
        return "#2e7d32"   # 4 Exceeds — green
    elif rating >= 3.0:
        return "#f49052"   # 3 Meets — orange
    elif rating >= 2.0:
        return "#e65100"   # 2 Partially Meets — red
    else:
        return "#c62828"   # 1 Below — dark red

def pip_badge(status, is_current=False):
    # Only current year can show Active or Completed
    # All older cycles show as Closed (if there was a PIP) or No PIP
    if not is_current and status in ["Active", "Completed"]:
        label = "Closed"
        colour = "#505050"
        text_colour = "#ffffff"
    elif status == "Active":
        label = "Active"
        colour = "#c62828"
        text_colour = "#ffffff"
    elif status == "Completed":
        label = "Completed"
        colour = "#2e7d32"
        text_colour = "#ffffff"
    else:
        label = "No PIP"
        colour = "#e0e0e0"
        text_colour = "#505050"
    
    return (
        f'<span style="background:{colour}; color:{text_colour}; '
        f'font-size:11px; font-weight:600; padding:3px 10px; '
        f'border-radius:4px; font-family:Montserrat;">{label}</span>'
    )


# ── EMPLOYEE PERFORMANCE VIEW ─────────────────────────────
def render_employee_performance(data):
    emp_id = st.session_state.user["employee_id"]

    # Filter performance records for this employee
    emp_perf = data["performance"][
        data["performance"]["employee_id"] == emp_id
    ].copy()

    # Page header
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'My Performance Review</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Current and historical annual performance reviews '
        'with competency ratings, manager comments and trend analysis.</p>',
        unsafe_allow_html=True
    )

    if len(emp_perf) == 0:
        st.info("No performance data available.")
        return

    # Sort cycles — current year last
    emp_perf = emp_perf.sort_values("review_cycle").reset_index(drop=True)
    current = emp_perf.iloc[-1]
    current_cycle = current["review_cycle"]

    # Metric cards — current cycle
    st.markdown(
        f'''<div style="display:flex; gap:12px; margin-bottom:1.5rem;">
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Current Review Cycle</div>
                <div style="font-family:Montserrat; font-size:22px;
                font-weight:700; color:#000000;">{current_cycle}</div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Pre-Calibration</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#505050;">{current["pre_calibration_rating"]}
                <span style="font-size:14px; font-weight:400;
                color:#505050;">/5</span></div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Final Rating</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:{rating_colour(current["post_calibration_rating"])};">
                {current["post_calibration_rating"]}
                <span style="font-size:14px; font-weight:400;
                color:#505050;">/5</span></div>
            </div>
            <div style="flex:1; background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">PIP Status</div>
                <div style="font-family:Montserrat; font-size:14px;
                font-weight:700; margin-top:12px;">{pip_badge(current["pip_status"], is_current=True)}</div>
            </div>
        </div>''',
        unsafe_allow_html=True
    )

    # Rating scale legend
    st.markdown(
        '''<div style="font-family:Montserrat; margin:0 0 1.5rem 0; 
        padding:12px 18px; background:#ffffff; border:1px solid #f0d9cc; 
        border-radius:12px; display:flex; align-items:center; gap:16px; 
        flex-wrap:nowrap; overflow-x:auto;">
            <div style="font-size:12px; font-weight:700; color:#000000; 
            white-space:nowrap;">Rating Scale:</div>
            <div style="display:flex; align-items:center; gap:6px; white-space:nowrap;">
                <span style="background:#c62828; color:white; font-size:12px; 
                font-weight:700; padding:2px 8px; border-radius:4px;">1</span>
                <span style="font-size:12px; color:#505050;">Below</span>
            </div>
            <div style="color:#f0d9cc; font-weight:700;">|</div>
            <div style="display:flex; align-items:center; gap:6px; white-space:nowrap;">
                <span style="background:#e65100; color:white; font-size:12px; 
                font-weight:700; padding:2px 8px; border-radius:4px;">2</span>
                <span style="font-size:12px; color:#505050;">Partially Meets</span>
            </div>
            <div style="color:#f0d9cc; font-weight:700;">|</div>
            <div style="display:flex; align-items:center; gap:6px; white-space:nowrap;">
                <span style="background:#f49052; color:white; font-size:12px; 
                font-weight:700; padding:2px 8px; border-radius:4px;">3</span>
                <span style="font-size:12px; color:#505050;">Meets</span>
            </div>
            <div style="color:#f0d9cc; font-weight:700;">|</div>
            <div style="display:flex; align-items:center; gap:6px; white-space:nowrap;">
                <span style="background:#2e7d32; color:white; font-size:12px; 
                font-weight:700; padding:2px 8px; border-radius:4px;">4</span>
                <span style="font-size:12px; color:#505050;">Exceeds</span>
            </div>
            <div style="color:#f0d9cc; font-weight:700;">|</div>
            <div style="display:flex; align-items:center; gap:6px; white-space:nowrap;">
                <span style="background:#1b5e20; color:white; font-size:12px; 
                font-weight:700; padding:2px 8px; border-radius:4px;">5</span>
                <span style="font-size:12px; color:#505050;">Exceptional</span>
            </div>
        </div>''',
        unsafe_allow_html=True
    )

    # Current cycle competency breakdown
    competencies = ["Communication", "Leadership", "Technical Skills",
                    "Collaboration", "Problem Solving", "Delivery"]

    comp_rows = ""
    for comp in competencies:
        score = current[comp]
        bar_pct = round((score / 5) * 100)
        colour = rating_colour(score)
        comp_rows += f'''
        <div style="display:flex; align-items:center; gap:16px;
        padding:10px 0; border-bottom:1px solid #f0d9cc;">
            <div style="flex:2; font-family:Montserrat; font-size:13px;
            font-weight:600; color:#000000;">{comp}</div>
            <div style="flex:4;">
                <div style="background:#f0d9cc; border-radius:6px; height:10px;">
                    <div style="background:{colour}; width:{bar_pct}%;
                    height:10px; border-radius:6px;"></div>
                </div>
            </div>
            <div style="flex:1; font-family:Montserrat; font-size:16px;
            font-weight:700; color:{colour}; text-align:right;">{score}</div>
        </div>'''

    st.markdown(
        card(panel_heading(
            f"Competency Ratings · {current_cycle}",
            "Your competency ratings for the current review cycle. Scores are post-calibration."
        ) + comp_rows),
        unsafe_allow_html=True
    )

    # Manager comment
    st.markdown(
        card(panel_heading(
            "Manager Comment",
            f"Written feedback from your manager for {current_cycle}."
        ) + f'''
        <div style="font-family:Montserrat; font-size:14px; color:#505050;
        font-style:italic; padding:12px; background:#fffbf8;
        border-left:3px solid #f49052; border-radius:4px;">
        "{current["manager_comment"]}"
        </div>'''),
        unsafe_allow_html=True
    )

    # Historical trend chart
    fig = go.Figure()

    # Line for post calibration rating over cycles
    fig.add_trace(go.Scatter(
        x=emp_perf["review_cycle"],
        y=emp_perf["post_calibration_rating"],
        mode="lines+markers",
        name="Final Rating",
        line=dict(color="#f49052", width=3),
        marker=dict(size=10, color="#f49052"),
        hovertemplate="<b>%{x}</b><br>Final Rating: %{y}<extra></extra>"
    ))

    # Line for pre calibration rating
    fig.add_trace(go.Scatter(
        x=emp_perf["review_cycle"],
        y=emp_perf["pre_calibration_rating"],
        mode="lines+markers",
        name="Pre-Calibration",
        line=dict(color="#505050", width=2, dash="dot"),
        marker=dict(size=8, color="#505050"),
        hovertemplate="<b>%{x}</b><br>Pre-Calibration: %{y}<extra></extra>"
    ))

    fig.update_layout(
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        height=350,
        margin=dict(l=50, r=30, t=60, b=50),
        xaxis=dict(
            title="Review Cycle",
            showgrid=False,
            tickfont=dict(family="Montserrat", size=11),
        ),
        yaxis=dict(
            title="Rating",
            range=[0, 5.2],
            showgrid=True,
            gridcolor="#f0d9cc",
            tickfont=dict(family="Montserrat", size=11),
        ),
        font=dict(family="Montserrat"),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        title=dict(
            text=(
                "<b style='color:#000000; font-size:16px;'>Performance Trend</b>"
                "<br>"
                "<span style='color:#505050; font-size:12px;'>"
                "Your rating trend across the past 5 annual review cycles.</span>"
            ),
            font=dict(family="Montserrat"),
            x=0.02,
            y=0.97,
            pad=dict(l=10, t=10)
        )
    )

    st.plotly_chart(fig, width='stretch')

    # Historical review table
    # Historical review table
    # Identify current cycle (most recent) for PIP display logic
    current_cycle_name = emp_perf["review_cycle"].iloc[-1]
    
    history_rows = ""
    for _, row in emp_perf.iloc[::-1].iterrows():  # Most recent first
        colour = rating_colour(row["post_calibration_rating"])
        is_current = (row["review_cycle"] == current_cycle_name)
        history_rows += f'''
        <div style="display:flex; align-items:center; gap:16px;
        padding:12px 0; border-bottom:1px solid #f0d9cc;">
            <div style="flex:1; font-family:Montserrat; font-size:13px;
            font-weight:600; color:#000000;">{row["review_cycle"]}</div>
            <div style="flex:1; font-family:Montserrat; font-size:12px;
            color:#505050;">Pre: {row["pre_calibration_rating"]}</div>
            <div style="flex:1; font-family:Montserrat; font-size:16px;
            font-weight:700; color:{colour};">{row["post_calibration_rating"]}</div>
            <div style="flex:1;">{pip_badge(row["pip_status"], is_current=is_current)}</div>
            <div style="flex:4; font-family:Montserrat; font-size:12px;
            color:#505050; font-style:italic;">"{row["manager_comment"]}"</div>
        </div>'''

    st.markdown(
        card(panel_heading(
            "Review History",
            "All past performance reviews with ratings, PIP status and manager comments."
        ) + history_rows),
        unsafe_allow_html=True
    )


# ── MANAGER PERFORMANCE VIEW ──────────────────────────────
def render_manager_performance(data):
    st.write("Manager Performance — coming soon.")


# ── HR PERFORMANCE VIEW ───────────────────────────────────
def render_hr_performance(data):
    st.write("HR Performance — coming soon.")