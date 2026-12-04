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
        fonts['hero_label_17'] = ImageFont.truetype(dejavu_bold, 17)
        fonts['hero_label_16'] = ImageFont.truetype(dejavu_bold, 16)
        fonts['hero_label_15'] = ImageFont.truetype(dejavu_bold, 15)
        fonts['hero_label_14'] = ImageFont.truetype(dejavu_bold, 14)
        fonts['hero_label_13'] = ImageFont.truetype(dejavu_bold, 13)
        fonts['hero_label_12'] = ImageFont.truetype(dejavu_bold, 12)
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
        for sz in range(12, 18):
            fonts[f'hero_label_{sz}'] = ImageFont.load_default(size=sz)
        fonts['hero_detail'] = ImageFont.load_default(size=14)
        fonts['masthead'] = ImageFont.load_default(size=28)
        fonts['subtitle'] = ImageFont.load_default(size=16)
        fonts['section'] = ImageFont.load_default(size=18)
        for sz in range(6, 14):
            fonts[f'cell_label_{sz}'] = ImageFont.load_default(size=sz)
            fonts[f'cell_detail_{sz}'] = ImageFont.load_default(size=sz)
        for sz in range(4, 13):
            fonts[f'ticker_{sz}'] = ImageFont.load_default(size=sz)
        fonts['footer'] = ImageFont.load_default(size=11)
        fonts['footer_bold'] = ImageFont.load_default(size=11)
        fonts['map_label'] = ImageFont.load_default(size=10)
    return fonts


FONT_REGISTRY = load_fonts()


def measure_text(text: str, font_key: str) -> int:
    font = FONT_REGISTRY[font_key]
    bbox = font.getbbox(text)
    return bbox[2] - bbox[0]


def fit_text_no_truncate(text: str, font_keys: list, max_width: int):
    """Fit text by reducing font size, never truncating."""
    for font_key in font_keys:
        if measure_text(text, font_key) <= max_width:
            return text, font_key
    # If even smallest font doesn't fit, return with smallest font
    return text, font_keys[-1]


