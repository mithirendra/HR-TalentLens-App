import streamlit as st
import pandas as pd


# ── SUCCESSION ────────────────────────────────────────────
def render_succession(data):
    role = st.session_state.user["role"]
    if role == "HR Admin":
        render_hr_succession(data)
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

def readiness_badge(level):
    colours = {
        "Ready Now":     "#2e7d32",
        "1-2 Years":     "#f49052",
        "3-5 Years":     "#e65100",
        "No Successor":  "#c62828"
    }
    colour = colours.get(level, "#505050")
    return (
        f'<span style="background:{colour}; color:white; font-size:11px; '
        f'font-weight:600; padding:3px 10px; border-radius:4px; '
        f'font-family:Montserrat;">{level}</span>'
    )

def risk_colour(risk):
    if risk >= 0.7:
        return "#c62828"
    elif risk >= 0.4:
        return "#f49052"
    else:
        return "#2e7d32"


# ── HR SUCCESSION VIEW ────────────────────────────────────
def render_hr_succession(data):
    from components.lock import locked_section
    
    st.markdown(
        '<h2 style="font-family:Montserrat; font-weight:700; color:#000000;">'
        'Critical Role Succession</h2>'
        '<p style="font-family:Montserrat; font-size:12px; color:#505050; '
        'margin-top:-12px;">Succession coverage for critical roles.</p>',
        unsafe_allow_html=True
    )
    
    locked_section("Critical Role Succession — bench strength, readiness scoring and business continuity risks are available in the full version.")
    return