from flask import Flask, render_template, request
from dotenv import load_dotenv
import os

# Gemini Assist SDK
from gem_assist import configure, get_response, format_response

# ------------------------------------------------------------------
# Load environment variables
# ------------------------------------------------------------------
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY not found. Please set it in your .env file.")

# Configure Gemini
configure(API_KEY)

# ------------------------------------------------------------------
# Flask Initialization
# ------------------------------------------------------------------
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        query = request.form.get("query", "").strip()

        if query:
            try:
                raw = get_response(query)
                result = format_response(raw)
            except Exception as e:
                # Forward-looking error governance
                result = f"⚠ Processing failed: {str(e)}"

    return render_template("home.html", output=result)


if __name__ == "__main__":
    # Enterprise standard: explicit host + debug toggle via env var
    app.run(host="0.0.0.0", port=5000, debug=os.getenv("DEBUG", "False") == "True")