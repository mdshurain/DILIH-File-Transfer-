const dropBox = document.querySelector("#dropBox");
const sendBox = document.querySelector("#sendBox");
const fileInput = document.querySelector("#fileInput");
const selectedFile = document.querySelector("#selectedFile");
const uploadButton = document.querySelector("#uploadButton");

const uploadProgress = document.querySelector("#uploadProgress");
const uploadStatus = document.querySelector("#uploadStatus");
const uploadPercent = document.querySelector("#uploadPercent");
const progressBar = document.querySelector("#progressBar");
const cyclist = document.querySelector("#cyclist");
const uploadSize = document.querySelector("#uploadSize");

let selectedFiles = [];


// =========================
// FILE SELECTION
// =========================

fileInput.addEventListener("change", function () {

    selectedFiles = Array.from(fileInput.files);

    handleFiles(selectedFiles);

});


// =========================
// DRAG OVER
// =========================

dropBox.addEventListener("dragover", function (event) {

    event.preventDefault();

    dropBox.style.borderColor = "white";

    dropBox.style.boxShadow =
        "0 0 15px white, 0 0 35px white, 0 0 70px rgba(255,255,255,0.7)";

});


// =========================
// DRAG LEAVE
// =========================

dropBox.addEventListener("dragleave", function () {

    dropBox.style.borderColor = "white";

});


// =========================
// DROP
// =========================

dropBox.addEventListener("drop", function (event) {

    event.preventDefault();

    const files = Array.from(event.dataTransfer.files);

    if (files.length === 0) {
        return;
    }

    selectedFiles = files;

    handleFiles(selectedFiles);

});


// =========================
// HANDLE FILES
// =========================

function handleFiles(files) {

    if (!files || files.length === 0) {

        selectedFile.textContent =
            "No files selected";

        sendBox.classList.remove("ready");

        return;
    }


    if (files.length === 1) {

        selectedFile.textContent =
            files[0].name;

    } else {

        selectedFile.textContent =
            files.length + " files selected";

    }


    // Activate SEND IT

    sendBox.classList.add("ready");

    sendBox.style.opacity = "1";

    console.log("SEND IT IS READY");
}


// =========================
// UPLOAD BUTTON
// =========================

uploadButton.addEventListener("click", function () {

    uploadFiles();

});


// =========================
// UPLOAD FILES
// =========================

function uploadFiles() {

    if (selectedFiles.length === 0) {

        alert("Please select a file first.");

        return;
    }


    uploadProgress.style.display = "block";

    uploadStatus.textContent = "UPLOADING...";

    uploadPercent.textContent = "0%";

    progressBar.style.width = "0%";

    cyclist.style.left = "0%";

    uploadSize.textContent =
        "0 MB / " + getTotalSizeMB() + " MB";


    uploadSingleFile(0);

}


// =========================
// UPLOAD FILE ONE BY ONE
// =========================

function uploadSingleFile(index) {

    if (index >= selectedFiles.length) {

        uploadComplete();

        return;
    }


    const file = selectedFiles[index];

    const formData = new FormData();

    formData.append("file", file);


    const xhr = new XMLHttpRequest();


    // =========================
    // PROGRESS
    // =========================

    xhr.upload.addEventListener(
        "progress",
        function (event) {

            if (!event.lengthComputable) {
                return;
            }


            const currentProgress =
                event.loaded / event.total;


            const totalProgress =
                (
                    index +
                    currentProgress
                ) / selectedFiles.length;


            const percent =
                Math.round(
                    totalProgress * 100
                );


            progressBar.style.width =
                percent + "%";


            cyclist.style.left =
                percent + "%";


            uploadPercent.textContent =
                percent + "%";


            const totalBytes =
                getTotalSizeBytes();


            const uploadedBytesBefore =
                getUploadedBytes(index);


            const uploadedBytes =
                uploadedBytesBefore +
                event.loaded;


            uploadSize.textContent =
                formatMB(uploadedBytes)
                + " MB / "
                + formatMB(totalBytes)
                + " MB";

        }
    );


    // =========================
    // UPLOAD COMPLETE
    // =========================

    xhr.addEventListener(
        "load",
        function () {

            if (xhr.status === 200) {

                uploadSingleFile(index + 1);

            } else {

                uploadStatus.textContent =
                    "UPLOAD FAILED";

                console.error(
                    "Upload failed:",
                    xhr.responseText
                );

            }

        }
    );


    // =========================
    // ERROR
    // =========================

    xhr.addEventListener(
        "error",
        function () {

            uploadStatus.textContent =
                "UPLOAD FAILED";

            console.error(
                "Network error during upload."
            );

        }
    );


    // =========================
    // SEND REQUEST
    // =========================

    xhr.open(
        "POST",
        "/upload",
        true
    );

    xhr.send(formData);

}


// =========================
// TOTAL SIZE
// =========================

function getTotalSizeBytes() {

    return selectedFiles.reduce(
        function (total, file) {

            return total + file.size;

        },
        0
    );

}


function getTotalSizeMB() {

    return formatMB(
        getTotalSizeBytes()
    );

}


// =========================
// PREVIOUS FILES SIZE
// =========================

function getUploadedBytes(index) {

    let total = 0;

    for (let i = 0; i < index; i++) {

        total += selectedFiles[i].size;

    }

    return total;

}


// =========================
// FORMAT MB
// =========================

function formatMB(bytes) {

    return (
        bytes /
        (1024 * 1024)
    ).toFixed(2);

}


// =========================
// UPLOAD COMPLETE
// =========================

function uploadComplete() {

    uploadStatus.textContent =
        "UPLOAD COMPLETE";

    uploadPercent.textContent =
        "100%";

    progressBar.style.width =
        "100%";

    cyclist.style.left =
        "100%";

    uploadSize.textContent =
        getTotalSizeMB()
        + " MB / "
        + getTotalSizeMB()
        + " MB";


    // Wait a moment, then refresh
    // so Flask renders the file list.

    setTimeout(
        function () {

            window.location.reload();

        },
        1000
    );

}
// =========================
// QR CODE
// =========================

// =========================
// QR CODE
// =========================

const qrButton = document.querySelector("#qrButton");
const qrPanel = document.querySelector("#qrPanel");
const qrCode = document.querySelector("#qrcode");

const localURL = document.querySelector("#qrAddress").textContent.trim();

new QRCode(qrCode, {
    text: localURL,
    width: 180,
    height: 180,
    colorDark: "#000000",
    colorLight: "#ffffff",
    correctLevel: QRCode.CorrectLevel.H
});

qrButton.addEventListener("click", function () {

    qrPanel.classList.toggle("show");

});
