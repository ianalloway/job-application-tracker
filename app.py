"""
Job Application Tracker - Main Application
"""
import streamlit as st
import pandas as pd
from datetime import datetime
import os

DB_FILE = "applications.csv"

st.set_page_config(page_title="Job Application Tracker", page_icon="💼", layout="wide")

st.title("💼 Job Application Tracker")
st.markdown("Track and manage your job applications")

# Initialize CSV
if not os.path.exists(DB_FILE):
    df = pd.DataFrame(columns=['company', 'position', 'status', 'salary', 'location', 'notes', 'date_applied', 'date_updated'])
    df.to_csv(DB_FILE, index=False)

# Load data
df = pd.read_csv(DB_FILE)

# Sidebar - Add new application
with st.sidebar:
    st.header("➕ Add Application")
    with st.form("add_form"):
        company = st.text_input("Company")
        position = st.text_input("Position")
        status = st.selectbox("Status", ["Applied", "Interview", "Offer", "Rejected", "Withdrawn"])
        salary = st.text_input("Salary Range")
        location = st.text_input("Location")
        notes = st.text_area("Notes")
        submitted = st.form_submit_button("Add")
        
        if submitted and company and position:
            new_app = pd.DataFrame([{
                'company': company,
                'position': position,
                'status': status,
                'salary': salary,
                'location': location,
                'notes': notes,
                'date_applied': datetime.now().strftime("%Y-%m-%d"),
                'date_updated': datetime.now().strftime("%Y-%m-%d")
            }])
            df = pd.concat([df, new_app], ignore_index=True)
            df.to_csv(DB_FILE, index=False)
            st.success("Application added!")
            st.rerun()

# Metrics
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Applications", len(df))
with col2:
    st.metric("Interviewing", len(df[df['status'] == 'Interview']))
with col3:
    st.metric("Offers", len(df[df['status'] == 'Offer']))
with col4:
    st.metric("Rejected", len(df[df['status'] == 'Rejected']))

# Charts
col1, col2 = st.columns(2)
with col1:
    st.subheader("📊 Status Distribution")
    if not df.empty:
        status_counts = df['status'].value_counts()
        st.bar_chart(status_counts)

with col2:
    st.subheader("🏢 Top Companies")
    if not df.empty:
        company_counts = df['company'].value_counts().head(5)
        st.bar_chart(company_counts)

# Applications table
st.subheader("📋 All Applications")

if not df.empty:
    # Filter
    filter_status = st.selectbox("Filter by status", ["All"] + list(df['status'].unique()))
    if filter_status != "All":
        df = df[df['status'] == filter_status]
    
    st.dataframe(df, use_container_width=True)
    
    # Export
    st.download_button("📥 Export CSV", df.to_csv(index=False), "applications.csv")
else:
    st.info("No applications yet. Add one from the sidebar!")
