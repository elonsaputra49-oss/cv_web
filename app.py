from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "secretkey123"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
ALLOWED_EXTENSIONS = {'pdf', 'docx'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def beranda():
    return render_template("beranda.html")


@app.route("/tentang")
def tentang():
    return render_template("tentang.html")


@app.route("/pendidikan")
def pendidikan():
    return render_template("pendidikan.html")


@app.route("/pengalaman")
def pengalaman():
    return render_template("pengalaman.html")


@app.route("/dokumen", methods=["GET", "POST"])
def dokumen():
    if request.method == "POST":
        if 'file' not in request.files:
            flash("Tidak ada file")
            return redirect(request.url)

        file = request.files['file']

        if file.filename == '':
            flash("Pilih file dulu")
            return redirect(request.url)

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            flash("File berhasil diupload")
            return redirect(url_for('dokumen'))
        else:
            flash("Hanya PDF dan DOCX yang diizinkan")

    files = os.listdir(UPLOAD_FOLDER)
    return render_template("dokumen.html", files=files)


@app.route("/download/<filename>")
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)


@app.route("/delete/<filename>")
def delete_file(filename):
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    if os.path.exists(file_path):
        os.remove(file_path)
        flash("File berhasil dihapus")
    return redirect(url_for('dokumen'))


if __name__ == "__main__":
    app.run(debug=True)