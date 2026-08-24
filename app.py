from flask import Flask, render_template, request, redirect, send_from_directory, request
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Make sure uploads folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    files = os.listdir(UPLOAD_FOLDER)

    local_url = f"http://{request.host}"

    return render_template(
        "index.html",
        files=files,
        local_url=local_url
    )


@app.route("/upload", methods=["POST"])
def upload():

    files = request.files.getlist("file")

    for file in files:
        if file and file.filename:
            filename = secure_filename(file.filename)
            file.save(
                os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    filename
                )
            )

    return redirect("/")


@app.route("/download/<filename>")
def download(filename):
    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )