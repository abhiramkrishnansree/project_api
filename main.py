from fastapi import FastAPI
import mysql.connector

app = FastAPI()

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sreejarajan@123",
    database="college"
)

cursor = db.cursor(dictionary=True)

@app.get("/")
def home():
    return {"message": "Student API Running"}

@app.get("/student/{student_id}")
def get_student(student_id: int):

    query = "SELECT * FROM students WHERE id=%s"
    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    if student:
        return student

    return {"error": "Student not found"}

@app.put("/student/{student_id}/department")
def update_department(student_id: int, department: str):

    query = """
    UPDATE students
    SET department=%s
    WHERE id=%s
    """

    cursor.execute(query, (department, student_id))
    db.commit()

    return {
        "message": "Department updated successfully"
    }

@app.post("/student")
def add_student(id: int, name: str, department: str):

    query = """
    INSERT INTO students(id,name,department)
    VALUES(%s,%s,%s)
    """

    cursor.execute(query, (id, name, department))
    db.commit()

    return {"message": "Student added successfully"}

#this is the end