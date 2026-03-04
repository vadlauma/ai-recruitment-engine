from flask import Flask, request, jsonify
from flask_cors import CORS
from matcher import match_resume

app = Flask(__name__)
# allow requests from frontend running on different origin (eg file:// or localhost)
CORS(app)

# Route for matching resume and job description
@app.route("/match", methods=["POST"])
def match():

    try:
        data = request.json

        # Get resume and job description from frontend
        resume_text = data.get("resume_text")
        job_description = data.get("job_description")

        # Check if data is missing
        if not resume_text or not job_description:
            return jsonify({
                "error": "Resume text and Job description are required"
            }), 400

        # Call matching function
        result = match_resume(resume_text, job_description)

        # return as-is; frontend expects JSON with match_score, matched_skills, missing_skills
        return jsonify(result)

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# Health check route
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


# Run server
if __name__ == "__main__":
    app.run(debug=True)