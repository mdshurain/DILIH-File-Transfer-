from flask import Flask, render_template, request, redirect, send_from_directory, make_response
import os
import uuid
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# =========================
# GET OR CREATE ROOM
# =========================

def get_room():

    room_id = request.args.get("room")

    if room_id:
        room_id = secure_filename(room_id)

        if room_id:
            return room_id

    room_id = request.cookies.get("dilih_room")

    if room_id:
        room_id = secure_filename(room_id)

        if room_id:
            return room_id

    return uuid.uuid4().hex[:8]


# =========================
# HOME
# =========================

@app.route("/")
def home():

    room_id = get_room()

    room_folder = os.path.join(
        UPLOAD_FOLDER,
        room_id
    )

    os.makedirs(room_folder, exist_ok=True)

    files = os.listdir(room_folder)

    base_url = request.host_url.rstrip("/")

    page_url = (
        base_url +
        "/?room=" +
        room_id
    )

    # If someone opens the main URL,
    # give them their own room and remember it.
    if not request.args.get("room"):

        response = make_response(
            redirect(
                "/?room=" + room_id
            )
        )

        response.set_cookie(
            "dilih_room",
            room_id,
            max_age=60 * 60 * 24
        )

        return response


    response = make_response(
        render_template(
            "index.html",
            files=files,
            room_id=room_id,
            page_url=page_url
        )
    )

    response.set_cookie(
        "dilih_room",
        room_id,
        max_age=60 * 60 * 24
    )

    return response


# =========================
# UPLOAD
# =========================

@app.route("/upload", methods=["POST"])
def upload():

    room_id = request.args.get("room")

    if not room_id:
        return "Room missing", 400

    room_id = secure_filename(room_id)

    room_folder = os.path.join(
        UPLOAD_FOLDER,
        room_id
    )

    os.makedirs(room_folder, exist_ok=True)

    files = request.files.getlist("file")

    for file in files:

        if file and file.filename:

            filename = secure_filename(
                file.filename
            )

            if filename:

                file.save(
                    os.path.join(
                        room_folder,
                        filename
                    )
                )

    return redirect(
        "/?room=" + room_id
    )


# =========================
# DOWNLOAD
# =========================

@app.route("/download/<filename>")
def download(filename):

    room_id = request.args.get("room")

    if not room_id:
        return "Room missing", 400

    room_id = secure_filename(room_id)
    filename = secure_filename(filename)

    room_folder = os.path.join(
        UPLOAD_FOLDER,
        room_id
    )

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

    room_id = request.args.get("room")

    if not room_id:
        return "Room missing", 400

    room_id = secure_filename(room_id)
    filename = secure_filename(filename)

    room_folder = os.path.join(
        UPLOAD_FOLDER,
        room_id
    )

    filepath = os.path.join(
        room_folder,
        filename
    )

    if os.path.isfile(filepath):
        os.remove(filepath)

    return redirect(
        "/?room=" + room_id
    )


# =========================
# RUN
# =========================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
