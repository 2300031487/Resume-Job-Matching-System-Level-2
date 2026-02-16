import os
import fitz
from flask import Flask, render_template, request
from skill_extractor1 import extract_skills
from score_calculator1 import calculate_score

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    # if any error occurs remove the comments for below two lines
    #job_skills=[]
    #resume_skills=[]
    if request.method == "POST":

        job_description = request.form.get("job_description")

        # Validate job description
        if not job_description or not job_description.strip():
            error = "Job description cannot be empty."
            return render_template("index1.html", error=error)

        # Check if file uploaded
        if "resume_file" not in request.files:
            error = "No resume file uploaded."
            return render_template("index1.html", error=error)

        file = request.files["resume_file"]

        if file.filename == "":
            error = "Please select a PDF file."
            return render_template("index1.html", error=error)

        if not file.filename.lower().endswith(".pdf"):
            error = "Only PDF files are allowed."
            return render_template("index1.html", error=error)

        # Save file
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        # Extract text using PyMuPDF
        resume_text = ""
        with fitz.open(filepath) as doc:
            for page in doc:
                resume_text += page.get_text()

        # Optional: delete file after extraction
        os.remove(filepath)

        # Extract skills
        job_skills = extract_skills(job_description)
        resume_skills = extract_skills(resume_text)

        # Calculate score
        result = calculate_score(job_skills, resume_skills)

    # return render_template("index1.html", result=result, error=error)

    return render_template(
    "index1.html",
    result=result,
    error=error,
    job_skills=job_skills,
    resume_skills=resume_skills
)


if __name__ == "__main__":
    app.run(debug=True)

