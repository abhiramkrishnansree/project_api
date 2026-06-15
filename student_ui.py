import tkinter as tk
from tkinter import messagebox
import requests

BASE_URL = "http://127.0.0.1:8000"

root = tk.Tk()
root.title("Student Management")
root.geometry("700x350")

# -------------------------
# LEFT SIDE - ADD STUDENT
# -------------------------

left_frame = tk.Frame(root)
left_frame.pack(side="left", padx=20, pady=20)

tk.Label(left_frame, text="Add Student",
         font=("Arial", 14, "bold")).pack()

tk.Label(left_frame, text="ID").pack()
id_entry = tk.Entry(left_frame)
id_entry.pack()

tk.Label(left_frame, text="Name").pack()
name_entry = tk.Entry(left_frame)
name_entry.pack()

tk.Label(left_frame, text="Department").pack()
dept_entry = tk.Entry(left_frame)
dept_entry.pack()


def add_student():

    try:

        response = requests.post(
            f"{BASE_URL}/student",
            params={
                "id": id_entry.get(),
                "name": name_entry.get(),
                "department": dept_entry.get()
            }
        )

        if response.status_code == 200:
            messagebox.showinfo(
                "Success",
                "Student Added Successfully"
            )

            id_entry.delete(0, tk.END)
            name_entry.delete(0, tk.END)
            dept_entry.delete(0, tk.END)

        else:
            messagebox.showerror(
                "Error",
                response.text
            )

    except Exception as e:
        messagebox.showerror("Error", str(e))


tk.Button(
    left_frame,
    text="Submit",
    command=add_student
).pack(pady=10)

# -------------------------
# RIGHT SIDE - SEARCH
# -------------------------

right_frame = tk.Frame(root)
right_frame.pack(side="right", padx=20, pady=20)

tk.Label(right_frame,
         text="Search Student",
         font=("Arial", 14, "bold")).pack()

tk.Label(right_frame, text="Student ID").pack()

search_entry = tk.Entry(right_frame)
search_entry.pack()

result_id = tk.Label(right_frame, text="ID : ")
result_id.pack(anchor="w")

result_name = tk.Label(right_frame, text="Name : ")
result_name.pack(anchor="w")

result_dept = tk.Label(right_frame, text="Department : ")
result_dept.pack(anchor="w")


def search_student():

    student_id = search_entry.get()

    try:

        response = requests.get(
            f"{BASE_URL}/student/{student_id}"
        )

        data = response.json()

        if "error" in data:
            messagebox.showerror(
                "Error",
                data["error"]
            )

            return

        result_id.config(
            text=f"ID : {data['id']}"
        )

        result_name.config(
            text=f"Name : {data['name']}"
        )

        result_dept.config(
            text=f"Department : {data['department']}"
        )

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


tk.Button(
    right_frame,
    text="Search",
    command=search_student
).pack(pady=10)

root.mainloop()