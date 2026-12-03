import streamlit as st
import pandas as pd
from datetime import date


# ── BOARD REPORT ──────────────────────────────────────────
def render_board(data):
    role = st.session_state.user["role"]
    if role == "HR Admin":
        render_hr_board(data)
    else:
        st.warning("You do not have access to this page.")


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


# ── HR BOARD REPORT ───────────────────────────────────────
def render_hr_board(data):
    employees = data["employees"]
    talent = data["talent"]
    current_cycle = data["performance"]["review_cycle"].max()
    perf = data["performance"][data["performance"]["review_cycle"] == current_cycle]
    cal = data["calibration"]
    hipo = data["hipo"]
    succession = data["succession"]
    dev = data["development"]
    marketplace = data["marketplace"]

    total_employees = len(employees)
    today = date.today().strftime("%d %B %Y")

    # Composite talent health score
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
        f'<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        f'Board Talent Review</h2>'
        f'<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        f'margin-top:-12px;">Executive summary of workforce health, talent pipeline, '
        f'succession and investment. Prepared {today} · {current_cycle} cycle.</p>',
        unsafe_allow_html=True
    )

    # Executive summary panel
    st.markdown(
        card(panel_heading(
            "Executive Summary",
            "One-page overview of organisational talent health."
        ) + f'''
        <div style="display:flex; gap:20px; align-items:center; padding:12px 0;">
            <div style="flex:1; text-align:center; padding:20px; 
            background:#fffbf8; border:2px solid {health_colour}; border-radius:12px;">
                <div style="font-family:Montserrat; font-size:48px; 
                font-weight:700; color:{health_colour};">{health_score}</div>
                <div style="font-family:Montserrat; font-size:12px; 
                color:#505050;">Talent Health Score / 100</div>
                <div style="font-family:Montserrat; font-size:14px; 
                font-weight:600; color:{health_colour}; margin-top:6px;">{health_label}</div>
            </div>
            <div style="flex:3; font-family:Montserrat; font-size:13px; 
            color:#505050; line-height:1.8;">
                <ul style="margin:0; padding-left:20px;">
                    <li><strong>Workforce:</strong> {total_employees} employees across 6 departments.</li>
                    <li><strong>Performance:</strong> Average rating {round(avg_rating, 1)}/5 post-calibration.</li>
                    <li><strong>HiPo pipeline:</strong> {len(hipo)} identified ({round(hipo_pct*100, 1)}% of workforce).</li>
                    <li><strong>Flight risk:</strong> {high_risk_count} employees at high attrition risk ({round(high_risk_pct*100, 1)}%).</li>
                    <li><strong>Succession coverage:</strong> {round(succession_coverage*100, 1)}% of critical roles have identified successors.</li>
                </ul>
            </div>
        </div>'''),
        unsafe_allow_html=True
    )

    # Key metrics grid
    pip_count = len(perf[perf["pip_status"] == "Active"])
    ready_now_successors = len(succession[succession["readiness_level"] == "Ready Now"])
    no_successor_roles = succession[succession["readiness_level"] == "No Successor"]["critical_role"].nunique()
    cal_complete_pct = round(
        (len(cal[cal["calibration_status"] == "Complete"]) / len(cal)) * 100, 1
    ) if len(cal) > 0 else 0

    st.markdown(
        f'''<div style="display:grid; grid-template-columns:repeat(4, 1fr); gap:12px; margin-bottom:1.5rem;">
            <div style="background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Active PIPs</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#c62828;">{pip_count}</div>
            </div>
            <div style="background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Ready Now Successors</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#2e7d32;">{ready_now_successors}</div>
            </div>
            <div style="background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Critical Roles at Risk</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#c62828;">{no_successor_roles}</div>
            </div>
            <div style="background:#ffffff; border:1px solid #f0d9cc;
            border-radius:12px; padding:20px;">
                <div style="font-family:Montserrat; font-size:12px;
                color:#505050;">Calibration Done</div>
                <div style="font-family:Montserrat; font-size:28px;
                font-weight:700; color:#f49052;">{cal_complete_pct}%</div>
            </div>
        </div>''',
        unsafe_allow_html=True
    )

    # Key risks
    risks = []
    if no_successor_roles > 0:
        risks.append(f"<strong>{no_successor_roles} critical role(s) have no identified successor</strong> — business continuity risk")
    if high_risk_count > total_employees * 0.15:
        risks.append(f"<strong>{high_risk_count} employees at high flight risk</strong> ({round(high_risk_pct*100, 1)}% of workforce) — above 15% threshold")
    high_risk_hipos = len(hipo[hipo["flight_risk"] >= 0.7])
    if high_risk_hipos > 0:
        risks.append(f"<strong>{high_risk_hipos} HiPo(s) at high flight risk</strong> — urgent retention action required")
    if pip_count > 5:
        risks.append(f"<strong>{pip_count} active PIP cases</strong> — above healthy threshold, review hiring and onboarding")
    if cal_complete_pct < 80:
        risks.append(f"<strong>Calibration only {cal_complete_pct}% complete</strong> — cycle closure at risk")

    risks_html = ""
    if len(risks) > 0:
        for r in risks:
            risks_html += f'<div style="padding:10px 0;border-bottom:1px solid #f0d9cc;font-family:Montserrat;font-size:13px;color:#505050;">🔴 {r}</div>'
    else:
        risks_html = '<p style="font-family:Montserrat;font-size:13px;color:#2e7d32;">No material risks identified this cycle.</p>'

    st.markdown(
        card(panel_heading(
            "Key Risks for Board Attention",
            "Material risks requiring Board awareness or action."
        ) + risks_html),
        unsafe_allow_html=True
    )

    # Key wins
    wins = []
    if ready_now_successors >= 3:
        wins.append(f"<strong>{ready_now_successors} Ready Now successors</strong> identified — strong succession bench")
    if len(hipo) >= total_employees * 0.15:
        wins.append(f"<strong>{len(hipo)} HiPos identified</strong> ({round(hipo_pct*100, 1)}% of workforce) — healthy talent pipeline")
    if cal_complete_pct >= 80:
        wins.append(f"<strong>Calibration {cal_complete_pct}% complete</strong> — cycle on track")
    completed_courses = len(dev[dev["completion_status"] == "Completed"])
    if completed_courses >= total_employees:
        wins.append(f"<strong>{completed_courses} courses completed</strong> — strong L&D uptake")
    marketplace_active = len(marketplace[
        marketplace["participation_status"].isin(["In Progress", "Completed"])
    ])
    if marketplace_active > 0:
        wins.append(f"<strong>{marketplace_active} active marketplace engagements</strong> — employees seeking growth")

    wins_html = ""
    if len(wins) > 0:
        for w in wins:
            wins_html += f'<div style="padding:10px 0;border-bottom:1px solid #f0d9cc;font-family:Montserrat;font-size:13px;color:#505050;">🟢 {w}</div>'
    else:
        wins_html = '<p style="font-family:Montserrat;font-size:13px;color:#505050;">No significant wins to highlight this cycle.</p>'

    st.markdown(
        card(panel_heading(
            "Key Wins",
            "Positive indicators and achievements to recognise."
        ) + wins_html),
        unsafe_allow_html=True
    )

    # Priority actions
    actions_html = ""
    if no_successor_roles > 0:
        actions_html += '<div style="padding:10px 0;border-bottom:1px solid #f0d9cc;font-family:Montserrat;font-size:13px;color:#505050;"><strong>1. Succession planning sprint</strong> — identify successors for critical roles without bench coverage.</div>'
    if high_risk_hipos > 0:
        actions_html += '<div style="padding:10px 0;border-bottom:1px solid #f0d9cc;font-family:Montserrat;font-size:13px;color:#505050;"><strong>2. HiPo retention action</strong> — targeted retention conversations with at-risk HiPos.</div>'
    if cal_complete_pct < 90:
        actions_html += '<div style="padding:10px 0;border-bottom:1px solid #f0d9cc;font-family:Montserrat;font-size:13px;color:#505050;"><strong>3. Close calibration cycle</strong> — chase pending managers to complete ratings.</div>'
    actions_html += '<div style="padding:10px 0;border-bottom:1px solid #f0d9cc;font-family:Montserrat;font-size:13px;color:#505050;"><strong>4. Review development ROI</strong> — ensure L&D investment aligns with HiPo and succession priorities.</div>'
    actions_html += '<div style="padding:10px 0;font-family:Montserrat;font-size:13px;color:#505050;"><strong>5. Prepare next cycle briefing</strong> — Board update on trends and action outcomes.</div>'

    st.markdown(
        card(panel_heading(
            "Priority Actions — Next 90 Days",
            "Top priorities for HR leadership and Board follow-up."
        ) + actions_html),
        unsafe_allow_html=True
    )