def draw_wrapped_text_verified(draw, x, y, text, font_keys, color, max_width, max_lines=2, line_spacing=1.15, context=None):
    """Draw wrapped text, verifying all lines fit. Returns (lines_drawn, font_key_used)."""
    words = text.split()
    
    for font_key in font_keys:
        font = FONT_REGISTRY[font_key]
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
            'detail': 'Moscow claims 918 drones downed; Kyiv mall strike kills 4.',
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

    hero_label_font_keys = ['hero_label', 'hero_label_17', 'hero_label_16', 'hero_label_15', 'hero_label_14', 'hero_label_13', 'hero_label_12']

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
        # Hero label - fit by reducing font size
        max_label_width = hero_width - 32
        fitted_label, label_font_key = fit_text_no_truncate(story['label'], hero_label_font_keys, max_label_width)
        draw.text(
            (story_x + 16, hero_top_y + 104),
            fitted_label,
            font=FONT_REGISTRY[label_font_key],
            fill=FOREGROUND
        )
        # Hero detail with verified wrapping
        draw_wrapped_text_verified(
            draw,
            story_x + 16,
            hero_top_y + 124,
            story['detail'],
            ['hero_detail'],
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

    # FACT SHEET GRID STORIES (46 stories)
    # Format: (city, time_utc, label, short_detail, icon_name, region_code)
    # short_detail: 2-4 word meaningful detail line (replaces the old long detail)
    grid_stories = [
        ("Kyiv", "09:57", "Mall strike kills 4", "strike hits mall", "war", "UKR"),
        ("Moscow", "06:12", "918 drones claim", "overnight drone barrage", "war", "RUS"),
        ("Berlin", "11:40", "Envoy summoned", "Berlin protests strike", "diplomacy", "DEU"),
        ("Washington", "18:05", "Epstein bill passed", "House approves release", "gov", "USA"),
        ("New York", "14:30", "Bitcoin plunges", "broad crypto selloff", "money", "USA"),
        ("Washington", "15:20", "Huang to testify", "Senate AI hearing", "tech", "USA"),
        ("Brussels", "10:15", "Meta faces EU case", "scammer probe", "tech", "EU"),
        ("Geneva", "08:00", "El Niño record", "49M food risk", "climate", "UN"),
        ("Vatican City", "12:00", "Pope condemns attacks", "West Bank sites", "diplomacy", "VAT"),
        ("Jerusalem", "13:10", "Outposts demolished", "settler outposts razed", "war", "ISR"),
        ("Tel Aviv", "16:40", "Eisenkot near govt", "coalition talks", "gov", "ISR"),
        ("Gaza City", "07:30", "Gaza tents flooded", "winter rains hit", "disaster", "PAL"),
        ("Damascus", "05:20", "Houthi strike", "Syrian officers killed", "war", "SYR"),
        ("Beijing", "04:20", "Kim tours Tianjin", "day 3 China visit", "diplomacy", "CHN"),
        ("Kuala Lumpur", "03:45", "Muhyiddin acquitted", "sedition charge dropped", "gov", "MYS"),
        ("Dhaka", "03:40", "Hasina defers return", "sabotage fears cited", "gov", "BGD"),
        ("Kathmandu", "02:15", "Nepal floods toll", "missing declared dead", "disaster", "NPL"),
        ("Copenhagen", "09:50", "Denmark-France pact", "nuclear deterrence plan", "diplomacy", "DNK"),
        ("Warsaw", "11:05", "NATO air gap warn", "air defence shortfall", "war", "POL"),
        ("Paris", "12:25", "France hottest year", "2026 record heat", "climate", "FRA"),
        ("Bonn", "09:10", "COP31 reforms", "talks collapsed", "climate", "DEU"),
        ("Tokyo", "02:40", "Japan stays alert", "air patrol tensions", "war", "JPN"),
        ("Buenos Aires", "17:20", "Argentina plant fire", "workers safe", "disaster", "ARG"),
        ("Caracas", "17:20", "Venezuela quake bill", "$21.95B recovery", "politics", "VEN"),
        ("Khartoum", "11:30", "Sudan food shock", "staples unaffordable", "disaster", "SDN"),
        ("Cairo", "06:31", "Egypt academy drills", "civilian reach", "diplomacy", "EGY"),
        ("Rome", "09:35", "Vatican abuse report", "orders faulted", "diplomacy", "VAT"),
        ("Stockholm", "07:15", "Words of 2026 list", "El-Sayed, Hormuz", "culture", "SWE"),
        ("San Francisco", "16:00", "Post-quantum push", "encryption upgrade", "tech", "USA"),
        ("Los Angeles", "05:40", "SoCal storm cleanup", "storm aftermath", "disaster", "USA"),
        ("Washington", "17:10", "FAA outage cause", "contractor blamed", "tech", "USA"),
        ("Washington", "14:05", "Supreme Court AR-15", "ban case heard", "gov", "USA"),
        ("Washington", "13:30", "Sanders AI warning", "AI emergency", "tech", "USA"),
        ("Washington", "12:50", "Iran funding standoff", "war funding fight", "diplomacy", "USA"),
        ("Texas", "15:45", "Fort Hood execution", "firing squad set", "gov", "USA"),
        ("Washington", "19:00", "IMF/World Bank snub", "G20 guest list", "money", "USA"),
        ("London", "08:20", "Harry security ruling", "no UK protection", "royal", "GBR"),
        ("Omaha", "16:30", "Buffett dies", "legacy assessed", "money", "USA"),
        ("Brussels", "09:00", "EU visa tightening", "Russian curbs", "politics", "EU"),
        ("Oslo", "12:10", "Nobel chief ousted", "committee shakeup", "culture", "NOR"),
        ("Manaus", "13:45", "Amazon fires surge", "El Niño toll", "climate", "BRA"),
        ("New York", "23:00", "Rockefeller tree lit", "holiday season", "culture", "USA"),
        ("Beijing", "04:20", "China anti-satellite test", "Pentagon confirms", "tech", "CHN"),
        ("Geneva", "13:00", "Guterres planetary pressure", "UN chief warns", "climate", "UN"),
        ("Rome", "08:10", "49M food insecurity", "WMO appeal", "climate", "UN"),
        ("Gaza", "10:00", "Peacekeeping to Gaza", "within 60 days", "diplomacy", "PAL"),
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

            city, time_utc, label, short_detail, icon_name, region_code = grid_stories[story_index]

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

            # Dateline line: CITY, HH:MM UTC alone
            dateline = f"{city}, {time_utc} UTC"
            detail_left = cell_left + 8
            detail_top = cell_top + 26
            max_detail_width = cell_width - 16
            
            # Draw dateline on first detail line
            dateline_lines, dateline_font_key = draw_wrapped_text_verified(
                draw, detail_left, detail_top, dateline,
                detail_font_keys, MUTED_TEXT, max_detail_width,
                max_lines=1, line_spacing=1.15,
                context=f"Grid cell ({row_idx},{col_idx}) dateline"
            )
            
            # Verify dateline fits
            for line in dateline_lines:
                if measure_text(line, dateline_font_key) > max_detail_width:
                    verification_failures.append(f"Grid cell ({row_idx},{col_idx}) dateline: '{line}' exceeds width {max_detail_width}")

            # Short detail line: 2-4 word meaningful detail
            detail_top2 = cell_top + 42  # Second line below dateline
            detail_lines, detail_font_key = draw_wrapped_text_verified(
                draw, detail_left, detail_top2, short_detail,
                detail_font_keys, FOREGROUND, max_detail_width,
                max_lines=1, line_spacing=1.15,
                context=f"Grid cell ({row_idx},{col_idx}) detail"
            )
            
            # Verify detail fits
            for line in detail_lines:
                if measure_text(line, detail_font_key) > max_detail_width:
                    verification_failures.append(f"Grid cell ({row_idx},{col_idx}) detail: '{line}' exceeds width {max_detail_width}")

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
    # ══════════════════════════════════════════════════════════════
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

    # ═══════════════════════════════════════════════════════════════
    # PROGRAMMATIC ASSERTION: No drawn text line exceeds its max width
    # ═══════════════════════════════════════════════════════════════
    overflow_report = []
    
    # Check masthead
    if measure_text("NEWS IMAGE", 'masthead') > CANVAS_WIDTH - 2 * MARGIN:
        overflow_report.append(f"Masthead exceeds canvas width")
    if measure_text("THURSDAY 3 DECEMBER 2026 · 15 REGIONS", 'subtitle') > CANVAS_WIDTH - 2 * MARGIN:
        overflow_report.append(f"Subtitle exceeds canvas width")
    
    # Check hero cards (using same fit logic as rendering)
    for idx, story in enumerate(hero_stories):
        story_x = MARGIN + idx * (hero_width + GUTTER)
        max_w = hero_width - 32
        
        # Number
        if measure_text(story['number'], 'hero_num') > max_w:
            overflow_report.append(f"Hero {idx} number exceeds width")
        
        # Label (with font reduction)
        fitted_label, lfk = fit_text_no_truncate(story['label'], hero_label_font_keys, max_w)
        if measure_text(fitted_label, lfk) > max_w:
            overflow_report.append(f"Hero {idx} label exceeds width")
        
        # Hero detail lines (wrapped, using same logic as rendering)
        detail_font = FONT_REGISTRY['hero_detail']
        detail_words = story['detail'].replace('\n', ' \n ').split()
        lines = []
        current = ""
        for w in detail_words:
            if w == '\n':
                if current:
                    lines.append(current)
                    current = ""
                continue
            test = current + (" " if current else "") + w
            if measure_text(test, 'hero_detail') <= max_w:
                current = test
            else:
                if current:
                    lines.append(current)
                current = w
        if current:
            lines.append(current)
        for line in lines:
            if measure_text(line, 'hero_detail') > max_w:
                overflow_report.append(f"Hero {idx} detail line '{line}' exceeds width")
    
    # Check world map labels - use fit_text_no_truncate to verify
    for _, _, label, _ in pin_markers:
        fitted, fk = fit_text_no_truncate(label, ['map_label'], 60)  # generous width
        if measure_text(fitted, fk) > 60:
            overflow_report.append(f"Map label '{label}' may exceed")
    
    # Check grid cells (already verified during render, but double-check)
    for row_idx in range(grid_rows):
        for col_idx in range(grid_columns):
            story_index = row_idx * grid_columns + col_idx
            if story_index >= len(grid_stories):
                continue
            city, time_utc, label, short_detail, _, _ = grid_stories[story_index]
            cell_left = MARGIN + col_idx * (cell_width + GUTTER)
            max_label_w = cell_width - 38
            max_detail_w = cell_width - 16
            
            # Label
            fitted_label, lfk = fit_text_no_truncate(label, label_font_keys, max_label_w)
            if measure_text(fitted_label, lfk) > max_label_w:
                overflow_report.append(f"Grid ({row_idx},{col_idx}) label overflow")
            
            # Dateline
            dateline = f"{city}, {time_utc} UTC"
            fitted_dt, dfk = fit_text_no_truncate(dateline, detail_font_keys, max_detail_w)
            if measure_text(fitted_dt, dfk) > max_detail_w:
                overflow_report.append(f"Grid ({row_idx},{col_idx}) dateline overflow")
            
            # Short detail
            fitted_sd, sfk = fit_text_no_truncate(short_detail, detail_font_keys, max_detail_w)
            if measure_text(fitted_sd, sfk) > max_detail_w:
                overflow_report.append(f"Grid ({row_idx},{col_idx}) short detail overflow")
    
    # Check ticker
    if measure_text(fitted_ticker, ticker_font_key) > CANVAS_WIDTH - 2 * MARGIN - 16:
        overflow_report.append(f"Ticker overflow")
    
    # Check footer
    if measure_text(footer_line1, 'footer_bold') > CANVAS_WIDTH - 2 * MARGIN:
        overflow_report.append(f"Footer line 1 overflow")
    if measure_text(footer_line2, 'footer') > CANVAS_WIDTH - 2 * MARGIN:
        overflow_report.append(f"Footer line 2 overflow")
    
    # Print overflow report
    if overflow_report:
        print("\n⚠ OVERFLOW REPORT (non-empty = FAIL):")
        for item in overflow_report:
            print(f"  {item}")
        # This assertion will fail if there are any overflows
        assert False, f"Text overflow detected: {len(overflow_report)} violations"
    else:
        print("\n✓ OVERFLOW REPORT: empty (all text fits within bounds)")

    # Print verification results from render-time checks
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
