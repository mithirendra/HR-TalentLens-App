import pandas as pd
import streamlit as st


# ── DATA WRITER ───────────────────────────────────────────
# Centralised function to update records in CSVs and refresh cache

def update_goal_progress(goal_index, new_progress_pct, new_comment=""):
    """
    Update a single goal's progress in goals.csv
    
    Parameters:
        goal_index: the dataframe index of the goal row to update
        new_progress_pct: integer 0-100 for new progress
        new_comment: optional comment from the employee
    """
    # Load current goals data
    goals_df = pd.read_csv("data/goals.csv", keep_default_na=False, na_values=[''])
    
    # Update progress percentage
    goals_df.at[goal_index, "progress_pct"] = new_progress_pct
    
    # Update status based on new progress using same logic as data generation
    if new_progress_pct == 100:
        status = "Complete"
    elif new_progress_pct >= 60:
        status = "On Track"
    elif new_progress_pct >= 30:
        status = "In Progress"
    else:
        status = "At Risk"
    
    goals_df.at[goal_index, "status"] = status
    
    # Add employee comment column if it doesn't exist
    if "employee_comment" not in goals_df.columns:
        goals_df["employee_comment"] = ""
    
    # Save comment if provided
    if new_comment:
        goals_df.at[goal_index, "employee_comment"] = new_comment
    
    # Write back to CSV
    goals_df.to_csv("data/goals.csv", index=False)
    
    # Clear Streamlit cache so new data loads next time
    st.cache_data.clear()
    
    return True