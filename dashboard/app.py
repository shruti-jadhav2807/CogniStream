import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="CogniStream Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 CogniStream – Developer Analytics")
st.write("Developer Focus, Activity & Cognitive Load Analysis")

# Load dataset
base_path = Path(__file__).resolve().parent.parent

file_path = base_path / "dataset" / "cleaned_developer_activity.csv"

if not file_path.exists():
    file_path = base_path / "dataset" / "developer_activity.csv"

if not file_path.exists():
    st.error("Dataset not found. Please check the dataset folder.")
    st.stop()

df = pd.read_csv(file_path)

# Sidebar
st.sidebar.header("Dashboard Filters")

st.sidebar.write("Total Records:", len(df))

# Metrics
st.subheader("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))

if "focus_score" in df.columns:
    col2.metric(
        "Average Focus Score",
        round(df["focus_score"].mean(), 2)
    )
else:
    col2.metric("Average Focus Score", "N/A")

col3.metric("Total Features", len(df.columns))

# Dataset preview
st.subheader("Dataset Overview")
st.dataframe(df, use_container_width=True)

# Focus score chart
if "focus_score" in df.columns:
    st.subheader("Developer Focus Score Distribution")

    fig = px.histogram(
        df,
        x="focus_score",
        nbins=10,
        title="Focus Score Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

# Correlation heatmap
numeric_df = df.select_dtypes(include="number")

if len(numeric_df.columns) > 1:
    st.subheader("Correlation Heatmap")

    fig = px.imshow(
        numeric_df.corr(),
        text_auto=True,
        title="Feature Correlation Analysis",
        aspect="auto"
    )

    st.plotly_chart(fig, use_container_width=True)

st.success("CogniStream Dashboard Loaded Successfully!")