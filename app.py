from flask import Flask, render_template, request, redirect, send_from_directory, session
import os
import uuid
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Secret key for browser sessions
app.secret_key = "dilih-secret-key-change-this-later"

# Main upload folder
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Make sure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# =========================
# GET USER SESSION FOLDER
# =========================

def get_user_folder():

    if "user_id" not in session:
        session["user_id"] = str(uuid.uuid4())

    user_folder = os.path.join(
        app.config["UPLOAD_FOLDER"],
        session["user_id"]
    )

    os.makedirs(user_folder, exist_ok=True)

    return user_folder


# =========================
# HOME
# =========================

@app.route("/")
def home():

    user_folder = get_user_folder()

    files = os.listdir(user_folder)

    local_url = request.host_url.rstrip("/")

    return render_template(
        "index.html",
        files=files,
        local_url=local_url
    )


# =========================
# UPLOAD
# =========================

@app.route("/upload", methods=["POST"])
def upload():

    user_folder = get_user_folder()

    files = request.files.getlist("file")

    for file in files:

        if file and file.filename:

            filename = secure_filename(file.filename)

            file.save(
                os.path.join(
                    user_folder,
                    filename
                )
            )

    return redirect("/")


# =========================
# DOWNLOAD
# =========================

@app.route("/download/<filename>")
def download(filename):

    user_folder = get_user_folder()

    filepath = os.path.join(
        user_folder,
        secure_filename(filename)
    )

    if not os.path.isfile(filepath):
        return "File not found", 404

    return send_from_directory(
        user_folder,
        secure_filename(filename),
        as_attachment=True
    )


# =========================
# DELETE
# =========================

@app.route("/delete/<filename>", methods=["POST"])
def delete(filename):

    user_folder = get_user_folder()

    filepath = os.path.join(
        user_folder,
        secure_filename(filename)
    )

    if os.path.isfile(filepath):
        os.remove(filepath)

    return redirect("/")


# =========================
# RUN LOCALLY
# =========================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
