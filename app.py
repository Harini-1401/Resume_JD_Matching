from flask import Flask, render_template, request
import os
from utils.resume_parser import extract_text_from_pdf, extract_text_from_docx

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    resume = request.files["resume"]
    jd_text = request.form["jd"]

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], resume.filename)
    resume.save(filepath)

    # Extract resume text
    if resume.filename.endswith(".pdf"):
        resume_text = extract_text_from_pdf(filepath)

    elif resume.filename.endswith(".docx"):
        resume_text = extract_text_from_docx(filepath)

    else:
        return "Unsupported file format"

    print("Resume Text:")
    print(resume_text[:500])  # print first 500 characters

    print("Job Description:")
    print(jd_text)

    return "Resume Uploaded and Text Extracted Successfully"



if __name__ == "__main__":
    app.run(debug=True)