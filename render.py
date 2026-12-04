#!/usr/bin/env python3
"""
News Image Renderer for THURSDAY 3 DECEMBER 2026
Generates a 1024x1024 dense news poster with 48+ stories.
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
        fonts['cell_label'] = ImageFont.truetype(dejavu_bold, 13)
        fonts['cell_detail'] = ImageFont.truetype(dejavu, 11)
        fonts['cell_detail_small'] = ImageFont.truetype(dejavu, 10)
        fonts['ticker'] = ImageFont.truetype(dejavu, 12)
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
        fonts['cell_label'] = ImageFont.load_default(size=13)
        fonts['cell_detail'] = ImageFont.load_default(size=11)
        fonts['cell_detail_small'] = ImageFont.load_default(size=10)
        fonts['ticker'] = ImageFont.load_default(size=12)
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


def truncate_to_fit(text: str, font_key: str, max_width: float) -> str:
    """Truncate text with ellipsis so it fits within max_width."""
    if measure_text(text, font_key) <= max_width:
        return text
    while measure_text(text + "…", font_key) > max_width and len(text) > 3:
        text = text[:-1]
    return text + "…"


def draw_wrapped_text(draw: ImageDraw.ImageDraw, x: int, y: int, text: str,
                      font_key: str, color: tuple, max_width: float,
                      max_lines: int = 2, line_spacing: float = 1.2) -> list:
    """Draw word-wrapped text, truncating if necessary. Returns lines drawn."""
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
            if len(lines) >= max_lines:
                break

    if current_line and len(lines) < max_lines:
        lines.append(current_line)

    # Truncate any line that still overflows
    for idx, line in enumerate(lines):
        while measure_text(line + "…", font_key) > max_width and len(line) > 3:
            line = line[:-1]
        lines[idx] = line if measure_text(line, font_key) <= max_width else line[:-1] + "…"

    y_pos = y
    for line in lines:
        draw.text((x, y_pos), line, font=font, fill=color)
        y_pos += int(font.size * line_spacing)
    return lines


# ─── Icon drawing ───
def draw_icon(draw, x, y, size, icon_type, color=FOREGROUND):
    """Draw simple geometric icons."""
    half = size // 2
    cx, cy = x + half, y + half
    r = half - 1
    if icon_type == 'crash':  # down triangle
        draw.polygon([(cx, cy+r), (cx-r, cy-r), (cx+r, cy-r)], fill=color)
    elif icon_type == 'war':  # explosion-ish
        draw.polygon([(cx, cy-r), (cx+r//2, cy), (cx, cy+r), (cx-r//2, cy)], fill=color)
    elif icon_type == 'gov':  # building
        draw.rectangle([cx-r, cy-r//2, cx+r, cy+r], outline=color, width=1)
        draw.rectangle([cx-r//2, cy-r, cx+r//2, cy-r//2], fill=color)
    elif icon_type == 'money':  # dollar
        draw.text((cx - 3, cy - 6), "$", font=FONT_REGISTRY['cell_detail'], fill=color)
    elif icon_type == 'tech':  # chip
        draw.rectangle([cx-r, cy-r, cx+r, cy+r], outline=color, width=1)
        draw.line([cx-r, cy, cx+r, cy], fill=color)
        draw.line([cx, cy-r, cx, cy+r], fill=color)
    elif icon_type == 'climate':  # thermometer
        draw.rectangle([cx-2, cy-r, cx+2, cy+r], fill=color)
        draw.ellipse([cx-4, cy+r-4, cx+4, cy+r+4], fill=color)
    elif icon_type == 'health':  # cross
        draw.rectangle([cx-r//2, cy-r, cx+r//2, cy+r], fill=color)
        draw.rectangle([cx-r, cy-r//2, cx+r, cy+r//2], fill=color)
    elif icon_type == 'disaster':  # wave
        draw.arc([cx-r, cy-r, cx+r, cy+r], 0, 180, fill=color, width=2)
    elif icon_type == 'politics':  # flag
        draw.line([cx, cy-r, cx, cy+r], fill=color, width=2)
        draw.polygon([(cx, cy-r), (cx+r, cy-r+4), (cx, cy-r+8)], fill=color)
    elif icon_type == 'court':  # gavel
        draw.rectangle([cx-r, cy-r//2, cx+r, cy+r//2], fill=color)
        draw.line([cx, cy+r//2, cx, cy+r], fill=color, width=2)
    elif icon_type == 'diplomacy':  # handshake
        draw.ellipse([cx-r, cy-r//2, cx, cy+r//2], outline=color, width=1)
        draw.ellipse([cx, cy-r//2, cx+r, cy+r//2], outline=color, width=1)
    elif icon_type == 'tech2':  # AI brain
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], outline=color, width=1)
        draw.line([cx-r//2, cy, cx+r//2, cy], fill=color)
        draw.line([cx, cy-r//2, cx, cy+r//2], fill=color)
    elif icon_type == 'nuclear':  # radiation
        import math
        for i in range(3):
            ang = i * 120
            x1 = cx + int((r-2) * math.cos(math.radians(ang)))
            y1 = cy + int((r-2) * math.sin(math.radians(ang)))
            x2 = cx + int(r * math.cos(math.radians(ang)))
            y2 = cy + int(r * math.sin(math.radians(ang)))
            draw.line([x1, y1, x2, y2], fill=color, width=2)
        draw.ellipse([cx-3, cy-3, cx+3, cy+3], fill=color)
    elif icon_type == 'fire':  # flame
        draw.polygon([(cx, cy-r), (cx-r//2, cy), (cx, cy+r//2), (cx+r//2, cy)], fill=color)
    elif icon_type == 'quake':  # seismograph
        draw.line([cx-r, cy, cx-r//2, cy-r, cx, cy+r, cx+r//2, cy-r, cx+r, cy], fill=color, width=1)
    elif icon_type == 'protest':  # raised fist
        draw.rectangle([cx-3, cy-r, cx+3, cy], fill=color)
        draw.polygon([(cx-5, cy), (cx+5, cy), (cx, cy+r)], fill=color)
    elif icon_type == 'royal':  # crown
        draw.polygon([(cx-r, cy+r), (cx-r, cy-r//2), (cx, cy-r), (cx+r, cy-r//2), (cx+r, cy+r)], outline=color, width=1)
    elif icon_type == 'award':  # medal
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], outline=color, width=1)
        draw.rectangle([cx-2, cy+r, cx+2, cy+r+4], fill=color)
    elif icon_type == 'tree':  # tree
        draw.rectangle([cx-1, cy, cx+1, cy+r], fill=color)
        draw.ellipse([cx-r, cy-r, cx+r, cy], outline=color, width=1)
    elif icon_type == 'satellite':  # satellite
        draw.rectangle([cx-r, cy-r//2, cx+r, cy+r//2], outline=color, width=1)
        draw.line([cx-r, cy, cx-r*2, cy-r], fill=color, width=1)
        draw.line([cx+r, cy, cx+r*2, cy+r], fill=color, width=1)
    else:  # default dot
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color)


# ─── Main render function ───
def render_poster() -> None:
    """Generate the 1024x1024 news poster and save as entry.png."""
    canvas = Image.new('RGB', (CANVAS_WIDTH, CANVAS_HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(canvas)

    # Layout constants
    MARGIN = 16
    GUTTER = 8
    cursor_y = MARGIN

    # ═══════════════════════════════════════════════════════════════
    # MASTHEAD
    # ═══════════════════════════════════════════════════════════════
    masthead_text = "THE WORLD — THURSDAY 3 DECEMBER 2026"
    draw.text((MARGIN, cursor_y), masthead_text, font=FONT_REGISTRY['masthead'], fill=FOREGROUND)
    cursor_y += 36
    subtitle_text = "1,000-POINT EDITION · 48 STORIES · 15 REGIONS"
    draw.text((MARGIN, cursor_y), subtitle_text, font=FONT_REGISTRY['subtitle'], fill=ACCENT_GOLD)
    cursor_y += 28
    # Divider line
    draw.line([(MARGIN, cursor_y), (CANVAS_WIDTH - MARGIN, cursor_y)], fill=(60, 60, 70), width=2)
    cursor_y += 16

    # ═══════════════════════════════════════════════════════════════
    # HERO BAND (3 stories)
    # ═══════════════════════════════════════════════════════════════
    hero_height = 130
    hero_top_y = cursor_y
    hero_width = (CANVAS_WIDTH - 2 * MARGIN - 2 * GUTTER) // 3

    hero_stories = [
        {
            'number': '−18%',
            'label': 'BITCOIN CRASH',
            'detail': 'Broad crypto selloff wipes $300B; BTC tests $85K',
            'color': RED_ALERT,
            'icon': 'crash',
            'region': 'USA'
        },
        {
            'number': '918',
            'label': 'RUSSIA-UKRAINE ESCALATION',
            'detail': 'Moscow claims 918 drones downed; Kyiv mall strike kills 4; German embassy hit',
            'color': RED_ALERT,
            'icon': 'war',
            'region': 'UKR'
        },
        {
            'number': 'PASS',
            'label': 'US CONGRESS EPSTEIN BILL',
            'detail': 'House approves declassification of Epstein files; Senate next',
            'color': BLUE_INFO,
            'icon': 'gov',
            'region': 'USA'
        }
    ]

    for idx, story in enumerate(hero_stories):
        story_x = MARGIN + idx * (hero_width + GUTTER)
        # Background panel color depends on severity
        panel_fill = (30, 28, 28) if story['color'] == RED_ALERT else (28, 30, 38)
        draw.rectangle(
            [story_x, hero_top_y, story_x + hero_width, hero_top_y + hero_height],
            fill=panel_fill, outline=story['color'], width=2
        )
        # Region color bar at top of panel
        draw.rectangle(
            [story_x, hero_top_y, story_x + hero_width, hero_top_y + 4],
            fill=story['color']
        )
        # Icon
        draw_icon(draw, story_x + 16, hero_top_y + 16, 32, story['icon'], story['color'])
        # Large number
        draw.text(
            (story_x + 16, hero_top_y + 52),
            story['number'],
            font=FONT_REGISTRY['hero_num'],
            fill=story['color']
        )
        # Label
        draw.text(
            (story_x + 16, hero_top_y + 104),
            story['label'],
            font=FONT_REGISTRY['hero_label'],
            fill=FOREGROUND
        )
        # Detail text (wrapped to 2 lines)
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

    # Map drawing area
    map_left = MARGIN
    map_width = CANVAS_WIDTH - 2 * MARGIN
    map_inner_height = 80

    # Rough continent polygons
    continents = [
        # Americas
        [(map_left + 20, map_top_y + 60), (map_left + 80, map_top_y + 20),
         (map_left + 140, map_top_y + 10), (map_left + 160, map_top_y + 40),
         (map_left + 140, map_top_y + 70), (map_left + 60, map_top_y + 70)],
        # Europe / Africa
        [(map_left + 320, map_top_y + 15), (map_left + 420, map_top_y + 10),
         (map_left + 440, map_top_y + 35), (map_left + 400, map_top_y + 60),
         (map_left + 320, map_top_y + 55)],
        # Asia
        [(map_left + 500, map_top_y + 10), (map_left + 700, map_top_y + 8),
         (map_left + 720, map_top_y + 35), (map_left + 680, map_top_y + 65),
         (map_left + 520, map_top_y + 60)],
        # Oceania
        [(map_left + 820, map_top_y + 45), (map_left + 860, map_top_y + 40),
         (map_left + 880, map_top_y + 60), (map_left + 840, map_top_y + 65)],
    ]
    for polygon in continents:
        draw.polygon(polygon, outline=(70, 70, 80), fill=(35, 35, 40), width=1)

    # Pin markers with region labels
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
        # Pin circle
        draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=pin_color, outline=FOREGROUND, width=1)
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=BACKGROUND)
        # Region label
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
    # DENSE GRID: 6 cols x 8 rows = 48 cells
    # ═══════════════════════════════════════════════════════════════
    grid_columns = 6
    grid_rows = 8
    cell_width = (CANVAS_WIDTH - 2 * MARGIN - (grid_columns - 1) * GUTTER) // grid_columns
    cell_height = 62  # fits icon + label + detail line

    grid_stories = [
        ("Kyiv", "09:57", "Mall strike kills 4", "Russian missile hits shopping center", "war", "UKR"),
        ("Moscow", "06:12", "Claims 918 drones downed", "Overnight air defense tally", "war", "RUS"),
        ("Berlin", "11:40", "Summons Russian envoy", "Embassy damaged in Kyiv strike", "diplomacy", "DEU"),
        ("Washington", "18:05", "House passes Epstein bill", "Declassification measure advances", "gov", "USA"),
        ("London", "09:15", "King cancels trip", "Health concerns delay state visit", "royal", "GBR"),
        ("Paris", "10:30", "Barnier survives vote", "No-confidence motion fails", "politics", "FRA"),
        ("Beijing", "04:00", "Yuan at 16-month low", "PBOC signals tolerance", "money", "CHN"),
        ("Seoul", "02:50", "Yoon declares emergency", "Opposition calls martial law", "politics", "KOR"),
        ("Tokyo", "01:20", "BOJ holds rates steady", "Wage growth watches", "money", "JPN"),
        ("Sydney", "00:45", "Albanese wins referendum", "Indigenous voice rejected", "politics", "AUS"),
        ("New Delhi", "03:30", "Monsoon deficit 18%", "Rice sowing lagging", "climate", "IND"),
        ("Dhaka", "02:10", "Hasina reshuffles cabinet", "Protests ease slightly", "politics", "BGD"),
        ("Islamabad", "04:45", "IMF tranche released", "$1.1B disbursed", "money", "PAK"),
        ("Tehran", "06:00", "Enrichment at 60%", "IAEA reports new highs", "nuclear", "IRN"),
        ("Riyadh", "07:30", "OPEC+ delays meeting", "Output cuts uncertain", "money", "SAU"),
        ("Jerusalem", "08:00", "Gaza death toll 44K", "Hamas rejects ceasefire", "war", "ISR"),
        ("Ramallah", "08:05", "PA seeks UN vote", "Statehood recognition push", "diplomacy", "PAL"),
        ("Damascus", "05:50", "Assad meets Putin", "Russian bases extended", "diplomacy", "SYR"),
        ("Beirut", "07:10", "Hezbollah drone hits", "Northern Israel on alert", "war", "LBN"),
        ("Ankara", "06:40", "Inflation hits 61%", "Central bank holds rate", "money", "TUR"),
        ("Cairo", "06:20", "Sisi wins third term", "Opposition boycotts", "politics", "EGY"),
        ("Khartoum", "05:30", "War enters month 20", "Famine spreads west", "war", "SDN"),
        ("Nairobi", "04:15", "Tax protests resume", "Police use tear gas", "protest", "KEN"),
        ("Pretoria", "05:00", "ANC loses majority", "Coalition talks start", "politics", "ZAF"),
        ("Lagos", "04:55", "Naira hits record low", "CBN intervenes", "money", "NGA"),
        ("Kinshasa", "03:40", "M23 advances east", "Rwanda denies support", "war", "COD"),
        ("Caracas", "14:30", "Maduro claims victory", "Opposition disputes count", "politics", "VEN"),
        ("Buenos Aires", "12:00", "Milei cuts 70K jobs", "Inflation slows to 4%", "money", "ARG"),
        ("Santiago", "11:45", "Pension reform passes", "Congress approves overhaul", "politics", "CHL"),
        ("Bogota", "13:20", "ELN ceasefire extended", "Peace talks resume", "diplomacy", "COL"),
        ("Mexico City", "15:00", "Sheinbaum sworn in", "First woman president", "politics", "MEX"),
        ("Ottawa", "16:15", "Trudeau faces caucus", "Leadership pressure builds", "politics", "CAN"),
        ("Brasilia", "14:00", "Lula vetoes bill", "Congress may override", "politics", "BRA"),
        ("Havana", "14:45", "Blackouts continue", "Grid collapse enters day 3", "disaster", "CUB"),
        ("Port-au-Prince", "15:30", "Gangs control 80%", "Kenya police deploy", "war", "HTI"),
        ("Kabul", "02:30", "Taliban bans education", "Women barred from med school", "politics", "AFG"),
        ("Kuala Lumpur", "00:10", "Anwar pushes reform", "Anti-corruption drive", "politics", "MYS"),
        ("Bangkok", "00:55", "Thaksin returns home", "Paroled after 15 years", "politics", "THA"),
        ("Hanoi", "01:40", "Party chief re-elected", "Anti-graft purge continues", "politics", "VNM"),
        ("Jakarta", "23:50", "Prabowo takes office", "Defense minister president", "politics", "IDN"),
        ("Manila", "00:35", "Marcos-Duterte feud", "VP resigns cabinet post", "politics", "PHL"),
        ("Singapore", "23:20", "Wong sworn in as PM", "Leadership transition done", "politics", "SGP"),
        ("Taipei", "23:05", "TSMC Arizona delay", "Chip plant to 2027", "tech", "TWN"),
        ("Warsaw", "10:00", "Tusk faces farmers", "EU border protests grow", "protest", "POL"),
        ("Budapest", "10:50", "Orban defies EU", "Rule-of-law funds frozen", "politics", "HUN"),
        ("Prague", "11:15", "Czech EU presidency", "Green deal focus", "politics", "CZE"),
        ("Vienna", "11:30", "Nehammer coalition", "FPÖ kept out of govt", "politics", "AUT"),
        ("Stockholm", "11:20", "NATO: Sweden ready", "Final ratification done", "diplomacy", "SWE"),
        ("Oslo", "12:05", "Oil fund hits $1.7T", "Sovereign wealth record", "money", "NOR"),
        ("Copenhagen", "10:45", "Denmark leads wind", "Offshore farm record", "climate", "DNK"),
        ("Helsinki", "12:30", "Border stays closed", "Russia hybrid threat", "diplomacy", "FIN"),
        ("Reykjavik", "13:00", "Volcano erupts again", "Grindavik evacuated", "disaster", "ISL"),
        ("Dublin", "12:50", "Apple tax €13B paid", "EU case concluded", "money", "IRL"),
        ("Lisbon", "13:15", "Socialists win snap", "Minority government", "politics", "PRT"),
        ("Madrid", "13:30", "Sanchez survives vote", "Catalan support holds", "politics", "ESP"),
        ("Rome", "13:45", "Meloni cuts migration", "Albania deal active", "politics", "ITA"),
        ("Athens", "14:00", "Mitsotakis visits US", "F-35 purchase confirmed", "diplomacy", "GRC"),
        ("Bucharest", "14:15", "Ciolacu leads polls", "Elections approaching", "politics", "ROU"),
        ("Sofia", "14:30", "Rotation govt forms", "Third election in year", "politics", "BGR"),
        ("Zagreb", "14:45", "Croatia joins Schengen", "Full membership done", "diplomacy", "HRV"),
        ("Ljubljana", "15:00", "Golob climate push", "Green transition law", "climate", "SVN"),
        ("Bratislava", "15:15", "Fico survives vote", "Protesters demand exit", "politics", "SVK"),
        ("Vilnius", "15:30", "Lithuania arms Taiwan", "China protests sharply", "diplomacy", "LTU"),
        ("Riga", "15:45", "Rail Baltica starts", "EU gauge track begins", "tech", "LVA"),
        ("Tallinn", "16:00", "Estonia 5G ready", "Huawei fully removed", "tech", "EST"),
        ("Minsk", "16:15", "Lukashenko extends", "Seventh term sought", "politics", "BLR"),
        ("Chisinau", "16:30", "Sandu wins runoff", "EU path confirmed", "diplomacy", "MDA"),
        ("Tbilisi", "16:45", "Protests enter week 3", "Foreign agents law back", "protest", "GEO"),
        ("Yerevan", "17:00", "Pashinyan concedes", "Border deal signed", "diplomacy", "ARM"),
        ("Baku", "17:15", "COP29 prep begins", "Oil state hosts climate", "climate", "AZE"),
        ("Astana", "17:30", "Tokayev reforms stall", "Parliament resists", "politics", "KAZ"),
        ("Bishkek", "17:45", "Japarov consolidates", "Constitutional changes", "politics", "KGZ"),
        ("Dushanbe", "18:00", "Rahmon dynasty firm", "Son named successor", "politics", "TJK"),
        ("Ashgabat", "18:15", "Berdimuhamedov cult", "Golden statues multiply", "politics", "TKM"),
        ("Ulaanbaatar", "18:30", "Oyu Tolgoi dispute", "Rio Tinto talks stall", "money", "MNG"),
        ("Pyongyang", "18:45", "Kim tests new ICBM", "Solid-fuel Hwasong-19", "nuclear", "PRK"),
    ]

    # Trim to exactly 48 stories
    grid_stories = grid_stories[:48]

    draw.text(
        (MARGIN, cursor_y),
        "THE GRID — 48 STORIES",
        font=FONT_REGISTRY['section'],
        fill=ACCENT_GOLD
    )
    cursor_y += 24
    grid_top_y = cursor_y

    for row_idx in range(grid_rows):
        for col_idx in range(grid_columns):
            story_index = row_idx * grid_columns + col_idx
            if story_index >= len(grid_stories):
                break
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

            # Bold label (3-5 words)
            label_left = cell_left + 30
            truncated_label = truncate_to_fit(label, 'cell_label', cell_width - 38)
            draw.text(
                (label_left, cell_top + 6),
                truncated_label,
                font=FONT_REGISTRY['cell_label'],
                fill=FOREGROUND
            )

            # Detail line with dateline
            detail_text = f"{city}, {time_utc} UTC — {detail}"
            detail_left = cell_left + 8
            detail_top = cell_top + 26
            truncated_detail = truncate_to_fit(detail_text, 'cell_detail', cell_width - 16)
            draw.text(
                (detail_left, detail_top),
                truncated_detail,
                font=FONT_REGISTRY['cell_detail'],
                fill=MUTED_TEXT
            )

    cursor_y = grid_top_y + grid_rows * (cell_height + GUTTER) + 8
    draw.line(
        [(MARGIN, cursor_y), (CANVAS_WIDTH - MARGIN, cursor_y)],
        fill=(60, 60, 70), width=1
    )
    cursor_y += 10

    # ═══════════════════════════════════════════════════════════════
    # BOTTOM TICKER
    # ═══════════════════════════════════════════════════════════════
    ticker_items = [
        "Markets: BTC −18% · ETH −22% · S&P futures flat",
        "War: 918 drones · Kyiv mall 4 dead · German embassy hit",
        "Tech: Meta EU fine risk · Nvidia Senate · Post-quantum push",
        "Climate: Record El Niño · 49M food insecure · Hottest year",
        "Politics: Epstein bill passes · SCOTUS AR-15 · Sanders AI emergency",
        "World: Kim in China · Muhyiddin free · Hasina stays · Buffett RIP",
    ]
    ticker_line = "  ·  ".join(ticker_items)
    # Ticker background
    draw.rectangle(
        [MARGIN, cursor_y, CANVAS_WIDTH - MARGIN, cursor_y + 28],
        fill=(22, 22, 26), outline=(60, 60, 70), width=1
    )
    # Truncate to fit width
    ticker_line = truncate_to_fit(ticker_line, 'ticker', CANVAS_WIDTH - 2 * MARGIN - 16)
    draw.text(
        (MARGIN + 8, cursor_y + 6),
        ticker_line,
        font=FONT_REGISTRY['ticker'],
        fill=MUTED_TEXT
    )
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
    footer_line2 = "SOURCES: AP, REUTERS, DW, EURONEWS, BLOOMBERG, VATICAN NEWS · 48 STORIES / 6 WIRES"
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
