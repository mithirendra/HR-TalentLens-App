import streamlit as st
import pandas as pd
import base64
from dotenv import load_dotenv
import os
from components.sidebar import render_sidebar
from components.goals import render_goals
from components.feedback import render_feedback
from components.ninebox import render_ninebox
from components.performance import render_performance
from components.overview import render_overview
from components.development import render_development
from components.marketplace import render_marketplace
from components.calibration import render_calibration
from components.hipo import render_hipo
from components.succession import render_succession
from components.board import render_board
from PIL import Image

# Load environment variables from .env file
load_dotenv()

# Read demo password from environment
DEMO_PASSWORD = os.getenv("DEMO_PASSWORD")

# ── PAGE CONFIGURATION ────────────────────────────────────
# Must be the first Streamlit command in the app
favicon = Image.open("assets/mitma_favicon.png")

st.set_page_config(
    page_title="TalentLens - Demo | Mitma Consulting",
    page_icon=favicon,
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── GLOBAL STYLES & BRANDING ──────────────────────────────
# Mitma brand system — single clean block, no duplicates
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&display=swap');

        /* Base font and background */
        html, body, [class*="css"], [class*="st-"] {
            font-family: 'Montserrat', sans-serif !important;
        }
        .stApp {
            background-color: #fffbf8 !important;
        }

        /* Hide Streamlit chrome */
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
        [data-testid="stSidebarCollapseButton"] { display: none; }

        /* Hide password eye icon */
        input[type="password"]::-ms-reveal { display: none; }
        input[type="password"]::-ms-clear { display: none; }
        input[type="password"]::-webkit-contacts-auto-fill-button { display: none; }
        input[type="password"]::-webkit-credentials-auto-fill-button { display: none; }

        /* Headings */
        h1, h2, h3, h4, h5, h6 {
            font-family: 'Montserrat', sans-serif !important;
            color: #000000 !important;
        }

        /* Input fields */
        .stTextInput > div > div > input {
            background-color: #ffece1 !important;
            border: 1px solid #f0d9cc !important;
            border-radius: 8px !important;
            font-family: 'Montserrat', sans-serif !important;
            color: #505050 !important;
        }

        /* Primary button — orange, used for Sign in */
        .stButton > button[kind="primary"] {
            background-color: #f49052 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 8px !important;
            font-family: 'Montserrat', sans-serif !important;
            font-weight: 600 !important;
        }
        .stButton > button[kind="primary"]:hover {
            background-color: #505050 !important;
            color: #ffffff !important;
        }

        /* All other buttons — default */
        .stButton > button {
            background-color: #ffffff !important;
            color: #505050 !important;
            border: 1px solid #f0d9cc !important;
            border-radius: 8px !important;
            font-family: 'Montserrat', sans-serif !important;
            font-weight: 500 !important;
        }
        .stButton > button:hover {
            background-color: #505050 !important;
            color: #ffffff !important;
            border-color: #505050 !important;
        }

        /* Sidebar — white background */
        [data-testid="stSidebar"] {
            background-color: #ffffff !important;
        }

        /* Sidebar buttons — #ffece1 background, no border */
        [data-testid="stSidebar"] .stButton > button {
            background-color: #ffece1 !important;
            color: #505050 !important;
            border: none !important;
            border-radius: 8px !important;
            font-family: 'Montserrat', sans-serif !important;
            font-size: 13px !important;
            font-weight: 500 !important;
            text-align: left !important;
        }
        [data-testid="stSidebar"] .stButton > button:hover {
            background-color: #505050 !important;
            color: #ffffff !important;
            border: none !important;
        }

        /* Metric cards */
        [data-testid="stMetric"] {
            background-color: #ffffff !important;
            border: 1px solid #f0d9cc !important;
            border-radius: 12px !important;
            padding: 16px !important;
        }

    </style>
""", unsafe_allow_html=True)

# ── DATA LOADING ──────────────────────────────────────────
# Load all datasets once and cache to avoid reloading on every interaction

@st.cache_data
def load_data():
    # Load all 10 datasets from the data folder
    data = {
        "employees":   pd.read_csv("data/employees.csv"),
        "goals":       pd.read_csv("data/goals.csv"),
        "performance": pd.read_csv("data/performance.csv", keep_default_na=False,na_values=['']),
        "feedback":    pd.read_csv("data/feedback.csv"),
        "talent":      pd.read_csv("data/talent_grid.csv"),
        "calibration": pd.read_csv("data/calibration.csv"),
        "succession":  pd.read_csv("data/succession.csv"),
        "hipo":        pd.read_csv("data/hipo.csv"),
        "marketplace": pd.read_csv("data/marketplace.csv"),
        "development": pd.read_csv("data/development.csv")
    }
    return data

# Load data into session
data = load_data()


# ── SESSION STATE ─────────────────────────────────────────
# Session state persists data across interactions and page changes

# Initialise login state if not already set
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Initialise role if not already set
if "role" not in st.session_state:
    st.session_state.role = None

# Initialise active page if not already set
if "page" not in st.session_state:
    st.session_state.page = "overview"

# Initialise logged in user if not already set
if "user" not in st.session_state:
    st.session_state.user = None

# code to test what is in st.session_state
# st.write(st.session_state)


# ── LOGIN SCREEN ──────────────────────────────────────────
# Demo users for each role
DEMO_USERS = {
    "employee": {
        "email": "aisha.tan@mitma.com.my",
        "password": DEMO_PASSWORD,
        "name": "Aisha Tan",
        "role": "Employee",
        "employee_id": "EMP0050"
    },
    "manager": {
        "email": "raj.kumar@mitma.com.my",
        "password": DEMO_PASSWORD,
        "name": "Raj Kumar",
        "role": "Manager",
        "employee_id": "EMP0002"
    },
    "hr": {
        "email": "maya.mehta@mitma.com.my",
        "password": DEMO_PASSWORD,
        "name": "Maya Mehta",
        "role": "HR Admin",
        "employee_id": "EMP0003"
    }
}

def get_base64_image(path):
    # Read image file and convert to base64 string for HTML rendering
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def show_login():
    # Load Mitma logo
    logo_base64 = get_base64_image("assets/mitma_logo_color.png")

    # Page level centering
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        # Logo
        st.markdown(
            f'<div style="text-align:center; margin-bottom:1rem;">'
            f'<img src="data:image/png;base64,{logo_base64}" width="140"/>'
            f'</div>',
            unsafe_allow_html=True
        )

        # App title
        st.markdown(
            '<div style="text-align:center; margin-bottom:0.5rem;">'
            '<span style="font-size:28px; font-weight:700; color:#000000; '
            'font-family:Montserrat;">TalentLens</span>'
            '</div>',
            unsafe_allow_html=True
        )

        # Subtitle with Demo Version badge
        st.markdown(
            '<div style="text-align:center; margin-bottom:2rem;">'
            '<span style="font-size:13px; color:#505050; '
            'font-family:Montserrat;">Talent Intelligence Platform</span>'
            '<br>'
            '<span style="display:inline-block;margin-top:6px;background:#f49052;'
            'color:#fff;font-size:8px;font-weight:700;letter-spacing:1.5px;'
            'text-transform:uppercase;padding:2px 9px;border-radius:20px;'
            'font-family:Montserrat;">Demo Version</span>'
            '</div>',
            unsafe_allow_html=True
        )

        # Card container using st.container with border
        with st.container(border=True):

            st.markdown(
                '<p style="font-size:22px; font-weight:700; color:#000000; '
                'margin-bottom:4px; font-family:Montserrat;">Sign in</p>'
                '<p style="font-size:13px; color:#505050; margin-bottom:1.5rem; '
                'font-family:Montserrat;">Select your role to continue</p>',
                unsafe_allow_html=True
            )

            # Role selector — initialise if not set
            if "selected_role_key" not in st.session_state:
                st.session_state.selected_role_key = "employee"

            # Role definitions with icons and auto fill emails
            roles = {
                "employee": {"label": "Employee",  "icon": "👤", "email": "aisha.tan@mitma.com.my"},
                "manager":  {"label": "Manager",   "icon": "📊", "email": "raj.kumar@mitma.com.my"},
                "hr":       {"label": "HR Admin",  "icon": "🛡",  "email": "maya.mehta@mitma.com.my"},
            }

            # Role selector cards as columns
            r1, r2, r3 = st.columns(3)
            for col, (key, val) in zip([r1, r2, r3], roles.items()):
                with col:
                    is_active = st.session_state.selected_role_key == key
                    if st.button(
                        f"{val['icon']}\n\n**{val['label']}**" if is_active else f"{val['icon']}\n\n{val['label']}",
                        key=f"role_btn_{key}",
                        width='stretch'
                    ):
                        st.session_state.selected_role_key = key
                        st.rerun()

            st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)

            # Auto fill email based on selected role
            auto_email = roles[st.session_state.selected_role_key]["email"]

            # Email and password fields
            email = st.text_input("Email", value=auto_email)
            password = st.text_input("Password", type="password", value=DEMO_PASSWORD)

            st.markdown("<div style='margin-top:0.5rem;'></div>", unsafe_allow_html=True)

            # Sign in button
            if st.button("Sign in →", width='stretch', type="primary"):
                matched_user = None
                for key, user in DEMO_USERS.items():
                    if user["email"] == email and user["password"] == password:
                        matched_user = user
                        break

                if matched_user:
                    st.session_state.logged_in = True
                    st.session_state.role = matched_user["role"]
                    st.session_state.user = matched_user
                    st.rerun()
                else:
                    st.error("Invalid email or password.")


# ── ROUTING ───────────────────────────────────────────────
if not st.session_state.logged_in:
    show_login()
else:
    render_sidebar()

    # Route to correct component based on active page
    if st.session_state.page == "goals":
        render_goals(data)
    elif st.session_state.page == "performance":
        render_performance(data)
    elif st.session_state.page == "feedback":
        render_feedback(data)
    elif st.session_state.page == "ninebox":
        render_ninebox(data)
    elif st.session_state.page == "calibration":
        render_calibration(data)
    elif st.session_state.page == "succession":
        render_succession(data)
    elif st.session_state.page == "hipo":
        render_hipo(data)
    elif st.session_state.page == "marketplace":
        render_marketplace(data)
    elif st.session_state.page == "development":
        render_development(data)
    elif st.session_state.page == "board":
        render_board(data)
    else:
        render_overview(data)

# ============================================================
# FOOTER
# ============================================================
st.markdown("""
<div style="text-align:center;margin-top:32px;font-family:'Montserrat',sans-serif;">
    <div style="font-size:10px;color:#c4b0a8;">
        © 2026 Mitma Consulting · Mitma TalentLens Demo Version 0 · Built by Mithirendra Maniam
    </div>
</div>
""", unsafe_allow_html=True)