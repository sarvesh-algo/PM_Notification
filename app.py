
import streamlit as st
import pandas as pd
import plotly.express as px

from database.schema import create_tables
from services.trolley_service import get_dashboard_summary
from views.due_soon import show_due_soon_page
from views.overdue import show_overdue_page


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PM Management Dashboard",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# DATABASE INITIALIZATION
# --------------------------------------------------

create_tables()


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
        }

        [data-testid="stMetric"] {
            background-color: var(--secondary-background-color);
            border: 1px solid rgba(128,128,128,0.2);
            padding: 18px;
            border-radius: 10px;
        }

        [data-testid="stSidebar"] {
            border-right: 1px solid rgba(128,128,128,0.2);
        }
    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

with st.sidebar:
    st.title("⚙️ PM Management")
    st.caption("Preventive Maintenance System")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard Overview",
            "Due Soon",
            "Overdue Maintenance",
            "Trolley Management",
            "Maintenance History",
            "Reports & Settings"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("PM Management Dashboard")
    st.caption("Version 1.0")


# --------------------------------------------------
# DASHBOARD OVERVIEW
# --------------------------------------------------

if page == "Dashboard Overview":

    st.title("Dashboard Overview")

    st.caption(
        "Monitor preventive maintenance schedules "
        "and trolley maintenance activities."
    )

    summary = get_dashboard_summary()

    # KPI CARDS
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Active Trolleys",
            summary["total_active_trolleys"]
        )

    with col2:
        st.metric(
            "Due Within 3 Days",
            summary["due_soon"]
        )

    with col3:
        st.metric(
            "Overdue Maintenance",
            summary["overdue"]
        )

    with col4:
        st.metric(
            "Completed This Month",
            summary["completed_this_month"]
        )

    st.divider()

    # MAINTENANCE DISTRIBUTION
    st.subheader("Maintenance Status")

    scheduled = max(
        summary["total_active_trolleys"]
        - summary["due_soon"]
        - summary["overdue"],
        0
    )

    chart_data = pd.DataFrame({
        "Status": [
            "Due Soon",
            "Overdue",
            "Scheduled"
        ],
        "Trolleys": [
            summary["due_soon"],
            summary["overdue"],
            scheduled
        ]
    })

    fig = px.pie(
        chart_data,
        names="Status",
        values="Trolleys",
        hole=0.55,
        title="PM Schedule Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# --------------------------------------------------
# DUE SOON
# --------------------------------------------------

elif page == "Due Soon":

    show_due_soon_page()


# --------------------------------------------------
# OVERDUE MAINTENANCE
# --------------------------------------------------

elif page == "Overdue Maintenance":

    show_overdue_page()


# --------------------------------------------------
# REMAINING PAGES
# --------------------------------------------------

elif page == "Trolley Management":
    from views.trolley_management import show_trolley_management_page
    show_trolley_management_page()
    
    
elif page == "Maintenance History":

    st.title("Maintenance History")
    st.info("This page is under development.")

elif page == "Reports & Settings":

    st.title("Reports & Settings")
    st.info("This page is under development.")
