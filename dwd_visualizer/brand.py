"""
DWD Brand Guidelines for DA DRIP Visualizer v4.2

Contains brand colors, logo descriptions, and style guidelines.
"""

from typing import Dict


# DWD Brand Colors (Hex Codes)
DWD_BRAND_GUIDELINES = {
    "colors": {
        "purple": "#6A0DAD",
        "gold": "#FFD700",
        "black": "#0A0A0A",
        "neon_pink": "#FF206E",
        "electric_blue": "#00F5FF",
    },
    "branding": {
        "logo": "Stylized 'D' with dollar-sign lines",
        "tagline": "Dough Pour Down Productions",
        "vibe": ["Outlaw", "Southern", "Luxury", "Street"],
    },
    "ui_design": {
        "colors": ["Purple", "Gold", "Black", "Neon Pink", "Electric Blue"],
        "accents": ["Animated logo", "Gradient buttons", "Gold/chrome highlights"],
        "layout": "Sleek, novice-friendly but pro-powerful",
    }
}


class DWDColors:
    """DWD Brand Color Constants"""
    PURPLE = "#6A0DAD"
    GOLD = "#FFD700"
    BLACK = "#0A0A0A"
    NEON_PINK = "#FF206E"
    ELECTRIC_BLUE = "#00F5FF"


class DWDLogo:
    """DWD Logo Description"""
    DESCRIPTION = "Stylized 'D' with dollar-sign lines"
    TAGLINE = "Dough Pour Down Productions"
    VIBE = ["Outlaw", "Southern", "Luxury", "Street"]


def get_dwd_emblem_description(style: str = "gold", placement: str = "upper right") -> str:
    """Get a DWD emblem description for prompts"""
    styles = {
        "gold": f"DWD emblem (gold 'D' with dollar-sign lines)",
        "silver": f"DWD emblem (silver 'D' with dollar-sign lines)",
        "electric_blue": f"DWD emblem (electric blue 'D' with dollar-sign lines)",
        "neon_pink": f"DWD emblem (neon pink 'D' with dollar-sign lines)",
        "fire": f"DWD fire sigil (flaming 'D' with dollar-sign lines)",
        "crown": f"DWD crown emblem",
    }
    
    placements = {
        "upper right": "subtly watermarked in the upper right corner",
        "lower left": "subtly watermarked in the lower left corner",
        "center": "prominently displayed in the center",
        "floating": "floating in the air emitting a soft gold aura",
        "on vehicle": "as a decal on the vehicle",
        "on wall": "graffitied on the wall",
    }
    
    style_desc = styles.get(style, styles["gold"])
    placement_desc = placements.get(placement, placements["upper right"])
    
    return f"{style_desc} {placement_desc}"
