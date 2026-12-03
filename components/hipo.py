import streamlit as st
import pandas as pd
import plotly.graph_objects as go


# ── HIPO PIPELINE ─────────────────────────────────────────
def render_hipo(data):
    role = st.session_state.user["role"]
    if role == "Manager":
        render_manager_hipo(data)
    elif role == "HR Admin":
        render_hr_hipo(data)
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

def readiness_badge(stage):
    colours = {
        "Identified":      "#505050",
        "In Development":  "#f49052",
        "Nearly Ready":    "#185fa5",
        "Ready Now":       "#2e7d32"
    }
    colour = colours.get(stage, "#505050")
    return (
        f'<span style="background:{colour}; color:white; font-size:11px; '
        f'font-weight:600; padding:3px 10px; border-radius:4px; '
        f'font-family:Montserrat;">{stage}</span>'
    )

def risk_colour(risk):
    if risk >= 0.7:
        return "#c62828"
    elif risk >= 0.4:
        return "#f49052"
    else:
        return "#2e7d32"


# ── MANAGER HIPO VIEW ─────────────────────────────────────
def render_manager_hipo(data):
    from components.lock import locked_section
    
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'HiPo Pipeline</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">High potential employees in your team.</p>',
        unsafe_allow_html=True
    )
    
    locked_section("HiPo Pipeline — identification criteria, acceleration programmes and readiness progression are available in the full version.")
    return
    
# ── HR HIPO VIEW ──────────────────────────────────────────
def render_hr_hipo(data):
    from components.lock import locked_section
    
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Organisation HiPo Pipeline</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Full HiPo pool across the organisation.</p>',
        unsafe_allow_html=True
    )
    
    locked_section("Organisation HiPo Pipeline — distribution by department, readiness pipeline and retention alerts are available in the full version.")
    return

