from flask import Flask, render_template, request, redirect, send_from_directory
import os
import uuid
import shutil
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# =========================
# GET / CREATE ROOM
# =========================

def get_room():

    room_id = request.args.get("room")

    if not room_id:
        room_id = uuid.uuid4().hex[:8]

    # Only allow simple room IDs
    room_id = secure_filename(room_id)

    room_folder = os.path.join(
        app.config["UPLOAD_FOLDER"],
        room_id
    )

    os.makedirs(room_folder, exist_ok=True)

    return room_id, room_folder


# =========================
# HOME
# =========================

@app.route("/")
def home():

    room_id, room_folder = get_room()

    files = os.listdir(room_folder)

    # Always use the actual live website URL
    base_url = request.host_url.rstrip("/")

    return render_template(
        "index.html",
        files=files,
        room_id=room_id,
        base_url=base_url
    )


# =========================
# UPLOAD
# =========================

@app.route("/upload", methods=["POST"])
def upload():

    room_id, room_folder = get_room()

    files = request.files.getlist("file")

    for file in files:

        if file and file.filename:

            filename = secure_filename(file.filename)

            if not filename:
                continue

            file.save(
                os.path.join(
                    room_folder,
                    filename
                )
            )

    return redirect("/?room=" + room_id)


# =========================
# DOWNLOAD
# =========================

@app.route("/download/<filename>")
def download(filename):

    room_id, room_folder = get_room()

    filename = secure_filename(filename)

    filepath = os.path.join(
        room_folder,
        filename
    )

    if not os.path.isfile(filepath):
        return "File not found", 404

    return send_from_directory(
        room_folder,
        filename,
        as_attachment=True
    )


# =========================
# DELETE
# =========================

@app.route("/delete/<filename>", methods=["POST"])
def delete(filename):

    room_id, room_folder = get_room()

    filename = secure_filename(filename)

    filepath = os.path.join(
        room_folder,
        filename
    )

    if os.path.isfile(filepath):
        os.remove(filepath)

    return redirect("/?room=" + room_id)


# =========================
# RUN LOCALLY
# =========================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
