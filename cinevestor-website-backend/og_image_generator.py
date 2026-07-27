# og_image_generator.py

from PIL import Image, ImageDraw, ImageFont
import textwrap
import os


def generate_project_og_image(
    title: str,
    tagline: str,
    poster_path: str,
    output_path: str
):
    """
    Generates a PREMIUM 1200x630 OG image for Cinevestor projects
    Focused on WhatsApp / Facebook / LinkedIn sharing
    """

    # ---------------- SAFETY ----------------
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    if not os.path.exists(poster_path):
        raise FileNotFoundError(f"Poster not found: {poster_path}")

    # ---------------- BASE IMAGE ----------------
    base = Image.open(poster_path).convert("RGBA")
    base = base.resize((1200, 630))

    # Dark cinematic overlay
    overlay = Image.new("RGBA", base.size, (0, 0, 0, 180))
    base = Image.alpha_composite(base, overlay)

    draw = ImageDraw.Draw(base)

    # ---------------- FONTS ----------------
    title_font = ImageFont.truetype(
        "assets/fonts/Inter_18pt-Bold.ttf", 64
    )
    desc_font = ImageFont.truetype(
        "assets/fonts/Inter_24pt-Regular.ttf", 36
    )
    badge_font = ImageFont.truetype(
        "assets/fonts/Inter_24pt-Regular.ttf", 28
    )

    # ---------------- TITLE ----------------
    y = 150
    for line in textwrap.wrap(title.upper(), width=22):
        draw.text((80, y), line, font=title_font, fill="white")
        y += 74

    # ---------------- TAGLINE ----------------
    y += 10
    for line in textwrap.wrap(tagline, width=40):
        draw.text((80, y), line, font=desc_font, fill="#dddddd")
        y += 46

    # ---------------- BADGE ----------------
    badge_text = "🎬 CINEVESTOR EXCLUSIVE FILM PROJECT"
    draw.text(
        (80, 560),
        badge_text,
        font=badge_font,
        fill="#bbbbbb"
    )

    # ---------------- SAVE ----------------
    base.convert("RGB").save(output_path, "JPEG", quality=92)
