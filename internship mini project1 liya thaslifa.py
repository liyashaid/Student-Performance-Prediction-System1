import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
print("Current Working Directory:", os.getcwd())
print("File Exists:", os.path.exists("data/student_data.csv"))
data = pd.read_csv("data/student_data.csv")
print("\nClass distribution:\n", data['Final_Result'].value_counts())
print("\n===== DATA PREVIEW =====")
print(data.head())
le = LabelEncoder()
data['Final_Result'] = le.fit_transform(data['Final_Result'])  # Pass=1, Fail=0
X = data[['Study_Hours', 'Attendance', 'Previous_Marks', 'Assignments', 'Internal_Marks']]
y = data['Final_Result']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LogisticRegression(class_weight="balanced", max_iter=200)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
data['Predicted_Marks'] = model.predict(X)
data['Risk_Status'] = data['Predicted_Marks'].apply(
    lambda x: 'At Risk' if x < 40 else 'Safe'
)
risk_students = data[data['Risk_Status'] == 'At Risk']
print("\n===== MODEL EVALUATION =====")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred, labels=[0, 1]))
print("\n===== STUDENT PREDICTIONS =====")
for i in range(len(y_pred)):
    result = "Pass" if y_pred[i] == 1 else "Fail"
    print(f"Student {i+1}: {result}")
X_test_copy = X_test.copy()
X_test_copy['Prediction'] = y_pred
at_risk_students = X_test_copy[X_test_copy['Prediction'] == 0]
print("\n===== AT-RISK STUDENTS =====")
print(at_risk_students)

at_risk_students.to_csv("at_risk_students.csv", index=False)
print("\nAt-risk students saved successfully!")

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

sns.scatterplot(
    ax=axes[0],
    x=data['Study_Hours'],
    y=data['Previous_Marks'],
    hue=data['Final_Result'],
    palette='Set2',
    s=100
)

axes[0].set_title("Study Hours vs Previous Marks")
axes[0].set_xlabel("Study Hours")
axes[0].set_ylabel("Previous Marks")
axes[0].grid(True)

sns.boxplot(
    ax=axes[1],
    x=data['Final_Result'],
    y=data['Attendance'],
    hue=data['Final_Result'],
    palette='pastel',
    legend=False
)

axes[1].set_title("Attendance vs Result")
axes[1].set_xlabel("Final Result")
axes[1].set_ylabel("Attendance")
axes[1].grid(True)


plt.tight_layout()


plt.show(block=False)

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

def open_data_window():

    data_window = tk.Toplevel(root)
    data_window.title("Stored Student Records")
    data_window.geometry("1200x500")
    data_window.configure(bg="#222831")

    heading = tk.Label(
        data_window,
        text="STORED STUDENT DATA",
        font=("Arial", 20, "bold"),
        bg="#222831",
        fg="#00fff5"
    )

    heading.pack(pady=15)

    table_frame = tk.Frame(data_window, bg="#222831")
    table_frame.pack(pady=10)

    columns = (
        "Name",
        "Study Hours",
        "Attendance",
        "Previous Marks",
        "Assignments",
        "Internal Marks",
        "Result",
        "Risk Status"
    )

    data_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=15
    )

    for col in columns:

        data_table.heading(col, text=col)
        data_table.column(col, width=140)

    data_table.pack()

    if os.path.exists("student_records.csv"):

        stored_data = pd.read_csv("student_records.csv")

        for _, row in stored_data.iterrows():

            data_table.insert(
                "",
                "end",
                values=(
                    row["Name"],
                    row["Study Hours"],
                    row["Attendance"],
                    row["Previous Marks"],
                    row["Assignments"],
                    row["Internal Marks"],
                    row["Result"],
                    row["Risk Status"]
                )
            )

    else:

        messagebox.showinfo(
            "No Data",
            "No student records found."
        )

