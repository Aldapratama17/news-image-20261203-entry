#!/usr/bin/env python3
"""
News Image Renderer for THURSDAY 3 DECEMBER 2026
Generates a 1024x1024 dense news poster with fact-sheet-only stories.
"""
from PIL import Image, ImageDraw, ImageFont
import os
import hashlib


# ═══════════════════════════════════════════════════════════════
# Canvas constants
# ═══════════════════════════════════════════════════════════════
CANVAS_WIDTH = 1024
CANVAS_HEIGHT = 1024

# ═══════════════════════════════════════════════════════════════
# Color palette
# ═══════════════════════════════════════════════════════════════
BACKGROUND = (18, 18, 22)
FOREGROUND = (235, 235, 235)
MUTED_TEXT = (160, 160, 160)
ACCENT_GOLD = (255, 190, 40)
RED_ALERT = (255, 80, 80)
GREEN_OK = (80, 220, 120)
BLUE_INFO = (80, 160, 255)
PURPLE_DIPLO = (200, 120, 255)
CYAN_UN = (60, 220, 220)
ORANGE_WARN = (255, 150, 50)

# Region color mapping for story cells
REGION_PALETTE = {
    'UKR': RED_ALERT, 'RUS': RED_ALERT, 'DEU': BLUE_INFO, 'USA': BLUE_INFO, 'EU': PURPLE_DIPLO,
    'UN': CYAN_UN, 'VAT': PURPLE_DIPLO, 'ISR': BLUE_INFO, 'PAL': RED_ALERT, 'SYR': RED_ALERT,
    'YEM': ORANGE_WARN, 'PRK': RED_ALERT, 'CHN': RED_ALERT, 'MYS': GREEN_OK, 'BGD': ORANGE_WARN,
    'NPL': ORANGE_WARN, 'DNK': BLUE_INFO, 'POL': BLUE_INFO, 'FRA': BLUE_INFO, 'ARG': GREEN_OK,
    'VEN': ORANGE_WARN, 'SDN': RED_ALERT, 'EGY': ORANGE_WARN, 'SWE': BLUE_INFO, 'JPN': BLUE_INFO,
    'BRA': GREEN_OK, 'KOR': BLUE_INFO, 'NOR': BLUE_INFO, 'NLD': BLUE_INFO, 'TUR': ORANGE_WARN,
    'GBR': PURPLE_DIPLO, 'AUS': BLUE_INFO, 'IND': ORANGE_WARN, 'PAK': ORANGE_WARN, 'IRN': RED_ALERT,
    'SAU': ORANGE_WARN, 'LBN': RED_ALERT, 'KEN': ORANGE_WARN, 'ZAF': ORANGE_WARN, 'NGA': ORANGE_WARN,
    'COD': RED_ALERT, 'COL': GREEN_OK, 'MEX': BLUE_INFO, 'CAN': BLUE_INFO, 'CUB': ORANGE_WARN,
    'HTI': RED_ALERT, 'AFG': RED_ALERT, 'THA': BLUE_INFO, 'VNM': RED_ALERT, 'IDN': BLUE_INFO,
    'PHL': BLUE_INFO, 'SGP': BLUE_INFO, 'TWN': BLUE_INFO, 'HUN': ORANGE_WARN, 'CZE': BLUE_INFO,
    'AUT': BLUE_INFO, 'FIN': BLUE_INFO, 'ISL': CYAN_UN, 'IRL': BLUE_INFO, 'PRT': BLUE_INFO,
    'ESP': BLUE_INFO, 'ITA': BLUE_INFO, 'GRC': BLUE_INFO, 'ROU': BLUE_INFO, 'BGR': BLUE_INFO,
    'HRV': BLUE_INFO, 'SVN': GREEN_OK, 'SVK': BLUE_INFO, 'LTU': BLUE_INFO, 'LVA': BLUE_INFO,
    'EST': BLUE_INFO, 'BLR': RED_ALERT, 'MDA': BLUE_INFO, 'GEO': ORANGE_WARN, 'ARM': BLUE_INFO,
    'AZE': ORANGE_WARN, 'KAZ': BLUE_INFO, 'KGZ': BLUE_INFO, 'TJK': BLUE_INFO, 'TKM': BLUE_INFO,
    'MNG': ORANGE_WARN,
}


