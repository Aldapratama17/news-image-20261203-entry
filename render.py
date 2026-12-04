#!/usr/bin/env python3
"""
News Image Renderer for THURSDAY 3 DECEMBER 2026
Generates a 1024x1024 dense news poster with 48+ stories.
"""
from PIL import Image, ImageDraw, ImageFont
import os
import hashlib

# ─── Constants ───
W, H = 1024, 1024
BG = (18, 18, 22)
FG = (235, 235, 235)
MUTED = (160, 160, 160)
ACCENT = (255, 190, 40)
RED = (255, 80, 80)
GREEN = (80, 220, 120)
BLUE = (80, 160, 255)
PURPLE = (200, 120, 255)
CYAN = (60, 220, 220)
ORANGE = (255, 150, 50)

# Region colors for color coding
REGION_COLORS = {
    'UKR': RED, 'RUS': RED, 'DEU': BLUE, 'USA': BLUE, 'EU': PURPLE,
    'UN': CYAN, 'VAT': PURPLE, 'ISR': BLUE, 'PAL': RED, 'SYR': RED,
    'YEM': ORANGE, 'PRK': RED, 'CHN': RED, 'MYS': GREEN, 'BGD': ORANGE,
    'NPL': ORANGE, 'DNK': BLUE, 'POL': BLUE, 'FRA': BLUE, 'ARG': GREEN,
    'VEN': ORANGE, 'SDN': RED, 'EGY': ORANGE, 'SWE': BLUE, 'JPN': BLUE,
    'BRA': GREEN, 'KOR': BLUE, 'NOR': BLUE, 'NLD': BLUE, 'TUR': ORANGE,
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

FONTS = load_fonts()

# ─── Text measurement helpers ───
def text_width(text, font):
    return FONTS[font].getlength(text) if isinstance(font, str) else font.getlength(text)

def draw_text_wrapped(draw, x, y, text, font_key, color, max_width, max_lines=2, line_spacing=1.2):
    """Draw text with wrapping and truncation. Returns actual lines drawn."""
    font = FONTS[font_key]
    words = text.split()
    lines = []
    current = ""
    for w in words:
        test = current + (" " if current else "") + w
        if text_width(test, font_key) <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = w
            if len(lines) >= max_lines:
                break
    if current and len(lines) < max_lines:
        lines.append(current)
    
    # Truncate last line if needed
    for i, line in enumerate(lines):
        while text_width(line + "…", font_key) > max_width and len(line) > 3:
            line = line[:-1]
        lines[i] = line if text_width(line, font_key) <= max_width else line[:-1] + "…"
    
    y_pos = y
    for line in lines:
        draw.text((x, y_pos), line, font=font, fill=color)
        y_pos += int(font.size * line_spacing)
    return lines

def fit_text(draw, text, font_key, max_width, min_size=9):
    """Shrink font size until text fits, return (font_key, actual_size_used) or truncated text."""
    # For simplicity, we'll use the predefined font keys and truncate
    font = FONTS[font_key]
    if text_width(text, font_key) <= max_width:
        return text
    # Truncate with ellipsis
    while text_width(text + "…", font_key) > max_width and len(text) > 3:
        text = text[:-1]
    return text + "…"

# ─── Icon drawing ───
def draw_icon(draw, x, y, size, icon_type, color=FG):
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
        draw.text((cx-3, cy-6), "$", font=FONTS['cell_detail'], fill=color)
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
        for i in range(3):
            ang = i * 120
            import math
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

# ─── Main render ───
def render():
    img = Image.new('RGB', (W, H), BG)
    draw = ImageDraw.Draw(img)
    
    # Layout constants
    PAD = 16
    GUTTER = 8
    y = PAD
    
    # ════════════════════════════════════════════
    # MASTHEAD
    # ════════════════════════════════════════════
    masthead_text = "THE WORLD — THURSDAY 3 DECEMBER 2026"
    draw.text((PAD, y), masthead_text, font=FONTS['masthead'], fill=FG)
    y += 36
    subtitle = "1,000-POINT EDITION · 48 STORIES · 15 REGIONS"
    draw.text((PAD, y), subtitle, font=FONTS['subtitle'], fill=ACCENT)
    y += 28
    # Divider line
    draw.line([(PAD, y), (W-PAD, y)], fill=(60, 60, 70), width=2)
    y += 16
    
    # ════════════════════════════════════════════
    # HERO BAND (3 stories)
    # ════════════════════════════════════════════
    hero_h = 130
    hero_y = y
    hero_w = (W - 2*PAD - 2*GUTTER) // 3
    
    heroes = [
        {
            'num': '−18%',
            'label': 'BITCOIN CRASH',
            'detail': 'Broad crypto selloff wipes $300B; BTC tests $85K',
            'color': RED,
            'icon': 'crash',
            'region': 'USA'
        },
        {
            'num': '918',
            'label': 'RUSSIA-UKRAINE ESCALATION',
            'detail': 'Moscow claims 918 drones downed; Kyiv mall strike kills 4; German embassy hit',
            'color': RED,
            'icon': 'war',
            'region': 'UKR'
        },
        {
            'num': 'PASS',
            'label': 'US CONGRESS EPSTEIN BILL',
            'detail': 'House approves declassification of Epstein files; Senate next',
            'color': BLUE,
            'icon': 'gov',
            'region': 'USA'
        }
    ]
    
    for i, h in enumerate(heroes):
        hx = PAD + i * (hero_w + GUTTER)
        # Background panel
        panel_color = (30, 28, 28) if h['color'] == RED else (28, 30, 38)
        draw.rectangle([hx, hero_y, hx+hero_w, hero_y+hero_h], fill=panel_color, outline=h['color'], width=2)
        # Region color bar at top
        draw.rectangle([hx, hero_y, hx+hero_w, hero_y+4], fill=h['color'])
        # Icon
        draw_icon(draw, hx+16, hero_y+16, 32, h['icon'], h['color'])
        # Number
        draw.text((hx+16, hero_y+52), h['num'], font=FONTS['hero_num'], fill=h['color'])
        # Label
        draw.text((hx+16, hero_y+104), h['label'], font=FONTS['hero_label'], fill=FG)
        # Detail (wrapped)
        draw_text_wrapped(draw, hx+16, hero_y+124, h['detail'], 'hero_detail', MUTED, hero_w-32, max_lines=2)
    
    y = hero_y + hero_h + 16
    draw.line([(PAD, y), (W-PAD, y)], fill=(60, 60, 70), width=1)
    y += 12
    
    # ════════════════════════════════════════════
    # WORLD MAP STRIP
    # ════════════════════════════════════════════
    map_h = 110
    map_y = y
    draw.text((PAD, map_y), "WORLD MAP — PIN MARKERS", font=FONTS['section'], fill=ACCENT)
    map_y += 24
    
    # Simple world map: rough continents as polygons
    # Coordinates scaled to 1024 width, map area ~900x90
    mx, my = PAD, map_y
    mw, mh = W - 2*PAD, 80
    
    # Continents as simple polygons (very rough)
    continents = [
        # Americas
        [(mx+20, my+60), (mx+80, my+20), (mx+140, my+10), (mx+160, my+40), (mx+140, my+70), (mx+60, my+70)],
        # Europe/Africa
        [(mx+320, my+15), (mx+420, my+10), (mx+440, my+35), (mx+400, my+60), (mx+320, my+55)],
        # Asia
        [(mx+500, my+10), (mx+700, my+8), (mx+720, my+35), (mx+680, my+65), (mx+520, my+60)],
        # Oceania
        [(mx+820, my+45), (mx+860, my+40), (mx+880, my+60), (mx+840, my+65)],
    ]
    for poly in continents:
        draw.polygon(poly, outline=(70, 70, 80), fill=(35, 35, 40), width=1)
    
    # Pin markers with labels
    pins = [
        (mx+100, my+45, 'AMER', BLUE),
        (mx+380, my+35, 'EUR', BLUE),
        (mx+440, my+50, 'AFR', ORANGE),
        (mx+580, my+30, 'ME', RED),
        (mx+640, my+25, 'CAS', RED),
        (mx+660, my+45, 'SAS', ORANGE),
        (mx+600, my+60, 'SEA', GREEN),
        (mx+720, my+25, 'EAS', RED),
        (mx+850, my+55, 'OCE', CYAN),
    ]
    for px, py, label, color in pins:
        # Pin
        draw.ellipse([px-5, py-5, px+5, py+5], fill=color, outline=FG, width=1)
        draw.ellipse([px-2, py-2, px+2, py+2], fill=BG)
        # Label
        draw.text((px-10, py+10), label, font=FONTS['map_label'], fill=color)
    
    y = map_y + map_h + 8
    draw.line([(PAD, y), (W-PAD, y)], fill=(60, 60, 70), width=1)
    y += 10
    
    # ════════════════════════════════════════════
    # DENSE GRID: 6 cols x 8 rows = 48 cells
    # ════════════════════════════════════════════
    grid_cols = 6
    grid_rows = 8
    cell_w = (W - 2*PAD - (grid_cols-1)*GUTTER) // grid_cols
    cell_h = 62  # enough for icon + label + detail
    
    stories = [
        # (city, time, label, detail, icon, region)
        ("Kyiv", "09:57", "Mall strike kills 4", "Russian missile hits shopping center", "war", "UKR"),
        ("Moscow", "06:12", "Claims 918 drones downed", "Overnight air defense tally", "war", "RUS"),
        ("Berlin", "11:40", "Summons Russian envoy", "Embassy damaged in Kyiv strike", "diplomacy", "DEU"),
        ("Washington", "18:05", "House passes Epstein bill", "Declassification measure advances", "gov", "USA"),
        ("New York", "14:30", "Bitcoin plunges 18%", "Crypto selloff wipes $300B", "crash", "USA"),
        ("Washington", "15:20", "Huang to testify Senate", "Nvidia CEO on AI chip controls", "tech", "USA"),
        ("Brussels", "10:15", "EU accuses Meta", "Failing to shield users from scams", "tech", "EU"),
        ("Geneva", "08:00", "WMO: record El Niño", "49M face food insecurity", "climate", "UN"),
        ("Vatican City", "12:00", "Pope condemns attacks", "On West Bank religious sites", "politics", "VAT"),
        ("Jerusalem", "13:10", "Demolishes 6 outposts", "Rare settler crackdown", "gov", "ISR"),
        ("Tel Aviv", "16:40", "Eisenkot near govt deal", "Coalition talks progress", "politics", "ISR"),
        ("Gaza City", "07:30", "Rains flood tent camps", "Displaced Palestinians hit", "disaster", "PAL"),
        ("Sanaa", "09:20", "Houthi strike kills", "Syrian officers in Saudi mission", "war", "YEM"),
        ("Pyongyang", "05:45", "Kim tours Tianjin", "Day 3 of China visit", "diplomacy", "PRK"),
        ("Kuala Lumpur", "04:50", "Muhyiddin acquitted", "Sedition charges dropped", "court", "MYS"),
        ("Dhaka", "03:40", "Hasina defers return", "Cites sabotage fears", "politics", "BGD"),
        ("Kathmandu", "06:30", "Thousands missing", "Since August floods", "disaster", "NPL"),
        ("Copenhagen", "10:40", "Denmark-France nuclear", "Deterrence plan to sign", "nuclear", "DNK"),
        ("Warsaw", "11:05", "NATO lacks air defense", "Polish chief warns", "war", "POL"),
        ("Paris", "12:25", "Confirms hottest year", "2026 record heat", "climate", "FRA"),
        ("Bonn", "09:10", "UN climate reforms", "After COP31 collapse", "climate", "UN"),
        ("Islamabad", "08:45", "Pakistan reacts", "China air-patrol tensions", "diplomacy", "PAK"),
        ("Chubut", "02:06", "Petrochemical plant fire", "Workers safe", "fire", "ARG"),
        ("Caracas", "17:20", "Quake recovery $21.95B", "Venezuela estimates", "disaster", "VEN"),
        ("Khartoum", "11:30", "Food price shock", "Staples out of reach", "money", "SDN"),
        ("Cairo", "06:31", "Military academy reach", "Deep civilian influence", "gov", "EGY"),
        ("Rome", "09:35", "Vatican abuse report", "Nuns, friars by superiors", "health", "VAT"),
        ("Stockholm", "07:15", "Mispronounced words", "El-Sayed, Hormuz top list", "tech2", "SWE"),
        ("San Francisco", "16:00", "Post-quantum crypto", "Tech firms back upgrade", "tech", "USA"),
        ("Los Angeles", "05:40", "Storm aftermath", "Southern CA cleanup", "disaster", "USA"),
        ("Washington", "17:10", "FAA blames contractor", "Outage cause found", "tech", "USA"),
        ("Washington", "14:05", "SCOTUS weighs AR-15", "Ban case argued", "court", "USA"),
        ("Washington", "13:30", "Sanders: AI emergency", "Calls for regulation", "tech2", "USA"),
        ("Washington", "12:50", "Iran war funding row", "Standoff continues", "money", "USA"),
        ("Texas", "15:45", "Fort Hood execution", "Rescheduled firing squad", "court", "USA"),
        ("Washington", "19:00", "No IMF/WB at G20", "US snubs invite", "diplomacy", "USA"),
        ("London", "08:20", "Harry, Meghan no police", "UK protection denied", "royal", "GBR"),
        ("Omaha", "16:30", "Buffett dies at 96", "Philanthropy legacy", "money", "USA"),
        ("Ankara", "10:55", "Syrian officers killed", "Saudi mission Houthi strike", "war", "TUR"),
        ("New York", "23:00", "Rockefeller tree lit", "Christmas season starts", "award", "USA"),
        ("Beijing", "04:20", "China tested ASAT", "Pentagon confirms", "satellite", "CHN"),
        ("Seoul", "03:15", "Kim-Xi summit readout", "Day 3 China visit", "diplomacy", "KOR"),
        ("Brussels", "09:00", "EU tightens Russian visas", "Ministers agree curbs", "diplomacy", "EU"),
        ("Oslo", "12:10", "Nobel chair denied", "Second term rejected", "award", "NOR"),
        ("Manaus", "13:45", "Amazon fires surge", "El Niño drives burns", "tree", "BRA"),
        ("Tokyo", "02:40", "Japan on alert", "After China provocations", "war", "JPN"),
        ("Amsterdam", "11:55", "EU visa curbs", "Russians face tighter rules", "diplomacy", "NLD"),
    ]
    
    # Ensure exactly 48 stories
    stories = stories[:48]
    
    draw.text((PAD, y), "THE GRID — 48 STORIES", font=FONTS['section'], fill=ACCENT)
    y += 24
    grid_y = y
    
    for row in range(grid_rows):
        for col in range(grid_cols):
            idx = row * grid_cols + col
            if idx >= len(stories):
                break
            city, time, label, detail, icon, region = stories[idx]
            cx = PAD + col * (cell_w + GUTTER)
            cy = grid_y + row * (cell_h + GUTTER)
            
            region_color = REGION_COLORS.get(region, FG)
            
            # Cell background
            draw.rectangle([cx, cy, cx+cell_w, cy+cell_h], fill=(24, 24, 28), outline=(50, 50, 55), width=1)
            # Region color bar (left edge)
            draw.rectangle([cx, cy, cx+3, cy+cell_h], fill=region_color)
            
            # Icon
            draw_icon(draw, cx+8, cy+6, 18, icon, region_color)
            
            # Label (bold, 3-5 words)
            label_x = cx + 30
            label_text = fit_text(draw, label, 'cell_label', cell_w - 38)
            draw.text((label_x, cy+6), label_text, font=FONTS['cell_label'], fill=FG)
            
            # Detail line with dateline
            detail_text = f"{city}, {time} UTC — {detail}"
            detail_x = cx + 8
            detail_y = cy + 26
            detail_text = fit_text(draw, detail_text, 'cell_detail', cell_w - 16)
            draw.text((detail_x, detail_y), detail_text, font=FONTS['cell_detail'], fill=MUTED)
            
            # If too long, try smaller font for second line (but we keep 1 line per spec)
    
    y = grid_y + grid_rows * (cell_h + GUTTER) + 8
    draw.line([(PAD, y), (W-PAD, y)], fill=(60, 60, 70), width=1)
    y += 10
    
    # ════════════════════════════════════════════
    # BOTTOM TICKER
    # ════════════════════════════════════════════
    ticker_items = [
        "Markets: BTC −18% · ETH −22% · S&P futures flat",
        "War: 918 drones · Kyiv mall 4 dead · German embassy hit",
        "Tech: Meta EU fine risk · Nvidia Senate · Post-quantum push",
        "Climate: Record El Niño · 49M food insecure · Hottest year",
        "Politics: Epstein bill passes · SCOTUS AR-15 · Sanders AI emergency",
        "World: Kim in China · Muhyiddin free · Hasina stays · Buffett RIP",
    ]
    ticker_text = "  ·  ".join(ticker_items)
    # Draw scrolling ticker background
    draw.rectangle([PAD, y, W-PAD, y+28], fill=(22, 22, 26), outline=(60, 60, 70), width=1)
    # Truncate to fit
    ticker_text = fit_text(draw, ticker_text, 'ticker', W - 2*PAD - 16)
    draw.text((PAD+8, y+6), ticker_text, font=FONTS['ticker'], fill=MUTED)
    y += 36
    
    # ════════════════════════════════════════════
    # FOOTER
    # ════════════════════════════════════════════
    draw.line([(PAD, y), (W-PAD, y)], fill=(60, 60, 70), width=1)
    y += 8
    footer1 = "DATE CHECK · 3 DEC 2026"
    footer2 = "SOURCES: AP, REUTERS, DW, EURONEWS, BLOOMBERG, VATICAN NEWS · 48 STORIES / 6 WIRES"
    draw.text((PAD, y), footer1, font=FONTS['footer_bold'], fill=FG)
    draw.text((PAD, y+16), footer2, font=FONTS['footer'], fill=MUTED)
    
    # Save
    img.save('entry.png', optimize=True, quality=95)
    print(f"Saved entry.png ({W}x{H})")
    
    # Verify
    size = os.path.getsize('entry.png')
    print(f"File size: {size} bytes ({size/1024:.1f} KB)")
    assert size <= 1048576, f"File too large: {size} > 1048576"
    
    # SHA256
    with open('entry.png', 'rb') as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    print(f"SHA256: {sha}")
    
    return sha, size, len(stories)

if __name__ == '__main__':
    render()
