"""
AccessibilityChecker - Audits HTML for WCAG 2.1 compliance issues.
"""

import re
from typing import Dict, List, Any


class AccessibilityChecker:
    """WCAG 2.1 accessibility audit engine."""
    
    def audit(self, html: str) -> Dict[str, Any]:
        issues = []
        passes = []
        
        # Images without alt text (WCAG 1.1.1)
        imgs = re.findall(r'<img\b([^>]*)/?>', html, re.IGNORECASE)
        imgs_no_alt = [i for i in imgs if 'alt=' not in i.lower()]
        if imgs_no_alt:
            issues.append({"rule": "1.1.1", "level": "A", "severity": "critical", "title": "Images Missing Alt Text",
                "description": f"{len(imgs_no_alt)} image(s) missing alt attribute", "fix": 'Add alt="" for decorative images or descriptive alt text for meaningful images',
                "count": len(imgs_no_alt), "wcag": "WCAG 1.1.1 - Non-text Content"})
        elif imgs:
            passes.append({"rule": "1.1.1", "title": "All images have alt attributes"})
        
        # Missing form labels (WCAG 1.3.1)
        inputs = re.findall(r'<input\b([^>]*)/?>', html, re.IGNORECASE)
        inputs_no_label = [i for i in inputs if 'aria-label' not in i.lower() and 'id=' not in i.lower() and 'type="hidden"' not in i.lower() and 'type="submit"' not in i.lower()]
        if inputs_no_label:
            issues.append({"rule": "1.3.1", "level": "A", "severity": "high", "title": "Form Inputs Missing Labels",
                "description": f"{len(inputs_no_label)} input(s) without associated labels", "fix": "Add <label for='id'> or aria-label attribute",
                "count": len(inputs_no_label), "wcag": "WCAG 1.3.1 - Info and Relationships"})
        
        # Missing heading structure (WCAG 1.3.1)
        headings = re.findall(r'<h([1-6])\b', html, re.IGNORECASE)
        if not headings:
            issues.append({"rule": "1.3.1", "level": "A", "severity": "medium", "title": "No Heading Structure",
                "description": "Page has no headings (h1-h6)", "fix": "Add proper heading hierarchy starting with h1",
                "count": 1, "wcag": "WCAG 1.3.1 - Info and Relationships"})
        elif headings and headings[0] != '1':
            issues.append({"rule": "1.3.1", "level": "A", "severity": "medium", "title": "Missing H1 Heading",
                "description": "First heading is not h1", "fix": "Start page heading hierarchy with h1",
                "count": 1, "wcag": "WCAG 1.3.1"})
        else:
            passes.append({"rule": "1.3.1", "title": "Heading hierarchy starts with h1"})
        
        # Missing lang attribute (WCAG 3.1.1)
        if not re.search(r'<html[^>]*\blang\s*=', html, re.IGNORECASE):
            issues.append({"rule": "3.1.1", "level": "A", "severity": "high", "title": "Missing Language Attribute",
                "description": "html element missing lang attribute", "fix": 'Add lang="en" (or appropriate language) to <html> tag',
                "count": 1, "wcag": "WCAG 3.1.1 - Language of Page"})
        else:
            passes.append({"rule": "3.1.1", "title": "Page language is specified"})
        
        # Missing viewport meta (WCAG 1.4.4)
        if not re.search(r'<meta[^>]*viewport', html, re.IGNORECASE):
            issues.append({"rule": "1.4.4", "level": "AA", "severity": "medium", "title": "Missing Viewport Meta",
                "description": "No viewport meta tag for responsive design", "fix": 'Add <meta name="viewport" content="width=device-width, initial-scale=1.0">',
                "count": 1, "wcag": "WCAG 1.4.4 - Resize Text"})
        elif re.search(r'maximum-scale\s*=\s*1|user-scalable\s*=\s*no', html, re.IGNORECASE):
            issues.append({"rule": "1.4.4", "level": "AA", "severity": "high", "title": "Zoom Disabled",
                "description": "Viewport meta prevents user zoom", "fix": "Remove maximum-scale=1 and user-scalable=no",
                "count": 1, "wcag": "WCAG 1.4.4"})
        
        # Missing skip navigation link (WCAG 2.4.1)
        if not re.search(r'(skip|jump)\s*(to|navigation|content|main)', html, re.IGNORECASE):
            issues.append({"rule": "2.4.1", "level": "A", "severity": "medium", "title": "Missing Skip Navigation",
                "description": "No skip-to-content link found", "fix": 'Add <a href="#main" class="skip-link">Skip to content</a> at the top',
                "count": 1, "wcag": "WCAG 2.4.1 - Bypass Blocks"})
        
        # Missing page title (WCAG 2.4.2)
        if not re.search(r'<title\b[^>]*>[^<]+</title>', html, re.IGNORECASE):
            issues.append({"rule": "2.4.2", "level": "A", "severity": "high", "title": "Missing Page Title",
                "description": "Page has no <title> element", "fix": "Add descriptive <title> in <head>",
                "count": 1, "wcag": "WCAG 2.4.2 - Page Titled"})
        else:
            passes.append({"rule": "2.4.2", "title": "Page has a title"})
        
        # Links without text (WCAG 2.4.4)
        empty_links = re.findall(r'<a\b[^>]*>\s*</a>', html, re.IGNORECASE)
        links_no_text = [l for l in re.findall(r'<a\b([^>]*)>', html, re.IGNORECASE) if 'aria-label' not in l.lower() and 'title=' not in l.lower()]
        icon_only_links = len(empty_links)
        if icon_only_links:
            issues.append({"rule": "2.4.4", "level": "A", "severity": "high", "title": "Empty Links",
                "description": f"{icon_only_links} link(s) with no text content", "fix": "Add text content or aria-label to links",
                "count": icon_only_links, "wcag": "WCAG 2.4.4 - Link Purpose"})
        
        # Missing ARIA landmarks (WCAG 1.3.1)
        has_main = bool(re.search(r'<main\b|role="main"', html, re.IGNORECASE))
        has_nav = bool(re.search(r'<nav\b|role="navigation"', html, re.IGNORECASE))
        if not has_main:
            issues.append({"rule": "1.3.1", "level": "A", "severity": "medium", "title": "Missing Main Landmark",
                "description": "No <main> element or role='main'", "fix": "Wrap main content in <main> element",
                "count": 1, "wcag": "WCAG 1.3.1"})
        
        # Inline event handlers (accessibility concern)
        inline_handlers = re.findall(r'\bon\w+\s*=\s*"', html, re.IGNORECASE)
        if len(inline_handlers) > 5:
            issues.append({"rule": "4.1.2", "level": "A", "severity": "low", "title": "Inline Event Handlers",
                "description": f"{len(inline_handlers)} inline event handlers (may not be keyboard accessible)", "fix": "Use addEventListener and ensure keyboard accessibility",
                "count": len(inline_handlers), "wcag": "WCAG 4.1.2"})
        
        # Score calculation
        critical = sum(1 for i in issues if i["severity"] == "critical")
        high = sum(1 for i in issues if i["severity"] == "high")
        medium = sum(1 for i in issues if i["severity"] == "medium")
        low = sum(1 for i in issues if i["severity"] == "low")
        
        score = max(0, 100 - critical * 20 - high * 12 - medium * 6 - low * 3)
        
        return {
            "issues": sorted(issues, key=lambda x: {"critical":0,"high":1,"medium":2,"low":3}[x["severity"]]),
            "passes": passes,
            "score": score,
            "grade": "A" if score >= 90 else "B" if score >= 75 else "C" if score >= 60 else "D" if score >= 40 else "F",
            "summary": {"total_issues": len(issues), "critical": critical, "high": high, "medium": medium, "low": low, "passes": len(passes)},
            "wcag_level": "AA" if critical == 0 and high == 0 else "Partial A" if critical == 0 else "Non-compliant"
        }
