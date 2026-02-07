"""
AccessiScan - Web Accessibility Audit Tool
Analyzes HTML for WCAG 2.1 compliance, color contrast, and accessibility issues.
"""

from flask import Flask, render_template, request, jsonify
from utils.accessibility_checker import AccessibilityChecker
from utils.contrast_analyzer import ContrastAnalyzer

app = Flask(__name__)
checker = AccessibilityChecker()
contrast = ContrastAnalyzer()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/audit", methods=["POST"])
def audit_html():
    data = request.get_json()
    html = data.get("html", "")
    if not html.strip():
        return jsonify({"error": "No HTML provided"}), 400
    results = checker.audit(html)
    return jsonify(results)


@app.route("/api/contrast", methods=["POST"])
def check_contrast():
    data = request.get_json()
    fg = data.get("foreground", "#000000")
    bg = data.get("background", "#ffffff")
    result = contrast.check(fg, bg)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True, port=5007)
