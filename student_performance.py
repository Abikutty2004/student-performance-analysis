
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
n = 200

data = {
    "StudentID": range(1, n+1),
    "Gender": np.random.choice(["Male", "Female"], n),
    "ParentEducation": np.random.choice(["High School", "Diploma", "Graduate", "Post Graduate"], n),
    "Attendance": np.random.randint(60, 100, n),
    "MathScore": np.random.randint(40, 100, n),
    "ReadingScore": np.random.randint(40, 100, n),
    "WritingScore": np.random.randint(40, 100, n),
}

df = pd.DataFrame(data)
df["AverageScore"] = (df["MathScore"] + df["ReadingScore"] + df["WritingScore"]) / 3
df["Result"] = df["AverageScore"].apply(lambda x: "Pass" if x >= 50 else "Fail")

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
fig.suptitle("Student Performance Analysis", fontsize=16)

sns.barplot(data=df, x="Gender", y="AverageScore", ax=axes[0,0])
axes[0,0].set_title("Gender vs Average Score")

sns.barplot(data=df, x="ParentEducation", y="AverageScore", ax=axes[0,1])
axes[0,1].set_title("Parent Education vs Average Score")
axes[0,1].tick_params(axis="x", rotation=15)

sns.scatterplot(data=df, x="Attendance", y="AverageScore", hue="Result", ax=axes[1,0])
axes[1,0].set_title("Attendance vs Average Score")

df[["MathScore","ReadingScore","WritingScore"]].mean().plot(
    kind="bar", ax=axes[1,1], color=["blue","green","orange"])
axes[1,1].set_title("Average Subject Scores")

plt.tight_layout()
plt.savefig("student_analysis.png", dpi=150)
plt.show()
