import streamlit as st
import pandas as pd
import plotly.graph_objects as go


# ── CALIBRATION ───────────────────────────────────────────
def render_calibration(data):
    role = st.session_state.user["role"]
    if role == "Manager":
        render_manager_calibration(data)
    elif role == "HR Admin":
        render_hr_calibration(data)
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

def rating_colour(rating):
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

def status_badge(status):
    colours = {
        "Complete":      "#2e7d32",
        "Pending":       "#f49052",
        "In Discussion": "#e65100"
    }
    colour = colours.get(status, "#505050")
    return (
        f'<span style="background:{colour}; color:white; font-size:11px; '
        f'font-weight:600; padding:3px 10px; border-radius:4px; '
        f'font-family:Montserrat;">{status}</span>'
    )


# ── MANAGER CALIBRATION VIEW ──────────────────────────────
def render_manager_calibration(data):
    from components.lock import locked_section
    
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Performance Calibration</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Review proposed vs calibrated ratings for your team.</p>',
        unsafe_allow_html=True
    )
    
    locked_section("Performance Calibration — bias detection, flagged items and rating distribution are available in the full version.")
    return
    

# ── HR CALIBRATION VIEW ───────────────────────────────────
def render_hr_calibration(data):
    from components.lock import locked_section
    
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Organisation Calibration</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Organisation-wide calibration status and bias detection.</p>',
        unsafe_allow_html=True
    )
    
    locked_section("Organisation Calibration — bias alerts, forced ranking and audit trail are available in the full version.")
    return