from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Jaya", "age": 22},
    {"id": 2, "name": "Kumar", "age": 23}
]

# Home API
@app.get("/")
def home():
    return {"message": "Backend Running Successfully"}

# Get all students
@app.get("/students")
def get_students():
    return students

# Add new student
@app.post("/students")
def add_student(student: dict):
    students.append(student)
    return {
        "message": "Student Added",
        "data": student
    }

# Update student
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_data: dict):

    for student in students:
        if student["id"] == student_id:
            student.update(updated_data)

            return {
                "message": "Student Updated",
                "data": student
            }

    return {"error": "Student Not Found"}

# Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            return {
                "message": "Student Deleted"
            }

    return {"error": "Student Not Found"}