
from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash, abort
)
from sqlite3 import IntegrityError
from app.database import get_db

main = Blueprint("main", __name__)


@main.route("/", methods=["GET", "POST"])
def index():
    db = get_db()

    # Add student
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        department = request.form.get("department", "").strip()
        reg_no = request.form.get("registration_number", "").strip()

        if not all([name, email, department, reg_no]):
            flash("All fields are required.", "error")
            return redirect(url_for("main.index"))

        try:
            db.execute("""
                INSERT INTO students
                (name, email, department, registration_number)
                VALUES (?, ?, ?, ?)
            """, (name, email, department, reg_no))

            db.commit()
            flash("Student added successfully!", "success")

        except IntegrityError:
            db.rollback()
            flash("Email or registration number already exists.", "error")

        return redirect(url_for("main.index"))

    # Search students
    search = request.args.get("search", "").strip()

    if search:
        search_value = f"%{search}%"

        students = db.execute("""
            SELECT * FROM students
            WHERE name LIKE ?
               OR email LIKE ?
               OR registration_number LIKE ?
            ORDER BY id DESC
        """, (search_value, search_value, search_value)).fetchall()

    else:
        students = db.execute(
            "SELECT * FROM students ORDER BY id DESC"
        ).fetchall()

    return render_template(
        "index.html",
        students=students,
        search=search
    )


# Update student
@main.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    db = get_db()

    student = db.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    if student is None:
        abort(404)

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        department = request.form.get("department", "").strip()
        reg_no = request.form.get("registration_number", "").strip()

        if not all([name, email, department, reg_no]):
            flash("All fields are required.", "error")
            return redirect(
                url_for("main.edit_student", student_id=student_id)
            )

        try:
            db.execute("""
                UPDATE students
                SET name = ?, email = ?, department = ?,
                    registration_number = ?
                WHERE id = ?
            """, (name, email, department, reg_no, student_id))

            db.commit()
            flash("Student updated successfully!", "success")

        except IntegrityError:
            db.rollback()
            flash("Email or registration number already exists.", "error")
            return redirect(
                url_for("main.edit_student", student_id=student_id)
            )

        return redirect(url_for("main.index"))

    return render_template("edit.html", student=student)


# Delete student
@main.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    db = get_db()

    db.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    db.commit()
    flash("Student deleted successfully!", "success")

    return redirect(url_for("main.index"))
