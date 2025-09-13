# from flask import Flask, render_template, request, redirect, url_for, session
# import db  # Your existing database file

# app = Flask(__name__, static_folder="static", template_folder="templates")
# app.secret_key = "your_secret_key_here"  # Needed for session management

# # Ensure DB
# db.init_db()

# # LOGIN PAGE
# @app.route("/login", methods=["GET", "POST"])
# def login():
#     error = None
#     if request.method == "POST":
#         username = request.form.get("username")
#         password = request.form.get("password")
#         # Hardcoded admin login
#         if username == "admin" and password == "admin123":

#             session["logged_in"] = True
#             return redirect(url_for("index"))
#         else:
#             error = "Invalid username or password!"
#     return render_template("login.html", error=error)

# # LOGOUT
# @app.route("/logout")
# def logout():
#     session.pop("logged_in", None)
#     return redirect(url_for("login"))

# # TASKS PAGE (index.html)
# @app.route("/")
# def index():
#     if not session.get("logged_in"):
#         return redirect(url_for("login"))
#     return render_template("index.html")

# # API: get all tasks
# @app.route("/api/tasks", methods=["GET"])
# def api_get_tasks():
#     if not session.get("logged_in"):
#         return {"error": "Unauthorized"}, 401
#     tasks = db.get_tasks()
#     return {"tasks": tasks}

# # API: add new task
# @app.route("/api/tasks", methods=["POST"])
# def api_add_task():
#     if not session.get("logged_in"):
#         return {"error": "Unauthorized"}, 401
#     data = request.get_json() or {}
#     title = data.get("title") or request.form.get("title")
#     if not title or not title.strip():
#         return {"error": "Title is required"}, 400
#     task_id = db.add_task(title.strip())
#     return {"id": task_id, "title": title.strip()}, 201

# # API: delete task
# @app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
# def api_delete_task(task_id):
#     if not session.get("logged_in"):
#         return {"error": "Unauthorized"}, 401
#     deleted = db.delete_task(task_id)
#     if deleted:
#         return {"deleted": True}
#     return {"deleted": False}, 404

# # API: toggle completed
# @app.route("/api/tasks/<int:task_id>/toggle", methods=["POST"])
# def api_toggle_task(task_id):
#     if not session.get("logged_in"):
#         return {"error": "Unauthorized"}, 401
#     updated = db.toggle_task(task_id)
#     if updated:
#         return {"toggled": True}
#     return {"toggled": False}, 404

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for, session
import db  # Your existing database file

app = Flask(__name__, static_folder="static", template_folder="templates")
app.secret_key = "your_secret_key_here"  # Needed for session management

# Ensure DB
db.init_db()

# LOGIN PAGE
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        # Validate user from DB
        if db.validate_user(username, password):
            session["logged_in"] = True
            session["username"] = username  # optional, to show logged in user
            return redirect(url_for("index"))
        else:
            error = "Invalid username or password!"
    return render_template("login.html", error=error)

# LOGOUT
@app.route("/logout")
def logout():
    session.pop("logged_in", None)
    session.pop("username", None)
    return redirect(url_for("login"))

# TASKS PAGE (index.html)
@app.route("/")
def index():
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    return render_template("index.html")

# API: get all tasks
@app.route("/api/tasks", methods=["GET"])
def api_get_tasks():
    if not session.get("logged_in"):
        return {"error": "Unauthorized"}, 401
    tasks = db.get_tasks()
    return {"tasks": tasks}

# API: add new task
@app.route("/api/tasks", methods=["POST"])
def api_add_task():
    if not session.get("logged_in"):
        return {"error": "Unauthorized"}, 401
    data = request.get_json() or {}
    title = data.get("title") or request.form.get("title")
    if not title or not title.strip():
        return {"error": "Title is required"}, 400
    task_id = db.add_task(title.strip())
    return {"id": task_id, "title": title.strip()}, 201

# API: delete task
@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def api_delete_task(task_id):
    if not session.get("logged_in"):
        return {"error": "Unauthorized"}, 401
    deleted = db.delete_task(task_id)
    if deleted:
        return {"deleted": True}
    return {"deleted": False}, 404

# API: toggle completed
@app.route("/api/tasks/<int:task_id>/toggle", methods=["POST"])
def api_toggle_task(task_id):
    if not session.get("logged_in"):
        return {"error": "Unauthorized"}, 401
    updated = db.toggle_task(task_id)
    if updated:
        return {"toggled": True}
    return {"toggled": False}, 404

if __name__ == "__main__":
    app.run(debug=True)