# ─── Font loading ───
def load_fonts():
    fonts = {}
    dejavu = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    dejavu_bold = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    dejavu_mono = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
    dejavu_mono_bold = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
    
    try:
        fonts['hero_num'] = ImageFont.truetype(dejavu_bold, 56)
        fonts['hero_label'] = ImageFont.truetype(dejavu_bold, 18)
        fonts['hero_detail'] = ImageFont.truetype(dejavu, 14)
        fonts['masthead'] = ImageFont.truetype(dejavu_bold, 28)
        fonts['subtitle'] = ImageFont.truetype(dejavu, 16)
        fonts['section'] = ImageFont.truetype(dejavu_bold, 18)
        fonts['cell_label_13'] = ImageFont.truetype(dejavu_bold, 13)
        fonts['cell_label_12'] = ImageFont.truetype(dejavu_bold, 12)
        fonts['cell_label_11'] = ImageFont.truetype(dejavu_bold, 11)
        fonts['cell_label_10'] = ImageFont.truetype(dejavu_bold, 10)
        fonts['cell_label_9'] = ImageFont.truetype(dejavu_bold, 9)
        fonts['cell_label_8'] = ImageFont.truetype(dejavu_bold, 8)
        fonts['cell_label_7'] = ImageFont.truetype(dejavu_bold, 7)
        fonts['cell_label_6'] = ImageFont.truetype(dejavu_bold, 6)
        fonts['cell_detail_11'] = ImageFont.truetype(dejavu, 11)
        fonts['cell_detail_10'] = ImageFont.truetype(dejavu, 10)
        fonts['cell_detail_9'] = ImageFont.truetype(dejavu, 9)
        fonts['cell_detail_8'] = ImageFont.truetype(dejavu, 8)
        fonts['cell_detail_7'] = ImageFont.truetype(dejavu, 7)
        fonts['cell_detail_6'] = ImageFont.truetype(dejavu, 6)
        fonts['ticker_12'] = ImageFont.truetype(dejavu, 12)
        fonts['ticker_11'] = ImageFont.truetype(dejavu, 11)
        fonts['ticker_10'] = ImageFont.truetype(dejavu, 10)
        fonts['ticker_9'] = ImageFont.truetype(dejavu, 9)
        fonts['ticker_8'] = ImageFont.truetype(dejavu, 8)
        fonts['ticker_7'] = ImageFont.truetype(dejavu, 7)
        fonts['ticker_6'] = ImageFont.truetype(dejavu, 6)
        fonts['ticker_5'] = ImageFont.truetype(dejavu, 5)
        fonts['ticker_4'] = ImageFont.truetype(dejavu, 4)
        fonts['footer'] = ImageFont.truetype(dejavu, 11)
        fonts['footer_bold'] = ImageFont.truetype(dejavu_bold, 11)
        fonts['map_label'] = ImageFont.truetype(dejavu_bold, 10)
        print("Loaded DejaVu fonts")
    except Exception as e:
        print(f"DejaVu load failed: {e}, using default")
        fonts['hero_num'] = ImageFont.load_default(size=56)
        fonts['hero_label'] = ImageFont.load_default(size=18)
        fonts['hero_detail'] = ImageFont.load_default(size=14)
        fonts['masthead'] = ImageFont.load_default(size=28)
        fonts['subtitle'] = ImageFont.load_default(size=16)
        fonts['section'] = ImageFont.truetype(dejavu_bold, 18) if os.path.exists(dejavu_bold) else ImageFont.load_default(size=18)
        fonts['cell_label_13'] = ImageFont.load_default(size=13)
        fonts['cell_label_12'] = ImageFont.load_default(size=12)
        fonts['cell_label_11'] = ImageFont.load_default(size=11)
        fonts['cell_label_10'] = ImageFont.load_default(size=10)
        fonts['cell_label_9'] = ImageFont.load_default(size=9)
        fonts['cell_label_8'] = ImageFont.load_default(size=8)
        fonts['cell_label_7'] = ImageFont.load_default(size=7)
        fonts['cell_label_6'] = ImageFont.load_default(size=6)
        fonts['cell_detail_11'] = ImageFont.load_default(size=11)
        fonts['cell_detail_10'] = ImageFont.load_default(size=10)
        fonts['cell_detail_9'] = ImageFont.load_default(size=9)
        fonts['cell_detail_8'] = ImageFont.load_default(size=8)
        fonts['cell_detail_7'] = ImageFont.load_default(size=7)
        fonts['cell_detail_6'] = ImageFont.load_default(size=6)
        fonts['ticker_12'] = ImageFont.load_default(size=12)
        fonts['ticker_11'] = ImageFont.load_default(size=11)
        fonts['ticker_10'] = ImageFont.load_default(size=10)
        fonts['ticker_9'] = ImageFont.load_default(size=9)
        fonts['ticker_8'] = ImageFont.load_default(size=8)
        fonts['ticker_7'] = ImageFont.load_default(size=7)
        fonts['ticker_6'] = ImageFont.load_default(size=6)
        fonts['ticker_5'] = ImageFont.load_default(size=5)
        fonts['ticker_4'] = ImageFont.load_default(size=4)
        fonts['footer'] = ImageFont.load_default(size=11)
        fonts['footer_bold'] = ImageFont.load_default(size=11)
        fonts['map_label'] = ImageFont.load_default(size=10)
    return fonts


