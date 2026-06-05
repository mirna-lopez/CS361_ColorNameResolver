from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import math

app = Flask(__name__)
CORS(app)

HEX_PATTERN = re.compile(r'^#[0-9A-Fa-f]{6}$')

# Named color library (name: (R, G, B))
NAMED_COLORS = {
    "Red": (255, 0, 0),
    "Dark Red": (139, 0, 0),
    "Crimson": (220, 20, 60),
    "Firebrick": (178, 34, 34),
    "Salmon": (250, 128, 114),
    "Coral": (255, 127, 80),
    "Tomato": (255, 99, 71),
    "Orange Red": (255, 69, 0),
    "Orange": (255, 165, 0),
    "Dark Orange": (255, 140, 0),
    "Gold": (255, 215, 0),
    "Yellow": (255, 255, 0),
    "Yellow Green": (154, 205, 50),
    "Chartreuse": (127, 255, 0),
    "Lime Green": (50, 205, 50),
    "Green": (0, 128, 0),
    "Dark Green": (0, 100, 0),
    "Forest Green": (34, 139, 34),
    "Olive": (128, 128, 0),
    "Olive Drab": (107, 142, 35),
    "Teal": (0, 128, 128),
    "Cyan": (0, 255, 255),
    "Dark Cyan": (0, 139, 139),
    "Light Cyan": (224, 255, 255),
    "Sky Blue": (135, 206, 235),
    "Deep Sky Blue": (0, 191, 255),
    "Dodger Blue": (30, 144, 255),
    "Blue": (0, 0, 255),
    "Royal Blue": (65, 105, 225),
    "Steel Blue": (70, 130, 180),
    "Midnight Blue": (25, 25, 112),
    "Navy": (0, 0, 128),
    "Midnight Navy": (44, 62, 80),
    "Indigo": (75, 0, 130),
    "Purple": (128, 0, 128),
    "Dark Purple": (48, 25, 52),
    "Violet": (238, 130, 238),
    "Orchid": (218, 112, 214),
    "Plum": (221, 160, 221),
    "Lavender": (230, 230, 250),
    "Magenta": (255, 0, 255),
    "Hot Pink": (255, 105, 180),
    "Deep Pink": (255, 20, 147),
    "Pink": (255, 192, 203),
    "Light Pink": (255, 182, 193),
    "Rose": (255, 0, 127),
    "Blush": (222, 93, 131),
    "Peach": (255, 218, 185),
    "Maroon": (128, 0, 0),
    "Brown": (165, 42, 42),
    "Saddle Brown": (139, 69, 19),
    "Sienna": (160, 82, 45),
    "Chocolate": (210, 105, 30),
    "Peru": (205, 133, 63),
    "Tan": (210, 180, 140),
    "Burlywood": (222, 184, 135),
    "Wheat": (245, 222, 179),
    "Sandy Brown": (244, 164, 96),
    "White": (255, 255, 255),
    "Snow": (255, 250, 250),
    "Ivory": (255, 255, 240),
    "Beige": (245, 245, 220),
    "Linen": (250, 240, 230),
    "Antique White": (250, 235, 215),
    "Light Gray": (211, 211, 211),
    "Silver": (192, 192, 192),
    "Dark Gray": (169, 169, 169),
    "Gray": (128, 128, 128),
    "Dim Gray": (105, 105, 105),
    "Slate Gray": (112, 128, 144),
    "Charcoal": (54, 69, 79),
    "Black": (0, 0, 0),
    "Mint": (189, 252, 201),
    "Aquamarine": (127, 255, 212),
    "Turquoise": (64, 224, 208),
    "Sage": (106, 153, 85),
    "Moss Green": (138, 154, 91),
    "Jade": (0, 168, 107),
    "Emerald": (80, 200, 120),
    "Seafoam": (159, 226, 191),
    "Powder Blue": (176, 224, 230),
    "Periwinkle": (204, 204, 255),
    "Cornflower Blue": (100, 149, 237),
    "Slate Blue": (106, 90, 205),
    "Mauve": (224, 176, 255),
    "Lilac": (200, 162, 200),
    "Thistle": (216, 191, 216),
    "Dusty Rose": (194, 145, 149),
    "Terracotta": (204, 78, 92),
    "Rust": (183, 65, 14),
    "Amber": (255, 191, 0),
    "Mustard": (255, 219, 88),
    "Cream": (255, 253, 208),
    "Champagne": (247, 231, 206),
}


def hex_to_rgb(hex_code):
    hex_code = hex_code.lstrip('#')
    return tuple(int(hex_code[i:i+2], 16) for i in (0, 2, 4))


def closest_color_name(hex_code):
    r, g, b = hex_to_rgb(hex_code)
    min_dist = float('inf')
    closest = "Unknown"

    for name, (nr, ng, nb) in NAMED_COLORS.items():
        dist = math.sqrt((r - nr)**2 + (g - ng)**2 + (b - nb)**2)
        if dist < min_dist:
            min_dist = dist
            closest = name

    return closest


@app.route('/resolve', methods=['POST'])
def resolve():
    data = request.get_json()

    if not data or 'colors' not in data:
        return jsonify({"error": "Request body must include a 'colors' key with an array of hex codes"}), 400

    colors = data['colors']

    if not isinstance(colors, list) or len(colors) < 1:
        return jsonify({"error": "colors must be a non-empty array of hex codes"}), 400

    if len(colors) > 10:
        return jsonify({"error": "Batch limit exceeded. Maximum of 10 hex codes per request"}), 400

    result = {}
    for color in colors:
        if not isinstance(color, str) or not HEX_PATTERN.match(color):
            return jsonify({"error": f"Invalid hex code: '{color}'. Expected format: #RRGGBB"}), 400
        result[color] = closest_color_name(color)

    return jsonify({"names": result}), 200


@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == '__main__':
    app.run(port=5302, debug=True)
