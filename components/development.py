import streamlit as st
import pandas as pd
import plotly.graph_objects as go


# ── DEVELOPMENT ───────────────────────────────────────────
# Router — renders view based on logged in role
def render_development(data):
    role = st.session_state.user["role"]
    if role == "Employee":
        render_employee_development(data)
    elif role == "Manager":
        render_manager_development(data)
    elif role == "HR Admin":
        render_hr_development(data)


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

def status_badge(status):
    colours = {
        "Completed":    "#2e7d32",
        "In Progress":  "#f49052",
        "Not Started":  "#c62828"
    }
    colour = colours.get(status, "#505050")
    return (
        f'<span style="background:{colour}; color:white; font-size:11px; '
        f'font-weight:600; padding:3px 10px; border-radius:4px; '
        f'font-family:Montserrat;">{status}</span>'
    )

def progress_colour(pct):
    if pct >= 75:
        return "#2e7d32"
    elif pct >= 40:
        return "#f49052"
    else:
        return "#c62828"


# ── EMPLOYEE DEVELOPMENT VIEW ─────────────────────────────
def render_employee_development(data):
    from components.lock import locked_section
    
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'My Development Plan</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Personalised courses recommended for your role and career path.</p>',
        unsafe_allow_html=True
    )
    
    locked_section("My Development Plan — personalised course recommendations, career readiness timeline and mentoring focus areas are available in the full version.")
    return


# ── MANAGER DEVELOPMENT VIEW ──────────────────────────────
def render_manager_development(data):
    from components.lock import locked_section
    
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Team Development</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Development plans and course progress across your team.</p>',
        unsafe_allow_html=True
    )
    
    locked_section("Team Development — course completion tracking, skills being built and delivery mode mix are available in the full version.")
    return
    
    
# ── HR DEVELOPMENT VIEW ───────────────────────────────────
def render_hr_development(data):
    from components.lock import locked_section
    
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Organisation Development ROI</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">L&D investment, completion rates and skills across the organisation.</p>',
        unsafe_allow_html=True
    )
    
    locked_section("Development ROI — organisation-wide L&D investment, skills tracking and completion status are available in the full version.")
    return
