from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE=Path(__file__).parent
OUT=BASE/"outputs"
OUT.mkdir(exist_ok=True)

def grade(x):
    if x>=90:return "A+"
    if x>=80:return "A"
    if x>=70:return "B"
    if x>=60:return "C"
    if x>=40:return "D"
    return "F"

def main():
    raw=pd.read_csv(BASE/"data"/"student_dataset.csv")
    print("Dataset shape:",raw.shape)
    print("Missing values:\n",raw.isnull().sum())
    df=raw.copy()
    df["Marks"]=pd.to_numeric(df["Marks"],errors="coerce")
    df["Attendance_Percentage"]=pd.to_numeric(df["Attendance_Percentage"],errors="coerce")
    df=df.dropna(subset=["Student_ID","Student_Name","Department","Subject","Marks"])
    df["Marks"]=df["Marks"].clip(0,100)
    df["Attendance_Percentage"]=df["Attendance_Percentage"].fillna(df["Attendance_Percentage"].median()).clip(0,100)
    df=df.drop_duplicates()
    df["Grade"]=df["Marks"].apply(grade)
    df.to_csv(OUT/"cleaned_dataset.csv",index=False)
    arr=df["Marks"].to_numpy()
    print("NumPy mean:",np.mean(arr),"median:",np.median(arr),"max:",np.max(arr),"min:",np.min(arr),"std:",np.std(arr))
    print("Average attendance:",np.mean(df["Attendance_Percentage"].to_numpy()))
    student=df.groupby(["Student_ID","Student_Name","Department"],as_index=False).agg(Average_Marks=("Marks","mean"),Attendance=("Attendance_Percentage","mean"))
    student["Grade"]=student["Average_Marks"].apply(grade)
    subject=df.groupby("Subject",as_index=False)["Marks"].mean().sort_values("Marks",ascending=False)
    student.to_csv(OUT/"student_summary.csv",index=False)
    subject.to_csv(OUT/"subject_summary.csv",index=False)
    print("Topper:\n",student.sort_values("Average_Marks",ascending=False).head(1))
    print("Subject averages:\n",subject)
    print("Grade distribution:\n",student["Grade"].value_counts())
    sns.set_theme()
    fig,ax=plt.subplots(); sns.barplot(data=subject,x="Subject",y="Marks",ax=ax); ax.set_ylim(0,100); ax.tick_params(axis="x",rotation=25); fig.tight_layout(); fig.savefig(OUT/"subject_average.png"); plt.close(fig)
    fig,ax=plt.subplots(); student["Grade"].value_counts().plot(kind="bar",ax=ax); ax.set_title("Grade Distribution"); fig.tight_layout(); fig.savefig(OUT/"grade_distribution.png"); plt.close(fig)
    fig,ax=plt.subplots(); sns.heatmap(df.pivot_table(index="Student_Name",columns="Subject",values="Marks"),annot=True,cmap="Blues",ax=ax); fig.tight_layout(); fig.savefig(OUT/"marks_heatmap.png"); plt.close(fig)
    (BASE/"reports"/"analysis_summary.txt").write_text(f"Rows after cleaning: {len(df)}\nClass average: {df['Marks'].mean():.2f}\nAverage attendance: {df['Attendance_Percentage'].mean():.2f}%\nTopper: {student.sort_values('Average_Marks',ascending=False).iloc[0]['Student_Name']}\nHighest average subject: {subject.iloc[0]['Subject']}\nStudents needing support: {len(student[student['Average_Marks']<40])}\n",encoding="utf-8")
    print("Analysis complete. See outputs/ and reports/.")

if __name__=="__main__": main()
