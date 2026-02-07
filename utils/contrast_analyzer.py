"""
ContrastAnalyzer - WCAG color contrast checker.
"""

import re
from typing import Dict


class ContrastAnalyzer:
    """Checks color contrast ratios per WCAG 2.1 guidelines."""
    
    def check(self, fg: str, bg: str) -> Dict:
        fg_rgb = self._hex_to_rgb(fg)
        bg_rgb = self._hex_to_rgb(bg)
        
        if not fg_rgb or not bg_rgb:
            return {"error": "Invalid color format. Use hex (#RRGGBB)"}
        
        fg_lum = self._relative_luminance(*fg_rgb)
        bg_lum = self._relative_luminance(*bg_rgb)
        
        ratio = self._contrast_ratio(fg_lum, bg_lum)
        
        return {
            "foreground": fg,
            "background": bg,
            "contrast_ratio": round(ratio, 2),
            "wcag_aa_normal": ratio >= 4.5,
            "wcag_aa_large": ratio >= 3.0,
            "wcag_aaa_normal": ratio >= 7.0,
            "wcag_aaa_large": ratio >= 4.5,
            "rating": "Excellent" if ratio >= 7.0 else "Good" if ratio >= 4.5 else "Fair" if ratio >= 3.0 else "Poor",
            "details": {
                "normal_text_aa": f"{'✅ Pass' if ratio >= 4.5 else '❌ Fail'} (need 4.5:1, got {ratio:.1f}:1)",
                "large_text_aa": f"{'✅ Pass' if ratio >= 3.0 else '❌ Fail'} (need 3.0:1, got {ratio:.1f}:1)",
                "normal_text_aaa": f"{'✅ Pass' if ratio >= 7.0 else '❌ Fail'} (need 7.0:1, got {ratio:.1f}:1)",
                "large_text_aaa": f"{'✅ Pass' if ratio >= 4.5 else '❌ Fail'} (need 4.5:1, got {ratio:.1f}:1)",
            }
        }
    
    def _hex_to_rgb(self, hex_color: str):
        hex_color = hex_color.lstrip('#')
        if len(hex_color) == 3:
            hex_color = ''.join(c*2 for c in hex_color)
        if len(hex_color) != 6:
            return None
        try:
            return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        except ValueError:
            return None
    
    def _relative_luminance(self, r: int, g: int, b: int) -> float:
        def linearize(c):
            c = c / 255.0
            return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
        return 0.2126 * linearize(r) + 0.7152 * linearize(g) + 0.0722 * linearize(b)
    
    def _contrast_ratio(self, l1: float, l2: float) -> float:
        lighter = max(l1, l2)
        darker = min(l1, l2)
        return (lighter + 0.05) / (darker + 0.05)
