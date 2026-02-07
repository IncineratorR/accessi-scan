# ♿ AccessiScan - Web Accessibility Audit Tool

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com)

> **Audit HTML for WCAG 2.1 compliance and make the web accessible for everyone.**

## 🎯 Problem It Solves

1 billion people worldwide have disabilities. AccessiScan helps ensure web content is accessible:
- **Developers** audit HTML during development
- **QA Teams** verify WCAG compliance before release
- **Designers** check color contrast ratios
- **Organizations** avoid accessibility lawsuits (ADA compliance)

## 🚀 Features

- **WCAG 2.1 Audit**: Checks alt text, headings, forms, landmarks, lang, viewport, skip nav, links
- **Color Contrast Checker**: Verify foreground/background contrast against AA/AAA standards
- **Severity Scoring**: Critical, High, Medium, Low issue classification
- **Grade System**: A through F accessibility grades
- **Fix Suggestions**: Actionable remediation for every issue

## 📦 Installation

```bash
git clone https://github.com/IncineratorR/accessi-scan.git
cd accessi-scan
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5007`

## 📄 License

MIT License
