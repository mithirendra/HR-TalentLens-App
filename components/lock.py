# components/lock.py
import streamlit as st
import base64


def load_logo(path="assets/mitma_logo_color.png"):
    """Load Mitma logo as base64 for inline HTML rendering."""
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return ""


def locked_section(description="This feature is available in the full version of TalentLens."):
    """Render a Full Version Only lock notice with logo and CTAs."""
    lock_logo = load_logo("assets/mitma_logo_color.png")
    logo = (
        f'<div style="margin:16px 0;">'
        f'<a href="https://mitmaconsulting.framer.ai" target="_blank">'
        f'<img src="data:image/png;base64,{lock_logo}" style="width:120px;"></a>'
        f'</div>'
        if lock_logo else ""
    )
    st.markdown(f"""
    <div style="background:#fff;border:2px dashed #f0d9cc;border-radius:14px;
    padding:48px 32px;text-align:center;font-family:'Montserrat',sans-serif;margin-top:8px;">
        <div style="font-size:32px;margin-bottom:14px;">🔒</div>
        <div style="font-size:17px;font-weight:700;color:#000;margin-bottom:8px;">Full Version Only</div>
        <div style="font-size:13px;color:#9a8880;margin-bottom:16px;max-width:400px;
        margin-left:auto;margin-right:auto;line-height:1.6;">{description}</div>
        {logo}
        <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:16px;">
            <a href="https://mitmaconsulting.framer.ai/contact" target="_blank"
            style="background:#f49052;color:#fff;padding:11px 22px;border-radius:8px;
            font-size:13px;font-weight:700;text-decoration:none;font-family:'Montserrat',sans-serif;">
                Contact Mitma Consulting →
            </a>
            <a href="https://www.linkedin.com/in/mithirendra-maniam/" target="_blank"
            style="background:#f49052;color:#fff;padding:11px 22px;border-radius:8px;
            font-size:13px;font-weight:700;text-decoration:none;font-family:'Montserrat',sans-serif;">
                Connect on LinkedIn →
            </a>
        </div>
    </div>
    """, unsafe_allow_html=True)