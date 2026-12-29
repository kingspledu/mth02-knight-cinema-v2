import json
import os

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mth02-knight-cinema-v2'
with open(os.path.join(PROJ, 'data', 'book_text.json'), 'r', encoding='utf-8') as f:
    scenes = json.load(f)['scenes']

keys = [
    "bedroom", "sweatshirt", "flashlight", "lawn", "woods", "ladder", "hole in the floor",
    "bookmark", "spin", "fog", "castle", "knight", "horse", "drawbridge", "moat", "hawk",
    "windmill", "courtyard", "hall", "feast", "pie", "armory", "helmet", "visor", "guards",
    "dungeon", "Ta-da", "storeroom", "trapdoor", "secret passage", "precipice", "fell",
    "swim", "crocodile", "embankment", "moon", "cantered", "hill", "home", "medallion", "bed"
]
cur_ch = None
for sc in scenes:
    if sc['book_page'] != cur_ch:
        cur_ch = sc['book_page']
        cs = [x for x in scenes if x['book_page'] == cur_ch]
        print(f"\n=== CH.{cur_ch:02d}: {sc['chapter']} (idx {cs[0]['index']}..{cs[-1]['index']}, {len(cs)} scenes) ===")
    t = sc['text']
    if sc['index'] in (1, 115, 116, 217, 218, 303, 304, 363, 364, 427, 428, 503, 504, 611, 612, 696, 697, 782, 783, 850) or any(k.lower() in t.lower() for k in keys):
        if len(t) <= 130:
            print(f"  #{sc['index']:03d} ({sc['scene_id']}): {t}")
