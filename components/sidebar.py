import streamlit as st
import base64

# ── SIDEBAR NAVIGATION MAPS ───────────────────────────────
NAV_ITEMS = {
    "Employee": [
        {"label": "Overview",     "page": "overview"},
        {"label": "My Goals",     "page": "goals"},
        {"label": "Performance",  "page": "performance"},
        {"label": "My Feedback",  "page": "feedback"},
        {"label": "Marketplace",  "page": "marketplace"},
        {"label": "Development",  "page": "development"},
    ],
    "Manager": [
        {"label": "Team Overview",      "page": "overview"},
        {"label": "Team Goals",         "page": "goals"},
        {"label": "9-Box Grid",         "page": "ninebox"},
        {"label": "Calibration",        "page": "calibration"},
        {"label": "360 Feedback",       "page": "feedback"},
        {"label": "HiPo Pipeline",      "page": "hipo"},
        {"label": "Team Marketplace",     "page": "marketplace"},
        {"label": "Team Development",   "page": "development"},
    ],
    "HR Admin": [
        {"label": "Talent Health",      "page": "overview"},
        {"label": "Full 9-Box",         "page": "ninebox"},
        {"label": "Calibration",        "page": "calibration"},
        {"label": "Succession",         "page": "succession"},
        {"label": "HiPo Pipeline",      "page": "hipo"},
        {"label": "Talent Marketplace", "page": "marketplace"},
        {"label": "Development ROI",    "page": "development"},
        {"label": "Board Report",       "page": "board"},
    ]
}

# ── SIDEBAR RENDERER ──────────────────────────────────────
def render_sidebar():
    with st.sidebar:

        # Load Mitma logo
        with open("assets/mitma_logo_color.png", "rb") as f:
            logo_base64 = base64.b64encode(f.read()).decode()

        # Logo + branding + role badge
        role = st.session_state.user["role"]
        user = st.session_state.user

        st.markdown(
            f'''
            <div style="padding:1.25rem 1rem 0.75rem 1rem;">
                <div style="text-align:center; margin-bottom:0.75rem;">
                    <img src="data:image/png;base64,{logo_base64}" width="110"/>
                </div>
                <div style="text-align:center; margin-bottom:2px;">
                    <span style="font-family:Montserrat; font-size:15px; 
                    font-weight:700; color:#000000;">TalentLens</span>
                </div>
                <div style="text-align:center; margin-bottom:0.75rem;">
                    <span style="font-family:Montserrat; font-size:10px; 
                    color:#505050;">By Mitma Consulting</span>
                </div>
                <div style="text-align:center; margin-bottom:0.75rem;">
                    <span style="display:inline-block;background:#f49052;color:#fff;
                    font-size:8px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;
                    padding:2px 9px;border-radius:20px;font-family:Montserrat;">Demo Version</span>
                </div>
                <hr style="border:none; border-top:1px solid #f0d9cc; margin:0.5rem 0;"/>
            </div>
            ''',
            unsafe_allow_html=True
        )

        # Navigation section label
        st.markdown(
            '<p style="font-family:Montserrat; font-size:10px; font-weight:600; '
            'color:#505050; text-transform:uppercase; letter-spacing:1px; '
            'padding:0 1rem; margin-bottom:4px;">Navigation</p>',
            unsafe_allow_html=True
        )

        # Navigation items
        nav_items = NAV_ITEMS.get(role, [])

        for item in nav_items:
            is_active = st.session_state.page == item["page"]

            if is_active:
                # Active — orange filled pill
                st.markdown(
                    f'''<div style="background:#f49052; color:white; 
                    font-family:Montserrat; font-size:13px; font-weight:600; 
                    padding:8px 1rem; border-radius:8px; margin:2px 0.5rem;">
                    ▶ {item["label"]}</div>''',
                    unsafe_allow_html=True
                )
            else:
                # Inactive — clean text, no border, hover via button styling
                if st.button(
                    item["label"],
                    key=f'nav_{item["page"]}',
                    use_container_width=True
                ):
                    st.session_state.page = item["page"]
                    st.rerun()

        # Bottom user info + logout
        st.markdown(
            '<hr style="border:none; border-top:1px solid #f0d9cc; '
            'margin:1rem 0.5rem 0.75rem 0.5rem;"/>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'''<div style="text-align:center; padding:0 1rem; margin-bottom:0.75rem;">
                <div style="text-align:center; font-family:Montserrat; font-size:12px; 
                font-weight:600; color:#000000;">{user["name"]}</div>
                <div style="font-family:Montserrat; font-size:11px; 
                color:#505050;">{user["role"]}</div>
                <div style="text-align:center; margin-bottom:0.75rem;">
                    <span style="background:#f49052; color:white; 
                    font-family:Montserrat; font-size:10px; font-weight:600; 
                    padding:3px 12px; border-radius:4px;">
                    {role.upper()}</span>
                </div>
                <hr style="border:none; border-top:1px solid #f0d9cc; margin:0.5rem 0;"/>
            </div>''',
            unsafe_allow_html=True
        )

        if st.button("Logout", use_container_width=True, key="logout_btn"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()