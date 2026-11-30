import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

st.set_page_config(page_title="Academic Performance Dashboard", layout="wide")
st.title("Student Record and Academic Management System")
st.subheader("Academic Performance Analytics Dashboard")
DATA = Path(__file__).parent / "data" / "student_dataset.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA)
    df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")
    df["Attendance_Percentage"] = pd.to_numeric(df["Attendance_Percentage"], errors="coerce")
    df = df.dropna(subset=["Student_ID","Student_Name","Department","Subject","Marks"])
    df["Marks"] = df["Marks"].clip(0,100)
    df["Attendance_Percentage"] = df["Attendance_Percentage"].fillna(df["Attendance_Percentage"].median()).clip(0,100)
    return df.drop_duplicates()

def grade(x):
    if x >= 90: return "A+"
    if x >= 80: return "A"
    if x >= 70: return "B"
    if x >= 60: return "C"
    if x >= 40: return "D"
    return "F"

df=load_data()
summary=df.groupby(["Student_ID","Student_Name","Department"],as_index=False).agg(Average_Marks=("Marks","mean"),Attendance=("Attendance_Percentage","mean"))
summary["Grade"]=summary["Average_Marks"].apply(grade)
subjects=df.groupby("Subject",as_index=False)["Marks"].mean().sort_values("Marks",ascending=False)
departments=["All"]+sorted(summary["Department"].unique().tolist())
choice=st.sidebar.selectbox("Department filter",departments)
view=summary if choice=="All" else summary[summary["Department"]==choice]
a,b,c,d=st.columns(4)
a.metric("Total Students",view["Student_ID"].nunique())
b.metric("Average Marks",f"{view['Average_Marks'].mean():.2f}")
btop=view.sort_values("Average_Marks",ascending=False).iloc[0]
c.metric("Highest Scorer",btop["Student_Name"])
d.metric("Average Attendance",f"{view['Attendance'].mean():.1f}%")
st.markdown("### Academic insights")
st.write(f"Students requiring academic support (average below 40): **{len(view[view['Average_Marks']<40])}**")
st.write(f"Highest average subject: **{subjects.iloc[0]['Subject']}** ({subjects.iloc[0]['Marks']:.2f})")
left,right=st.columns(2)
with left:
    st.markdown("#### Subject-wise average marks")
    fig,ax=plt.subplots(); sns.barplot(data=subjects,x="Subject",y="Marks",ax=ax); ax.set_ylim(0,100); ax.tick_params(axis="x",rotation=25); st.pyplot(fig); plt.close(fig)
with right:
    st.markdown("#### Grade distribution")
    counts=view["Grade"].value_counts().reindex(["A+","A","B","C","D","F"],fill_value=0)
    fig,ax=plt.subplots(); ax.pie(counts.values,labels=counts.index,autopct="%1.1f%%"); ax.axis("equal"); st.pyplot(fig); plt.close(fig)
left,right=st.columns(2)
with left:
    st.markdown("#### Marks distribution")
    fig,ax=plt.subplots(); sns.histplot(view["Average_Marks"],bins=8,kde=True,ax=ax); st.pyplot(fig); plt.close(fig)
with right:
    st.markdown("#### Attendance vs average marks")
    fig,ax=plt.subplots(); sns.scatterplot(data=view,x="Attendance",y="Average_Marks",hue="Grade",ax=ax); st.pyplot(fig); plt.close(fig)
st.markdown("### Student performance table")
st.dataframe(view.sort_values("Average_Marks",ascending=False),use_container_width=True)
st.download_button("Download student summary",view.to_csv(index=False),"student_performance_summary.csv","text/csv")