def predict_result():

    try:

        name = entry_name.get()

        study_hours = float(entry_study.get())
        attendance = float(entry_attendance.get())
        previous_marks = float(entry_previous.get())
        assignments = float(entry_assignments.get())
        internal_marks = float(entry_internal.get())

        new_student = pd.DataFrame(
            [[study_hours,
              attendance,
              previous_marks,
              assignments,
              internal_marks]],

            columns=[
                'Study_Hours',
                'Attendance',
                'Previous_Marks',
                'Assignments',
                'Internal_Marks'
            ]
        )


        prediction = model.predict(new_student)

        result_label.config(text="")

        root.update_idletasks()

        if (
            attendance < 60 or
            previous_marks < 40 or
            internal_marks < 40
        ):

            result = "FAIL"
            risk_status = "AT RISK"

            result_label.config(
                text="⚠ STUDENT AT RISK",
                fg="red"
            )

        else:

            result = "PASS"
            risk_status = "SAFE"

            result_label.config(
                text="🎉 STUDENT PERFORMANCE IS GOOD",
                fg="green"
            )

        student_table.insert(
            "",
            "end",
            values=(
                name,
                study_hours,
                attendance,
                previous_marks,
                assignments,
                internal_marks,
                result,
                risk_status
            )
        )


        student_record = pd.DataFrame([{
            "Name": name,
            "Study Hours": study_hours,
            "Attendance": attendance,
            "Previous Marks": previous_marks,
            "Assignments": assignments,
            "Internal Marks": internal_marks,
            "Result": result,
            "Risk Status": risk_status
        }])


        if os.path.exists("student_records.csv"):

            student_record.to_csv(
                "student_records.csv",
                mode='a',
                header=False,
                index=False
            )

        else:

            student_record.to_csv(
                "student_records.csv",
                index=False
            )

        entry_name.delete(0, tk.END)
        entry_study.delete(0, tk.END)
        entry_attendance.delete(0, tk.END)
        entry_previous.delete(0, tk.END)
        entry_assignments.delete(0, tk.END)
        entry_internal.delete(0, tk.END)

    except:

        messagebox.showerror(
            "Invalid Input",
            "Please enter valid data"
        )


root = tk.Tk()

root.title("Student Performance Prediction System")
root.geometry("700x750")
root.configure(bg="#1e1e2f")


heading = tk.Label(
    root,
    text="STUDENT PERFORMANCE\nPREDICTION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#1e1e2f",
    fg="#00f5ff"
)

heading.pack(pady=20)


form_frame = tk.Frame(
    root,
    bg="#2d2d44",
    bd=5,
    relief="ridge"
)

form_frame.pack(padx=20, pady=10)

def create_field(text):

    label = tk.Label(
        form_frame,
        text=text,
        font=("Arial", 11, "bold"),
        bg="#2d2d44",
        fg="white"
    )

    label.pack(pady=5)

    entry = tk.Entry(
        form_frame,
        width=30,
        font=("Arial", 11),
        bd=3,
        relief="groove"
    )

    entry.pack(pady=5)

    return entry


entry_name = create_field("Student Name")
entry_study = create_field("Study Hours")
entry_attendance = create_field("Attendance")
entry_previous = create_field("Previous Marks")
entry_assignments = create_field("Assignments")
entry_internal = create_field("Internal Marks")

predict_button = tk.Button(
    form_frame,
    text="Predict Result",
    command=predict_result,
    font=("Arial", 14, "bold"),
    bg="#00b894",
    fg="white",
    padx=20,
    pady=10,
    cursor="hand2"
)

predict_button.pack(pady=20)

view_button = tk.Button(
    form_frame,
    text="View Stored Student Data",
    command=open_data_window,
    font=("Arial", 13, "bold"),
    bg="#0984e3",
    fg="white",
    padx=20,
    pady=10,
    cursor="hand2"
)

view_button.pack(pady=10)

result_label = tk.Label(
    form_frame,
    text="",
    font=("Arial", 18, "bold"),
    bg="#2d2d44"
)

result_label.pack(pady=15)

columns = (
    "Name",
    "Study Hours",
    "Attendance",
    "Previous Marks",
    "Assignments",
    "Internal Marks",
    "Result",
    "Risk Status"
)

student_table = ttk.Treeview(
    root,
    columns=columns,
    show="headings"
)

footer = tk.Label(
    root,
    text="Machine Learning Mini Project",
    font=("Arial", 10, "italic"),
    bg="#1e1e2f",
    fg="white"
)

footer.pack(side="bottom", pady=15)

root.mainloop()