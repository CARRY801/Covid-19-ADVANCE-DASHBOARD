import streamlit as st
import pandas as pd
import plotly.express as px

st.write("THIS IS STREAMLIT DASHBOARD")

st.set_page_config(layout="wide", page_title="COVID Dashboard")

# Load data
df = pd.read_csv("country_wise_latest.csv")
df.columns = df.columns.str.strip()

if 'Country/Region' in df.columns:
    df.rename(columns={'Country/Region': 'Country'}, inplace=True)

df.fillna(0, inplace=True)

# =======================
# HEADER
# =======================
st.title("🌍 COVID-19 Advanced Dashboard")

# =======================
# METRICS ROW (LIKE IMAGE)
# =======================
col1, col2, col3, col4 = st.columns(4)

total_cases = df['Confirmed'].sum()
total_deaths = df['Deaths'].sum()
total_recovered = df['Recovered'].sum()
cfr = (total_deaths / total_cases) * 100

col1.metric("Total Cases", f"{int(total_cases):,}")
col2.metric("Total Deaths", f"{int(total_deaths):,}")
col3.metric("Recovered", f"{int(total_recovered):,}")
col4.metric("CFR Rate", f"{cfr:.2f}%")

# =======================
# TABS (LIKE YOUR IMAGE)
# =======================
tab1, tab2, tab3 = st.tabs(["Overview", "EDA", "Comparisons"])

# =======================
# TAB 1: OVERVIEW
# =======================
with tab1:
    colA, colB = st.columns(2)

    # Top 10 Countries
    top = df.sort_values(by='Confirmed', ascending=False).head(10)
    fig = px.bar(top, x='Country', y='Confirmed', color='Confirmed',
                 title="Top 10 Countries")
    colA.plotly_chart(fig, use_container_width=True)

    # Pie chart
    fig2 = px.pie(top, values='Confirmed', names='Country',
                  title="Case Distribution")
    colB.plotly_chart(fig2, use_container_width=True)

# =======================
# TAB 2: EDA
# =======================
with tab2:
    fig3 = px.scatter(df, x='Confirmed', y='Deaths',
                      size='Confirmed', color='WHO Region',
                      hover_name='Country',
                      title="Cases vs Deaths")
    st.plotly_chart(fig3, use_container_width=True)

# =======================
# TAB 3: COMPARISON
# =======================
with tab3:
    region_data = df.groupby('WHO Region')[['Confirmed','Deaths']].sum().reset_index()

    fig4 = px.bar(region_data, x='WHO Region', y='Confirmed',
                  color='WHO Region',
                  title="Region-wise Cases")
    st.plotly_chart(fig4, use_container_width=True)

# =======================
# SIDEBAR FILTER
# =======================
st.sidebar.title("Filters")

country = st.sidebar.selectbox("Select Country", df['Country'])

filtered = df[df['Country'] == country]

st.sidebar.write("### Country Stats")
st.sidebar.write(filtered)