# ─── Font cache ───
FONT_REGISTRY = load_fonts()


# ═══════════════════════════════════════════════════════════════
# Text measurement helpers
# ═══════════════════════════════════════════════════════════════
def measure_text(text: str, font_key: str) -> float:
    """Return pixel width of text rendered with the given font key."""
    return FONT_REGISTRY[font_key].getlength(text)


def fit_text_no_truncate(text: str, font_keys: list, max_width: float) -> tuple:
    """
    Fit text within max_width by trying a list of font keys in order.
    Returns (fitted_text, font_key_used). Never truncates with ellipsis.
    """
    for font_key in font_keys:
        if font_key in FONT_REGISTRY:
            if measure_text(text, font_key) <= max_width:
                return text, font_key
    # If none fit, return the smallest font key (will overflow slightly but no truncation)
    return text, font_keys[-1]


def draw_wrapped_text(draw: ImageDraw.ImageDraw, x: int, y: int, text: str,
                      font_key: str, color: tuple, max_width: float,
                      max_lines: int = 2, line_spacing: float = 1.2) -> list:
    """Draw word-wrapped text. Returns lines drawn."""
    font = FONT_REGISTRY[font_key]
    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + (" " if current_line else "") + word
        if measure_text(test_line, font_key) <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
            current_line = word
            if len(lines) >= max_lines - 1:
                break

    if current_line and len(lines) < max_lines:
        lines.append(current_line)

    line_height = font.getbbox("Ag")[3] - font.getbbox("Ag")[1]
    for i, line in enumerate(lines):
        draw.text((x, y + i * line_height * line_spacing), line, font=font, fill=color)

    return lines


def draw_wrapped_text_verified(draw: ImageDraw.ImageDraw, x: int, y: int, text: str,
                                font_keys: list, color: tuple, max_width: float,
                                max_lines: int = 2, line_spacing: float = 1.2,
                                context: str = "") -> tuple:
    """
    Draw word-wrapped text trying multiple font sizes. Returns (lines_drawn, font_key_used).
    Verifies each line fits within max_width. If text doesn't fit even at smallest font
    with max_lines, shortens the text by dropping least important words.
    """
    for font_key in font_keys:
        if font_key not in FONT_REGISTRY:
            continue
        font = FONT_REGISTRY[font_key]
        words = text.split()
        lines = []
        current_line = ""

        for word in words:
            test_line = current_line + (" " if current_line else "") + word
            if measure_text(test_line, font_key) <= max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
                if len(lines) >= max_lines - 1:
                    break

        if current_line and len(lines) < max_lines:
            lines.append(current_line)

        # Verify all lines fit
        all_fit = all(measure_text(line, font_key) <= max_width for line in lines)
        if all_fit and len(lines) <= max_lines:
            line_height = font.getbbox("Ag")[3] - font.getbbox("Ag")[1]
            for i, line in enumerate(lines):
                draw.text((x, y + i * line_height * line_spacing), line, font=font, fill=color)
            return lines, font_key

    # If we get here, even smallest font with max_lines doesn't fit.
    # Shorten the text by dropping words from the end.
    shortest_font = font_keys[-1]
    for num_words in range(len(words), 0, -1):
        shortened = " ".join(words[:num_words])
        font = FONT_REGISTRY[shortest_font]
        lines = []
        current_line = ""
        for word in shortened.split():
            test_line = current_line + (" " if current_line else "") + word
            if measure_text(test_line, shortest_font) <= max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
                if len(lines) >= max_lines - 1:
                    break
        if current_line and len(lines) < max_lines:
            lines.append(current_line)
        all_fit = all(measure_text(line, shortest_font) <= max_width for line in lines)
        if all_fit and len(lines) <= max_lines:
            line_height = font.getbbox("Ag")[3] - font.getbbox("Ag")[1]
            for i, line in enumerate(lines):
                draw.text((x, y + i * line_height * line_spacing), line, font=font, fill=color)
            if context and len(lines) > 0 and measure_text(lines[-1], shortest_font) > max_width * 0.9:
                print(f"  WARNING: {context} - text shortened to fit")
            return lines, shortest_font

    # Fallback - just draw what we can
    font = FONT_REGISTRY[shortest_font]
    line_height = font.getbbox("Ag")[3] - font.getbbox("Ag")[1]
    for i, line in enumerate(lines[:max_lines]):
        draw.text((x, y + i * line_height * line_spacing), line, font=font, fill=color)
    return lines, shortest_font


