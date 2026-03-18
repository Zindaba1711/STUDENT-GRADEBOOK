
from flask import Flask, request, jsonify
from flasgger import Swagger
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)
swagger = Swagger(app)

DATABASE = "database.db"

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def convert_grade(score):
    if score >= 85:
        return "A+"
    elif score >= 70:
        return "A"
    elif score >= 75:
        return "B+"
    elif score >= 65:
        return "B"
    elif score >= 50:
        return "C+"
    elif score >= 40:
        return "C"
    elif score >= 30:
        return "D"
    else:
        return "FAIL"

@app.route("/students", methods=["GET"])
def get_students():
    conn = get_db()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()

    result = []
    for s in students:
        result.append({
            "id": s["id"],
            "name": s["name"],
            "course": s["course"],
            "score": s["score"],
            "grade": convert_grade(s["score"])
        })
    return jsonify(result)

@app.route("/students/<int:id>", methods=["GET"])
def get_student(id):
    conn = get_db()
    student = conn.execute("SELECT * FROM students WHERE id=?", (id,)).fetchone()
    conn.close()

    if student is None:
        return jsonify({"error":"Student not found in DB"}),404

    return jsonify({
        "id": student["id"],
        "name": student["name"],
        "course": student["course"],
        "score": student["score"],
        "grade": convert_grade(student["score"])
    })

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    if not data:
        return jsonify({"error":"Invalid JSON"}),400

    name = data.get("name")
    course = data.get("course")
    score = data.get("score")

    if not name or not course or score is None:
        return jsonify({"error":"Missing fields"}),400

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students(name,course,score) VALUES(?,?,?)",
        (name,course,score)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "id": new_id,
        "name": name,
        "course": course,
        "score": score,
        "grade": convert_grade(score)
    }),201

@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid JSON"}), 400
    name = data.get("name")
    course = data.get("course")
    score = data.get("score")
    if not name or not course or score is None:
        return jsonify({"error": "Missing fields"}), 400
    conn = get_db()
    cursor = conn.cursor()
    existing = cursor.execute("SELECT id FROM students WHERE id=?", (id,)).fetchone()
    if existing is None:
        conn.close()
        return jsonify({"error": "Student not found"}), 404
    cursor.execute("UPDATE students SET name=?, course=?, score=? WHERE id=?", (name, course, score, id))
    conn.commit()
    conn.close()
    return jsonify({"id": id, "name": name, "course": course, "score": score, "grade": convert_grade(score)}), 200

@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    """Deletes a student
    ---
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Student deleted successfully
      404:
        description: Student not found
    """
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Student deleted successfully"}), 200

if __name__ == "__main__":
    app.run(debug=True)
