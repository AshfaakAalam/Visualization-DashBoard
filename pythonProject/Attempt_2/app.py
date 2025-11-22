import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Faculty Profile Viewer", layout="wide")

df = pd.read_csv("final_data.csv")

st.title("🎓 CSE Faculty Research Dashboard (NITJ)")
st.write("Select a faculty member to view their complete research profile.")

selected_faculty = st.selectbox("Select Faculty", df["Faculty Name"].unique())
fac = df[df["Faculty Name"] == selected_faculty].iloc[0]

st.markdown("---")

# BASIC INFO
st.header(f"👤 {fac['Faculty Name']} — Profile Overview")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Basic Information")
    st.write(f"**Name:** {fac['Faculty Name']}")
    if "Designation" in df.columns:
        st.write(f"**Designation:** {fac['Designation']}")
    st.write(f"**Department:** {fac.get('Department', 'CSE')}")
    if "Email" in df.columns:
        st.write(f"**Email:** {fac['Email']}")

with col2:
    st.subheader("📘 Google Scholar")
    if str(fac["Google Scholar URL"]).startswith("http"):
        st.markdown(f"[🔗 Open Google Scholar Profile]({fac['Google Scholar URL']})")
    else:
        st.write("_Not Available_")

st.markdown("---")


# PUBLICATIONS SECTION
st.header("📚 Top Publications")

publications_raw = fac.get("Publications", "")

if isinstance(publications_raw, str) and publications_raw.strip():
    pubs = [p.strip() for p in publications_raw.split(";")][:10]  # LIMIT to 20

    # Custom publication cards
    for idx, pub in enumerate(pubs, start=1):
        with st.container():
            st.markdown(
                f"""
                <div style="
                    background-color: grey;
                    padding: 15px;
                    margin-bottom: 12px;
                    border-radius: 10px;
                    border-left: 6px solid #4a90e2;
                ">
                    <h4 style="margin:0; font-size:17px; color:#white;">
                        {idx}. {pub}
                    </h4>
                </div>
                """,
                unsafe_allow_html=True
            )
else:
    st.write("_No publications available._")



# RESEARCH INTEREST TAGS
st.header("🔍 Research Interests")

interests_raw = fac.get("Research Interests", "")
interests_list = [i.strip() for i in interests_raw.split(",") if i.strip()][:10]

if interests_list:
    tags_html = ""
    for interest in interests_list:
        tags_html += f"""
        <span style="
            display:inline-block;
            background-color:grey;
            color:#white;
            padding:6px 12px;
            margin:6px 6px 0 0;
            border-radius:20px;
            font-size:14px;
            border:1px solid white;
            font-weight:500;
        ">
            {interest}
        </span>
        """

    st.markdown(
        f"""
        <div style="margin-top:10px; margin-bottom:20px;">
            {tags_html}
        </div>
        """,
        unsafe_allow_html=True
    )

else:
    st.write("_No research interests available._")



# PIE CHART
st.header("📊 Research Metrics Distribution (Pie Chart)")

pie_data = {
    "Metric": [
        "Citations (All)",
        "Citations (5 Years)",
        "H-index",
        "H-index (5 Years)",
        "i10-index",
        "i10-index (5 Years)"
    ],
    "Value": [
        fac.get("Citations (All)", 0),
        fac.get("Citations (5 Years)", 0),
        fac.get("H-index", 0),
        fac.get("H-index (5 Years)", 0),
        fac.get("i10-index", 0),
        fac.get("i10-index (5 Years)", 0)
    ]
}

pie_df = pd.DataFrame(pie_data)

fig_pie = px.pie(
    pie_df,
    names="Metric",
    values="Value",
    title="Research Metrics Breakdown",
    color="Metric",
    color_discrete_sequence=px.colors.qualitative.Pastel  # soft & beautiful palette
)

fig_pie.update_layout(
    title_font_size=24,
    height=500,
    showlegend=True,
)

st.plotly_chart(fig_pie, use_container_width=True)




# RESEARCH METRICS SECTION
st.header("📈 Key Research Metrics")

m1, m2, m3 = st.columns(3)
m1.metric("📈 Citations (All)", fac.get("Citations (All)", "N/A"))
m2.metric("📉 Citations (5 Years)", fac.get("Citations (5 Years)", "N/A"))
m3.metric("📘 H-index", fac.get("H-index", "N/A"))

m4, m5, m6 = st.columns(3)
m4.metric("📊 H-index (5 Years)", fac.get("H-index (5 Years)", "N/A"))
m5.metric("🏆 i10-index", fac.get("i10-index", "N/A"))
m6.metric("🏅 i10-index (5 Years)", fac.get("i10-index (5 Years)", "N/A"))