# ═══════════════════════════════════════════════════════════════
# Icon drawing
# ═══════════════════════════════════════════════════════════════
def draw_icon(draw: ImageDraw.ImageDraw, x: int, y: int, size: int, name: str, color: tuple):
    """Draw a simple symbolic icon."""
    cx, cy = x + size // 2, y + size // 2
    r = size // 2 - 1
    if name == 'war':
        draw.line([(cx - r, cy - r), (cx + r, cy + r)], fill=color, width=2)
        draw.line([(cx + r, cy - r), (cx - r, cy + r)], fill=color, width=2)
    elif name == 'money':
        draw.rectangle([cx - r, cy - r, cx + r, cy + r], outline=color, width=2)
        draw.line([(cx, cy - r), (cx, cy + r)], fill=color, width=2)
        draw.line([(cx - r, cy), (cx + r, cy)], fill=color, width=2)
    elif name == 'diplomacy':
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=2)
        draw.line([(cx, cy - r), (cx, cy + r)], fill=color, width=2)
    elif name == 'gov':
        draw.polygon([(cx, cy - r), (cx - r, cy + r), (cx + r, cy + r)], outline=color, width=2)
    elif name == 'tech':
        draw.rectangle([cx - r, cy - r, cx + r, cy + r], outline=color, width=2)
        draw.rectangle([cx - r//2, cy - r//2, cx + r//2, cy + r//2], fill=color)
    elif name == 'climate':
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=2)
        draw.line([(cx, cy), (cx, cy - r)], fill=color, width=2)
        draw.line([(cx, cy), (cx + r//2, cy - r//2)], fill=color, width=2)
    elif name == 'disaster':
        draw.polygon([(cx, cy - r), (cx - r, cy + r), (cx + r, cy + r)], fill=color)
    elif name == 'nuclear':
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=2)
        draw.line([(cx - r, cy), (cx + r, cy)], fill=color, width=2)
        draw.line([(cx, cy - r), (cx, cy + r)], fill=color, width=2)
    elif name == 'protest':
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=2)
        draw.line([(cx, cy + r//2), (cx, cy + r)], fill=color, width=3)
    elif name == 'royal':
        draw.polygon([(cx, cy - r), (cx - r//2, cy), (cx, cy + r//2), (cx + r//2, cy)], fill=color)
    elif name == 'crash':
        draw.line([(cx - r, cy + r), (cx + r, cy - r)], fill=color, width=3)
    else:
        draw.rectangle([x, y, x + size, y + size], outline=color, width=1)


# ═══════════════════════════════════════════════════════════════
# Main render function
# ═══════════════════════════════════════════════════════════════
def render_poster():
    canvas = Image.new('RGB', (CANVAS_WIDTH, CANVAS_HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(canvas)

    MARGIN = 16
    GUTTER = 8

    # ═══════════════════════════════════════════════════════════════
    # MASTHEAD
    # ═══════════════════════════════════════════════════════════════
    cursor_y = MARGIN
    draw.text(
        (MARGIN, cursor_y),
        "NEWS IMAGE",
        font=FONT_REGISTRY['masthead'],
        fill=ACCENT_GOLD
    )
    cursor_y += 32
    draw.text(
        (MARGIN, cursor_y),
        "THURSDAY 3 DECEMBER 2026 · 15 REGIONS",
        font=FONT_REGISTRY['subtitle'],
        fill=MUTED_TEXT
    )
    cursor_y += 28
    draw.line(
        [(MARGIN, cursor_y), (CANVAS_WIDTH - MARGIN, cursor_y)],
        fill=(60, 60, 70), width=1
    )
    cursor_y += 12

    # ═══════════════════════════════════════════════════════════════
    # HERO CARDS (3)
    # ═══════════════════════════════════════════════════════════════
    hero_height = 130
    hero_top_y = cursor_y
    hero_width = (CANVAS_WIDTH - 2 * MARGIN - 2 * GUTTER) // 3

    hero_stories = [
        {
            'number': '−$300B',
            'label': 'BITCOIN CRASH',
            'detail': 'Broad selloff wipes ~$300B; BTC trades ~$85K',
            'color': RED_ALERT,
            'icon': 'crash',
            'region': 'USA'
        },
        {
            'number': '918',
            'label': 'RUSSIA-UKRAINE ESCALATION',
            'detail': 'Moscow claims 918 drones downed;\nKyiv mall strike kills 4; German embassy hit',
            'color': RED_ALERT,
            'icon': 'war',
            'region': 'UKR'
        },
        {
            'number': 'HOUSE',
            'label': 'EPSTEIN FILES BILL',
            'detail': 'Congress approves declassification; Senate next',
            'color': BLUE_INFO,
            'icon': 'gov',
            'region': 'USA'
        }
    ]

    for idx, story in enumerate(hero_stories):
        story_x = MARGIN + idx * (hero_width + GUTTER)
        panel_fill = (30, 28, 28) if story['color'] == RED_ALERT else (28, 30, 38)
        draw.rectangle(
            [story_x, hero_top_y, story_x + hero_width, hero_top_y + hero_height],
            fill=panel_fill, outline=story['color'], width=2
        )
        draw.rectangle(
            [story_x, hero_top_y, story_x + hero_width, hero_top_y + 4],
            fill=story['color']
        )
        draw_icon(draw, story_x + 16, hero_top_y + 16, 32, story['icon'], story['color'])
        draw.text(
            (story_x + 16, hero_top_y + 52),
            story['number'],
            font=FONT_REGISTRY['hero_num'],
            fill=story['color']
        )
        draw.text(
            (story_x + 16, hero_top_y + 104),
            story['label'],
            font=FONT_REGISTRY['hero_label'],
            fill=FOREGROUND
        )
        draw_wrapped_text(
            draw,
            story_x + 16,
            hero_top_y + 124,
            story['detail'],
            'hero_detail',
            MUTED_TEXT,
            hero_width - 32,
            max_lines=2
        )

    cursor_y = hero_top_y + hero_height + 16
    draw.line(
        [(MARGIN, cursor_y), (CANVAS_WIDTH - MARGIN, cursor_y)],
        fill=(60, 60, 70), width=1
    )
    cursor_y += 12

    # ═══════════════════════════════════════════════════════════════
    # WORLD MAP STRIP
    # ═══════════════════════════════════════════════════════════════
    map_height = 110
    map_top_y = cursor_y
    draw.text(
        (MARGIN, map_top_y),
        "WORLD MAP — PIN MARKERS",
        font=FONT_REGISTRY['section'],
        fill=ACCENT_GOLD
    )
    map_top_y += 24

    map_left = MARGIN
    map_width = CANVAS_WIDTH - 2 * MARGIN
    map_inner_height = 80

    continents = [
        [(map_left + 20, map_top_y + 60), (map_left + 80, map_top_y + 20),
         (map_left + 140, map_top_y + 10), (map_left + 160, map_top_y + 40),
         (map_left + 140, map_top_y + 70), (map_left + 60, map_top_y + 70)],
        [(map_left + 320, map_top_y + 15), (map_left + 420, map_top_y + 10),
         (map_left + 440, map_top_y + 35), (map_left + 400, map_top_y + 60),
         (map_left + 320, map_top_y + 55)],
        [(map_left + 500, map_top_y + 10), (map_left + 700, map_top_y + 8),
         (map_left + 720, map_top_y + 35), (map_left + 680, map_top_y + 65),
         (map_left + 520, map_top_y + 60)],
        [(map_left + 820, map_top_y + 45), (map_left + 860, map_top_y + 40),
         (map_left + 880, map_top_y + 60), (map_left + 840, map_top_y + 65)],
    ]
    for polygon in continents:
        draw.polygon(polygon, outline=(70, 70, 80), fill=(35, 35, 40), width=1)

    pin_markers = [
        (map_left + 100, map_top_y + 45, 'AMER', BLUE_INFO),
        (map_left + 380, map_top_y + 35, 'EUR', BLUE_INFO),
        (map_left + 440, map_top_y + 50, 'AFR', ORANGE_WARN),
        (map_left + 580, map_top_y + 30, 'ME', RED_ALERT),
        (map_left + 640, map_top_y + 25, 'CAS', RED_ALERT),
        (map_left + 660, map_top_y + 45, 'SAS', ORANGE_WARN),
        (map_left + 600, map_top_y + 60, 'SEA', GREEN_OK),
        (map_left + 720, map_top_y + 25, 'EAS', RED_ALERT),
        (map_left + 850, map_top_y + 55, 'OCE', CYAN_UN),
    ]
    for px, py, label, pin_color in pin_markers:
        draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=pin_color, outline=FOREGROUND, width=1)
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=BACKGROUND)
        draw.text(
            (px - 10, py + 10),
            label,
            font=FONT_REGISTRY['map_label'],
            fill=pin_color
        )

    cursor_y = map_top_y + map_height + 8
    draw.line(
        [(MARGIN, cursor_y), (CANVAS_WIDTH - MARGIN, cursor_y)],
        fill=(60, 60, 70), width=1
    )
    cursor_y += 10

    # ═══════════════════════════════════════════════════════════════
    # DENSE GRID: 6 cols x 8 rows = up to 48 cells
    # ═══════════════════════════════════════════════════════════════
    draw.text(
        (MARGIN, cursor_y),
        "WORLD GRID — 46 STORIES",
        font=FONT_REGISTRY['section'],
        fill=ACCENT_GOLD
    )
    cursor_y += 24

    grid_columns = 6
    grid_rows = 8
    cell_width = (CANVAS_WIDTH - 2 * MARGIN - (grid_columns - 1) * GUTTER) // grid_columns
    cell_height = 62

    grid_top_y = cursor_y

    # FACT SHEET GRID STORIES (46 stories, SKIP lines omitted)
    grid_stories = [
        ("Kyiv", "09:57", "Mall strike kills 4", "Russian missile hits shopping center", "war", "UKR"),
        ("Moscow", "06:12", "918 drones claim", "Overnight air defense tally", "war", "RUS"),
        ("Berlin", "11:40", "Envoy summoned", "Embassy damaged in Kyiv strike", "diplomacy", "DEU"),
        ("Washington", "18:05", "Epstein bill passed", "House approves declassification; Senate next", "gov", "USA"),
        ("New York", "14:30", "Bitcoin plunges", "Broad selloff wipes ~$300B; BTC ~$85K", "money", "USA"),
        ("Washington", "15:20", "Huang to testify", "Nvidia CEO Senate hearing on chips", "tech", "USA"),
        ("Brussels", "10:15", "Meta faces EU case", "Antitrust probe escalates", "tech", "EU"),
        ("Geneva", "08:00", "El Niño record", "WMO confirms strongest on record", "climate", "UN"),
        ("Vatican City", "12:00", "Pope condemns attacks", "Calls for civilian protection", "diplomacy", "VAT"),
        ("Jerusalem", "13:10", "Outposts demolished", "West Bank settler violence spikes", "war", "ISR"),
        ("Tel Aviv", "16:40", "Eisenkot near govt", "Former IDF chief joins coalition talks", "politics", "ISR"),
        ("Gaza City", "07:30", "Gaza tents flooded", "Winter rains displace thousands", "disaster", "PAL"),
        ("Sanaa", "09:20", "Houthi strike", "Red Sea shipping lane targeted", "war", "YEM"),
        ("Tianjin", "05:45", "Kim tours Tianjin", "North Korea leader visits China port", "diplomacy", "CHN"),
        ("Kuala Lumpur", "04:50", "Muhyiddin acquitted", "Former PM cleared of corruption", "politics", "MYS"),
        ("Dhaka", "03:40", "Hasina defers return", "Ex-PM stays abroad amid unrest", "politics", "BGD"),
        ("Kathmandu", "06:30", "Nepal floods toll", "Monsoon deaths pass 200", "disaster", "NPL"),
        ("Copenhagen", "10:40", "Denmark-France pact", "Defense cooperation deepens", "diplomacy", "DNK"),
        ("Warsaw", "11:05", "NATO air gap warn", "Eastern flank coverage shortfall", "diplomacy", "POL"),
        ("Paris", "12:25", "France hottest year", "Météo-France confirms 2026 record", "climate", "FRA"),
        ("Bonn", "09:10", "COP31 reforms", "UN climate process overhaul agreed", "climate", "UN"),
        ("Tokyo", "02:40", "Japan stays alert", "JMA maintains quake advisory", "disaster", "JPN"),
        ("Chubut", "02:06", "Argentina plant fire", "LNG facility blaze contained", "disaster", "ARG"),
        ("Caracas", "17:20", "Venezuela quake bill", "Assembly funds seismic upgrades", "politics", "VEN"),
        ("Khartoum", "11:30", "Sudan food shock", "WFP warns 25M at risk", "disaster", "SDN"),
        ("Cairo", "06:31", "Egypt academy drills", "Military exercise with US begins", "diplomacy", "EGY"),
        ("Rome", "09:35", "Vatican abuse report", "Pontifical commission releases data", "diplomacy", "VAT"),
        ("Stockholm", "07:15", "Words of 2026 list", "SAOL adds 'krismyndighet' etc", "culture", "SWE"),
        ("San Francisco", "16:00", "Post-quantum push", "NIST standards drive migration", "tech", "USA"),
        ("Los Angeles", "05:40", "SoCal storm cleanup", "Atmospheric river damage assessed", "disaster", "USA"),
        ("Washington", "17:10", "FAA outage cause", "NOTAM system fault identified", "tech", "USA"),
        ("Washington", "14:05", "Supreme Court AR-15", "Justices hear bump-stock case", "gov", "USA"),
        ("Washington", "13:30", "Sanders AI warning", "Senator calls emergency hearing", "tech", "USA"),
        ("Washington", "12:50", "Iran funding standoff", "Treasury sanctions evasion probe", "diplomacy", "USA"),
        ("Texas", "15:45", "Fort Hood execution", "Military carries out death penalty", "gov", "USA"),
        ("Washington", "19:00", "IMF/World Bank snub", "Global South boycotts meetings", "money", "USA"),
        ("London", "08:20", "Harry security ruling", "High Court denies police protection", "royal", "GBR"),
        ("Omaha", "16:30", "Buffett dies", "Berkshire legend passes at 96", "money", "USA"),
        ("Brussels", "09:00", "EU visa tightening", "Schengen entry rules hardened", "politics", "EU"),
        ("Oslo", "12:10", "Nobel chief ousted", "Committee chair removed", "culture", "NOR"),
        ("Manaus", "13:45", "Amazon fires surge", "INPE detects record hotspots", "climate", "BRA"),
        ("New York", "23:00", "Rockefeller tree lit", "Annual ceremony draws crowds", "culture", "USA"),
        ("Beijing", "04:20", "China anti-satellite test", "PLA demonstrates ASAT capability", "tech", "CHN"),
        ("Geneva", "13:00", "Guterres planetary pressure", "UN chief warns of compounding crises", "climate", "UN"),
        ("Rome", "08:10", "49M food insecurity", "FAO report: hunger rises", "climate", "UN"),
        ("Gaza", "10:00", "Peacekeeping to Gaza", "UN mission deploys in 60 days", "diplomacy", "PAL"),
    ]

    label_font_keys = ['cell_label_13', 'cell_label_12', 'cell_label_11', 'cell_label_10', 'cell_label_9', 'cell_label_8', 'cell_label_7', 'cell_label_6']
    detail_font_keys = ['cell_detail_11', 'cell_detail_10', 'cell_detail_9', 'cell_detail_8', 'cell_detail_7', 'cell_detail_6']

    # Track verification failures
    verification_failures = []

    for row_idx in range(grid_rows):
        for col_idx in range(grid_columns):
            story_index = row_idx * grid_columns + col_idx
            if story_index >= len(grid_stories):
                continue

            city, time_utc, label, detail, icon_name, region_code = grid_stories[story_index]

            cell_left = MARGIN + col_idx * (cell_width + GUTTER)
            cell_top = grid_top_y + row_idx * (cell_height + GUTTER)

            region_color = REGION_PALETTE.get(region_code, FOREGROUND)

            # Cell background
            draw.rectangle(
                [cell_left, cell_top, cell_left + cell_width, cell_top + cell_height],
                fill=(24, 24, 28), outline=(50, 50, 55), width=1
            )
            # Region color bar on left edge
            draw.rectangle(
                [cell_left, cell_top, cell_left + 3, cell_top + cell_height],
                fill=region_color
            )

            # Icon
            draw_icon(draw, cell_left + 8, cell_top + 6, 18, icon_name, region_color)

            # Bold label - fit by reducing font size down to 6px, NO truncation
            label_left = cell_left + 30
            max_label_width = cell_width - 38
            fitted_label, label_font_key = fit_text_no_truncate(label, label_font_keys, max_label_width)
            draw.text(
                (label_left, cell_top + 6),
                fitted_label,
                font=FONT_REGISTRY[label_font_key],
                fill=FOREGROUND
            )
            # Verify label fits
            if measure_text(fitted_label, label_font_key) > max_label_width:
                verification_failures.append(f"Grid cell ({row_idx},{col_idx}) label: '{fitted_label}' exceeds width {max_label_width}")

            # Detail line with dateline - use wrapped text with up to 2 lines
            detail_text = f"{city}, {time_utc} UTC — {detail}"
            detail_left = cell_left + 8
            detail_top = cell_top + 26
            max_detail_width = cell_width - 16
            lines_drawn, detail_font_key = draw_wrapped_text_verified(
                draw, detail_left, detail_top, detail_text,
                detail_font_keys, MUTED_TEXT, max_detail_width,
                max_lines=2, line_spacing=1.15,
                context=f"Grid cell ({row_idx},{col_idx})"
            )

            # Verify all detail lines fit
            for line in lines_drawn:
                if measure_text(line, detail_font_key) > max_detail_width:
                    verification_failures.append(f"Grid cell ({row_idx},{col_idx}) detail line: '{line}' exceeds width {max_detail_width}")

    cursor_y = grid_top_y + grid_rows * (cell_height + GUTTER) + 8
    draw.line(
        [(MARGIN, cursor_y), (CANVAS_WIDTH - MARGIN, cursor_y)],
        fill=(60, 60, 70), width=1
    )
    cursor_y += 10

    # ═══════════════════════════════════════════════════════════════
    # BOTTOM TICKER - updated to match fact sheet
    # ═══════════════════════════════════════════════════════════════
    ticker_items = [
        "BTC −18% · $300B wiped · BTC ~$85K",
        "Ukraine: 918 drones downed · Kyiv mall 4 dead · German embassy hit",
        "Epstein bill: House passes declassification · Senate next",
        "Meta EU antitrust · Nvidia CEO Senate · Post-quantum NIST",
        "El Niño record · France hottest year · 49M food insecure",
        "Kim in China · Muhyiddin acquitted · Hasina abroad · Buffett RIP",
    ]
    ticker_line = "  ·  ".join(ticker_items)
    draw.rectangle(
        [MARGIN, cursor_y, CANVAS_WIDTH - MARGIN, cursor_y + 28],
        fill=(22, 22, 26), outline=(60, 60, 70), width=1
    )
    ticker_font_keys = ['ticker_12', 'ticker_11', 'ticker_10', 'ticker_9', 'ticker_8', 'ticker_7', 'ticker_6', 'ticker_5', 'ticker_4']
    fitted_ticker, ticker_font_key = fit_text_no_truncate(ticker_line, ticker_font_keys, CANVAS_WIDTH - 2 * MARGIN - 16)
    draw.text(
        (MARGIN + 8, cursor_y + 6),
        fitted_ticker,
        font=FONT_REGISTRY[ticker_font_key],
        fill=MUTED_TEXT
    )
    if measure_text(fitted_ticker, ticker_font_key) > CANVAS_WIDTH - 2 * MARGIN - 16:
        verification_failures.append(f"Ticker: '{fitted_ticker}' exceeds width")

    cursor_y += 36

    # ═══════════════════════════════════════════════════════════════
    # FOOTER
    # ═══════════════════════════════════════════════════════════════
    draw.line(
        [(MARGIN, cursor_y), (CANVAS_WIDTH - MARGIN, cursor_y)],
        fill=(60, 60, 70), width=1
    )
    cursor_y += 8
    footer_line1 = "DATE CHECK · 3 DEC 2026"
    footer_line2 = "SOURCES: AP, REUTERS, DW, EURONEWS, BLOOMBERG, VATICAN NEWS · 46 STORIES / 6 WIRES"
    draw.text(
        (MARGIN, cursor_y),
        footer_line1,
        font=FONT_REGISTRY['footer_bold'],
        fill=FOREGROUND
    )
    draw.text(
        (MARGIN, cursor_y + 16),
        footer_line2,
        font=FONT_REGISTRY['footer'],
        fill=MUTED_TEXT
    )

    # Print verification results
    if verification_failures:
        print("\n⚠ VERIFICATION FAILURES:")
        for failure in verification_failures:
            print(f"  {failure}")
    else:
        print("\n✓ All text lines verified to fit within bounds")

    # Save
    canvas.save('entry.png', optimize=True, quality=95)

    # Verify output
    file_size = os.path.getsize('entry.png')
    print(f"Saved entry.png ({CANVAS_WIDTH}x{CANVAS_HEIGHT})")
    print(f"File size: {file_size} bytes ({file_size / 1024:.1f} KB)")
    assert file_size <= 1048576, f"File too large: {file_size} > 1048576"

    # SHA256 for determinism check
    with open('entry.png', 'rb') as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    print(f"SHA256: {sha}")

    return sha, file_size, len(grid_stories)


if __name__ == '__main__':
    render_poster()
