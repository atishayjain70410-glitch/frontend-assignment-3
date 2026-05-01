"""
Student Dashboard Backend - Python/Flask
"""
from flask import Flask, jsonify, request
from flask_cors import CORS
import datetime

app = Flask(__name__)
CORS(app)

# Mock Student Data
student_data = {
"student": {
        "id": "12345678",
        "name": "Atishay Jain",
        "email": "atishay.jain@university.edu",
        "major": "Computer Science",
        "year": "Junior",
        "gpa": 3.75
    },
    "courses": [
        {
            "id": "CS101",
            "name": "Introduction to Computer Science",
            "instructor": "Prof. Johnson",
            "schedule": "Mon/Wed 10:00 AM",
            "status": "In Progress",
            "grade": "A-"
        },
        {
            "id": "CS201",
            "name": "Data Structures",
            "instructor": "Prof. Williams",
            "schedule": "Tue/Thu 2:00 PM",
            "status": "In Progress",
            "grade": "B+"
        },
        {
            "id": "MATH202",
            "name": "Calculus II",
            "instructor": "Prof. Davis",
            "schedule": "Mon/Wed/Fri 11:00 AM",
            "status": "In Progress",
            "grade": "A"
        },
        {
            "id": "ENG101",
            "name": "Technical Writing",
            "instructor": "Prof. Brown",
            "schedule": "Tue/Thu 9:00 AM",
            "status": "Completed",
            "grade": "A"
        },
        {
            "id": "PHYS101",
            "name": "Physics I",
            "instructor": "Prof. Miller",
            "schedule": "Wed/Fri 3:00 PM",
            "status": "Completed",
            "grade": "B+"
        }
    ],
    "assignments": [
        {
            "id": 1,
            "title": "Data Structures Quiz",
            "course": "CS201",
            "dueDate": "2024-12-15",
            "priority": "high",
            "status": "pending",
            "points": 100
        },
        {
            "id": 2,
            "title": "Calculus Problem Set",
            "course": "MATH202",
            "dueDate": "2024-12-18",
            "priority": "medium",
            "status": "pending",
            "points": 50
        },
        {
            "id": 3,
            "title": "Programming Project",
            "course": "CS101",
            "dueDate": "2024-12-20",
            "priority": "low",
            "status": "pending",
            "points": 150
        },
        {
            "id": 4,
            "title": "Essay Draft",
            "course": "ENG101",
            "dueDate": "2024-12-10",
            "priority": "medium",
            "status": "completed",
            "points": 30
        }
    ],
    "stats": {
        "totalCourses": 5,
        "completedCourses": 2,
        "gpa": 3.75,
        "totalCredits": 60,
        "pendingAssignments": 3,
        "completedAssignments": 12
    }
}

# API Routes
@app.route('/api/student', methods=['GET'])
def get_student():
    return jsonify(student_data["student"])

@app.route('/api/courses', methods=['GET'])
def get_courses():
    return jsonify(student_data["courses"])

@app.route('/api/assignments', methods=['GET'])
def get_assignments():
    return jsonify(student_data["assignments"])

@app.route('/api/stats', methods=['GET'])
def get_stats():
    return jsonify(student_data["stats"])

@app.route('/api/alldata', methods=['GET'])
def get_all_data():
    return jsonify(student_data)

@app.route('/api/assignments/<int:assignment_id>', methods=['PATCH'])
def update_assignment(assignment_id):
    data = request.json
    for assignment in student_data["assignments"]:
        if assignment["id"] == assignment_id:
            assignment["status"] = data.get("status", assignment["status"])
            return jsonify(assignment)
    return jsonify({"error": "Assignment not found"}), 404

@app.route('/api/time', methods=['GET'])
def get_time():
    return jsonify({
        " datetime": datetime.datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("Starting Student Dashboard Backend on http://localhost:5000")
    app.run(debug=True, port=5000)
