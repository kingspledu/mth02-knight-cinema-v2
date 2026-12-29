import json
import os
import re
from collections import Counter

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mth02-knight-cinema-v2'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_SESSION = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-29_6jEHgJwbUgUyuFiP'

STYLE_BASE = (
    "Ultra-realistic 35mm Kodak live-action cinema film still, natural film grain, "
    "optical lens depth, authentic human skin and fabric textures, dramatic theatrical lighting, "
    "strictly NO anime, NO cartoon, NO illustration, NO CGI look, NO text or subtitles"
)

SHOTS = {
    "A1_worms_eye_extreme_low": {"cat": "A", "desc": "18mm anamorphic worm's-eye extreme low-angle shot from floor/ground level tilting sharply upward, foreground elements framing bottom edge, towering vertical medieval scale"},
    "A2_gods_eye_top_down_90": {"cat": "A", "desc": "28mm 90-degree vertical top-down bird's-eye overhead shot looking straight down, dramatic geometric stone/floor/moat layout and shadows"},
    "A3_crane_diagonal_plunge": {"cat": "A", "desc": "35mm sweeping crane diagonal high-angle plunging shot looking down through foreground branches, castle arches, or rafters into the scene"},
    "A4_deep_focus_3layer_wide": {"cat": "A", "desc": "24mm deep-focus 3-layer cinema wide shot with distinct blurred foreground framing element, sharp midground subject, and atmospheric distant foggy castle/horizon"},
    "B1_diagonal_tracking_sprint": {"cat": "B", "desc": "35mm dynamic diagonal tracking shot with kinetic forward motion, fog/rain/cobblestones streaking past, urgent physical momentum"},
    "B2_dutch_tilt_20_suspense": {"cat": "B", "desc": "35mm intense 20-degree Dutch-tilt canted-angle suspense shot with sharp chiaroscuro torchlight/flashlight shadows and dramatic off-kilter tension"},
    "B3_frame_within_frame_stealth": {"cat": "B", "desc": "50mm stealth frame-within-frame shot peering tightly through foreground stone archway, wooden doorway, castle gate, or mist-shrouded branches"},
    "B4_foreshortened_impact_24mm": {"cat": "B", "desc": "24mm dramatic wide-angle foreshortened perspective with outstretched hand, silver flashlight beam, iron ring, or stepping foot thrusting toward the lens"},
    "C1_first_person_pov": {"cat": "C", "desc": "35mm immersive first-person POV shot from child eye-level looking directly at the subject with subtle foreground shoulder/hand edge"},
    "C2_tight_ots_confrontation": {"cat": "C", "desc": "50mm tight over-the-shoulder shot past foreground character's blurred shoulder onto the facing subject's expressive reaction"},
    "C3_split_diopter_dual_focus": {"cat": "C", "desc": "35mm classic split-diopter dual-focus cinema shot keeping both the sharp close foreground face/prop and the sharp distant threat simultaneously in focus"},
    "C4_reflection_water_glasses": {"cat": "C", "desc": "85mm intimate cinematic shot capturing dramatic torchlight, flashlight, or moonlight reflections across Jack's round glasses lenses or dark moat water"},
    "D1_extreme_macro_85mm": {"cat": "D", "desc": "85mm extreme macro close-up with razor-thin bokeh focusing tightly on expressive eyes, trembling hands, gold medallion, blue leather bookmark, or flashlight"},
    "D2_chiaroscuro_rimlight_silhouette": {"cat": "D", "desc": "50mm dramatic chiaroscuro rim-lit silhouette shot with glowing full moonlight, torchlight, or silver flashlight beam outlining the figures in mist"},
    "D3_ground_level_footstep_rush": {"cat": "D", "desc": "35mm ultra-low ground-skimming 10cm shot tracking sneakers on wet grass, castle cobblestones, dungeon puddles, or hooves in mist"},
    "D4_doorway_hatch_backlight": {"cat": "D", "desc": "35mm dramatic backlit frame through the square wooden floor opening, dungeon doorway, trapdoor hole, or castle gatehouse casting strong theatrical beams"},
}

POOL_DIALOGUE = ["C2_tight_ots_confrontation", "D1_extreme_macro_85mm", "B3_frame_within_frame_stealth", "A4_deep_focus_3layer_wide", "C3_split_diopter_dual_focus", "D2_chiaroscuro_rimlight_silhouette", "B2_dutch_tilt_20_suspense", "A1_worms_eye_extreme_low", "C4_reflection_water_glasses"]
POOL_ACTION = ["B1_diagonal_tracking_sprint", "D3_ground_level_footstep_rush", "A1_worms_eye_extreme_low", "C1_first_person_pov", "B4_foreshortened_impact_24mm", "A2_gods_eye_top_down_90", "D2_chiaroscuro_rimlight_silhouette", "A3_crane_diagonal_plunge", "B2_dutch_tilt_20_suspense"]
POOL_SUSPENSE = ["B2_dutch_tilt_20_suspense", "C1_first_person_pov", "D4_doorway_hatch_backlight", "A3_crane_diagonal_plunge", "B3_frame_within_frame_stealth", "C3_split_diopter_dual_focus", "D1_extreme_macro_85mm", "A1_worms_eye_extreme_low", "D2_chiaroscuro_rimlight_silhouette"]
POOL_PROP = ["D1_extreme_macro_85mm", "C4_reflection_water_glasses", "A2_gods_eye_top_down_90", "B4_foreshortened_impact_24mm", "C1_first_person_pov", "D2_chiaroscuro_rimlight_silhouette", "A4_deep_focus_3layer_wide", "B3_frame_within_frame_stealth"]

JACK_PJ = "Jack (8-year-old boy, messy brown hair, round tortoiseshell glasses ON, cozy blue-plaid cotton pajamas)"
JACK_DRY = "Jack (8-year-old boy, messy brown hair, round tortoiseshell glasses ON, warm burgundy-red cotton crewneck sweatshirt, dark-blue jeans, sneakers, worn brown leather backpack)"
JACK_HELMET = "Jack (8-year-old boy in warm burgundy sweatshirt, dark jeans, brown backpack, with a HUGE heavy 14th-century steel knight helmet with CLOSED steel visor stuck over his head)"
JACK_WET = "Jack (8-year-old boy, soaking-wet messy brown hair, water-streaked round glasses, drenched burgundy sweatshirt, soaking-wet dark jeans, wet sneakers, wet brown leather backpack)"

ANNIE_PJ = "Annie (7-year-old girl, bright blonde twin pigtails, cozy nightgown/pajamas)"
ANNIE_DRY = "Annie (7-year-old girl, bright blonde twin pigtails, warm forest-teal cotton crewneck sweatshirt, dark-blue jeans, sneakers, shiny silver metal flashlight)"
ANNIE_WET = "Annie (7-year-old girl, damp blonde twin pigtails, soaking-wet forest-teal crewneck sweatshirt, drenched dark jeans, wet sneakers)"

KNIGHT = "mysterious towering 14th-century medieval knight in gleaming dark-burnished full steel plate armor with CLOSED pointed bascinet visor hiding his face, riding a massive glossy black medieval warhorse"
GUARDS = "three burly 14th-century medieval castle guards in riveted chainmail hauberks, iron kettle helmets, rough wool surcoats, holding iron spears and blazing wooden torches"
PIE_MAN = "medieval kitchen servant in rough linen tunic and apron carrying a huge wooden tray piled high with golden-crusted meat pies"

TH_BLUEPRINT = (
    "SPATIAL BLUEPRINT: rustic wooden Magic Tree House interior with rough plank walls, "
    "ONE open square wooden window on the side wall, and ONE square wooden FLOOR OPENING (trapdoor hatch) in the wooden floorboards; "
    "the rope ladder connects EXCLUSIVELY through the square wooden FLOOR OPENING and NEVER hangs from the wall window"
)

BEATS = [
    # === CH.01: 1. The Dark Woods (#001..#115) ===
    {"beat_id": "ch01_b01_bedroom_pajamas", "range": (1, 61), "camera_side": "INDOOR",
     "static_set": "Dim pre-dawn Frog Creek suburban boy's bedroom lit by a warm bedside lamp, notebook list and gold 'M' medallion on bedside desk, dark blue pre-dawn sky outside window",
     "chars": [JACK_PJ, ANNIE_PJ], "absent": ["knight", "guards", "castle", "tree house"],
     "eyeline": "Jack sitting on bed in pajamas with glasses on reading his notebook, Annie whispering eagerly beside him",
     "wardrobe": "Cozy bedroom pajamas (NO sweatshirts yet)", "mood": "dialogue"},
    {"beat_id": "ch01_b02_dress_flashlight_woods", "range": (62, 102), "camera_side": "OUTDOOR",
     "static_set": "Pitch-dark pre-dawn Frog Creek lawn and shadowy oak woods pierced by a bright narrow beam of silver flashlight illuminating misty dark oak trunks and damp ferns; NO tree house visible yet",
     "chars": [JACK_DRY, ANNIE_DRY], "absent": ["knight", "guards", "castle", "tree house"],
     "eyeline": "Annie leading ahead right shining the silver flashlight beam through dark trees, Jack hurrying behind in burgundy sweatshirt and brown backpack",
     "wardrobe": "Jack warm burgundy sweatshirt + jeans + backpack; Annie forest-teal sweatshirt + jeans + silver flashlight", "mood": "suspense"},
    {"beat_id": "ch01_b03_spot_climb_dark_oak", "range": (103, 115), "camera_side": "OUTDOOR",
     "static_set": "Tallest ancient oak tree in dark pre-dawn Frog Creek woods lit by Annie's upward silver flashlight beam revealing the rustic wooden Magic Tree House high in the branches with rope ladder hanging straight down from its underside floor opening",
     "chars": [JACK_DRY, ANNIE_DRY], "absent": ["knight", "guards", "castle"],
     "eyeline": "Annie gripping flashlight and climbing high up the rope ladder, Jack standing alone at dark tree base tilting head upward",
     "wardrobe": "Jack burgundy sweatshirt; Annie forest-teal sweatshirt + flashlight", "mood": "action"},

    # === CH.02: 2. Leaving Again (#116..#217) ===
    {"beat_id": "ch02_b01_indoor_castle_book", "range": (116, 151), "camera_side": "INDOOR",
     "static_set": f"Dim breaking-dawn interior of the rustic wooden Magic Tree House, silver flashlight beam illuminating scattered hardcover books on wooden floorboards including the Pennsylvania book (red silk bookmark) and the open castle book (blue leather bookmark). {TH_BLUEPRINT}. STRICTLY NO knight yet",
     "chars": [JACK_DRY, ANNIE_DRY], "absent": ["knight", "guards", "castle"],
     "eyeline": "Jack crawling up through the square wooden FLOOR OPENING and looking at the open castle book lit by Annie's flashlight",
     "wardrobe": "Jack burgundy sweatshirt; Annie forest-teal sweatshirt + flashlight", "mood": "prop"},
    {"beat_id": "ch02_b02_window_knight_spin", "range": (152, 174), "camera_side": "INDOOR",
     "static_set": f"Inside the rustic wooden Magic Tree House at breaking dawn — Annie shining her flashlight down out the open side window revealing a towering armored medieval knight riding a giant black horse through the misty woods below — then the roaring wind rises and the tree house spins wildly! {TH_BLUEPRINT}",
     "chars": [JACK_DRY, ANNIE_DRY, KNIGHT], "absent": ["guards"],
     "eyeline": "Jack and Annie leaning at the open side window staring down in shock at the armored knight on the black horse far below before bracing as the room spins",
     "wardrobe": "Jack burgundy sweatshirt; Annie forest-teal sweatshirt + flashlight", "mood": "suspense"},
    {"beat_id": "ch02_b03_window_fog_castle_descend", "range": (175, 217), "camera_side": "INDOOR",
     "static_set": f"Misty medieval night outside the open side window of the rustic wooden Magic Tree House — a towering grey-stone medieval castle looms out of thick silver fog in the distance while the armored knight rides away below; Annie clips the flashlight to her belt and scoots down through the square wooden FLOOR OPENING followed by Jack. {TH_BLUEPRINT}",
     "chars": [JACK_DRY, ANNIE_DRY], "absent": ["guards"],
     "eyeline": "Jack on left gripping the Pennsylvania book trying to stop Annie as she clips her flashlight to her belt and climbs down the square FLOOR OPENING on right",
     "wardrobe": "Jack burgundy sweatshirt + backpack; Annie forest-teal sweatshirt + flashlight clipped to belt", "mood": "dialogue"},

    # === CH.03: 3. Across the Bridge (#218..#303) ===
    {"beat_id": "ch03_b01_foggy_hill_read_book", "range": (218, 298), "camera_side": "OUTDOOR",
     "static_set": "Cool misty medieval night on a foggy grassy hill beneath the oak tree house looking across thick swirling silver fog toward the distant torchlit grey-stone castle, wooden drawbridge spanning a dark moat, stone hawk house, and wooden windmill — Jack studying the castle book by silver flashlight beam while Annie peers eagerly toward the castle",
     "chars": [JACK_DRY, ANNIE_DRY], "absent": ["guards"],
     "eyeline": "Jack on left illuminating the open castle book with flashlight and writing notes, Annie on right pointing excitedly through the fog toward the distant castle",
     "wardrobe": "Jack burgundy sweatshirt + backpack + flashlight; Annie forest-teal sweatshirt", "mood": "dialogue"},
    {"beat_id": "ch03_b02_annie_dashes_drawbridge", "range": (299, 303), "camera_side": "OUTDOOR",
     "static_set": "Fog-shrouded timber drawbridge crossing the dark misty castle moat toward the blazing torchlit stone gatehouse of the 14th-century medieval castle — Annie sprinting swiftly across the drawbridge and vanishing through the stone archway while Jack stares from the foggy bank",
     "chars": [JACK_DRY, ANNIE_DRY], "absent": ["knight", "guards"],
     "eyeline": "Annie sprinting right across the foggy wooden drawbridge into the torchlit castle gate while Jack watches in dismay from left",
     "wardrobe": "Jack burgundy sweatshirt; Annie forest-teal sweatshirt", "mood": "action"},

    # === CH.04: 4. Into the Castle (#304..#363) ===
    {"beat_id": "ch04_b01_courtyard_well_horses", "range": (304, 338), "camera_side": "OUTDOOR",
     "static_set": "Torchlit cobbled medieval castle courtyard at night surrounded by towering grey stone battlements and a stone courtyard well in the center; distant silhouette of a guard high on the rampart wall and stable boys leading the knight's glossy black horse into the wooden stables while Jack joins Annie hiding behind the stone well",
     "chars": [JACK_DRY, ANNIE_DRY], "absent": ["knight"],
     "eyeline": "Jack dashing across the drawbridge and crouching beside Annie behind the stone well watching the black horse vanish into the stables",
     "wardrobe": "Jack burgundy sweatshirt + backpack; Annie forest-teal sweatshirt", "mood": "suspense"},
    {"beat_id": "ch04_b02_great_hall_feast_pies", "range": (339, 363), "camera_side": "INDOOR",
     "static_set": "Dim torchlit stone archway peering into the cavernous roaring-fire Great Hall of the medieval castle packed with feasting lords, ladies, heraldic banners, and hounds — suddenly a medieval kitchen servant carrying a towering tray of meat pies spots Jack and Annie in the hall and shouts as they bolt down a dim stone corridor!",
     "chars": [JACK_DRY, ANNIE_DRY, PIE_MAN], "absent": ["knight", "guards"],
     "eyeline": "Jack and Annie peeking stealthily from left stone archway into the blazing Great Hall, then whirling to flee past the startled pie servant on right",
     "wardrobe": "Jack burgundy sweatshirt; Annie forest-teal sweatshirt; medieval servant with huge pie tray", "mood": "action"},

    # === CH.05: 5. Trapped (#364..#427) ===
    {"beat_id": "ch05_b01_armory_flashlight_explore", "range": (364, 404), "camera_side": "INDOOR",
     "static_set": "Dark cold stone medieval Castle Armory room lit only by a narrow silver flashlight beam sweeping across towering rows of empty gleaming steel plate armor, breastplates, shields, swords, and shelves of heavy steel helmets — STRICTLY ONLY Jack and Annie inside, NO guards yet",
     "chars": [JACK_DRY, ANNIE_DRY], "absent": ["knight", "guards"],
     "eyeline": "Jack and Annie stepping cautiously into the dark armory sweeping their flashlight beam across hollow suits of armor and checking the castle book",
     "wardrobe": "Jack burgundy sweatshirt + backpack + flashlight; Annie forest-teal sweatshirt", "mood": "suspense"},
    {"beat_id": "ch05_b02_jack_helmet_crash", "range": (405, 424), "camera_side": "INDOOR",
     "static_set": "Dark stone medieval Castle Armory lit by Annie's frantic flashlight beam as Jack drags a HUGE heavy steel medieval knight helmet over his head, the steel visor slams SHUT blinding him, and he loses balance crashing noisily into clattering piles of steel armor! STRICTLY ONLY Jack and Annie",
     "chars": [JACK_HELMET, ANNIE_DRY], "absent": ["knight", "guards"],
     "eyeline": "Jack stumbling in the huge closed-visor steel helmet crashing into armor racks while Annie tries frantically to steady him",
     "wardrobe": "Jack wearing HUGE closed-visor steel knight helmet over burgundy sweatshirt; Annie forest-teal sweatshirt", "mood": "action"},
    {"beat_id": "ch05_b03_guards_burst_in_torch", "range": (425, 427), "camera_side": "INDOOR",
     "static_set": "Medieval Castle Armory suddenly flooded with blinding orange blazing torchlight as three burly chainmail-clad castle guards burst in, yank the heavy steel helmet off Jack's head, and tower over Jack and Annie with spears",
     "chars": [JACK_DRY, ANNIE_DRY, GUARDS], "absent": ["knight"],
     "eyeline": "Jack blinking in blinding torchlight on floor looking up at three towering chainmail castle guards holding blazing torches",
     "wardrobe": "Jack burgundy sweatshirt (helmet NOW OFF); Annie forest-teal sweatshirt; 3 chainmail guards with kettle helmets & torches", "mood": "suspense"},

    # === CH.06: 6. Ta-da! (#428..#503) ===
    {"beat_id": "ch06_b01_march_to_dungeon", "range": (428, 461), "camera_side": "INDOOR",
     "static_set": "Long dark torchlit stone castle corridor and steep winding subterranean stone stairs as three burly chainmail castle guards with spears and blazing torches march captured Jack and Annie downward toward the dungeon",
     "chars": [JACK_DRY, ANNIE_DRY, GUARDS], "absent": ["knight"],
     "eyeline": "Three armed castle guards marching Jack and Annie left-to-right down the flickering torchlit stone dungeon stairs",
     "wardrobe": "Jack burgundy sweatshirt (Annie carrying his brown backpack!); Annie forest-teal sweatshirt", "mood": "suspense"},
    {"beat_id": "ch06_b02_dungeon_tada_flashlight", "range": (462, 503), "camera_side": "INDOOR",
     "static_set": "Cold clammy dripping stone subterranean Castle Dungeon with dark floor puddles — Annie whips the shiny silver flashlight out of Jack's backpack, switches ON a dazzling silver-white beam shouting 'Ta-da!', terrifying the superstitious medieval guards who drop their sizzling torch into a puddle and fall flat on the wet stone floor as Jack and Annie dash out!",
     "chars": [JACK_DRY, ANNIE_DRY, GUARDS], "absent": ["knight"],
     "eyeline": "Bold Annie on left aiming the blazing silver flashlight beam like a magic wand at the three terrified medieval guards dropping to the wet floor on right",
     "wardrobe": "Jack burgundy sweatshirt; Annie forest-teal sweatshirt waving blazing silver flashlight; terrified chainmail guards", "mood": "action"},

    # === CH.07: 7. A Secret Passage (#504..#611) ===
    {"beat_id": "ch07_b01_storeroom_map_trapdoor", "range": (504, 564), "camera_side": "INDOOR",
     "static_set": "Dusty dark subterranean stone Castle Storeroom stacked with wooden wine barrels and sacks lit only by a narrow silver flashlight beam — Jack checking the castle map in his book, counting five flagstones from the doorway, and prying open a hidden heavy iron-ringed wooden FLOOR TRAPDOOR revealing a small wooden ladder descending into darkness. STRICTLY ONLY Jack and Annie",
     "chars": [JACK_DRY, ANNIE_DRY], "absent": ["knight", "guards"],
     "eyeline": "Jack and Annie kneeling over the open iron-ringed wooden floor trapdoor shining the flashlight down onto the small wooden ladder",
     "wardrobe": "Jack burgundy sweatshirt + backpack + flashlight; Annie forest-teal sweatshirt", "mood": "prop"},
    {"beat_id": "ch07_b02_secret_passage_tunnel", "range": (565, 593), "camera_side": "INDOOR",
     "static_set": "Claustrophobic narrow damp rough-hewn stone Secret Passage tunnel deep inside the castle walls illuminated only by a dimming, flickering narrow silver flashlight beam as Jack and Annie creep forward single-file before Jack puts the dying flashlight into his backpack",
     "chars": [JACK_DRY, ANNIE_DRY], "absent": ["knight", "guards"],
     "eyeline": "Jack leading forward right holding dimming flashlight beam along wet rough stone walls, Annie close behind him",
     "wardrobe": "Jack burgundy sweatshirt + backpack; Annie forest-teal sweatshirt", "mood": "suspense"},
    {"beat_id": "ch07_b03_precipice_fall_splash", "range": (594, 611), "camera_side": "OUTDOOR",
     "static_set": "Dark misty rocky precipice just outside the narrow stone secret-passage exit jutting high above the pitch-black fog-shrouded castle moat water at night — Jack slips in the pitch darkness and plunges downward into a huge foaming SPLASH in the black moat below!",
     "chars": [JACK_DRY, ANNIE_DRY], "absent": ["knight", "guards"],
     "eyeline": "Jack stepping out onto the dark misty stone ledge, slipping downward toward the black moat water while Annie gasps behind",
     "wardrobe": "Jack burgundy sweatshirt + backpack; Annie forest-teal sweatshirt", "mood": "action"},

    # === CH.08: 8. The Knight (#612..#696) ===
    {"beat_id": "ch08_b01_swim_black_moat", "range": (612, 659), "camera_side": "OUTDOOR",
     "static_set": "Freezing pitch-black misty castle moat water at night, dark rippling swirls and silver-blue mist hovering over the water as soaking-wet Jack clutches his glasses and dog-paddles desperately with heavy wet backpack while drenched Annie swims beside him reaching out her hand to pull him toward the bank (NO visible crocodiles — only tense dark ripples)",
     "chars": [JACK_WET, ANNIE_WET], "absent": ["knight", "guards"],
     "eyeline": "Soaking-wet Jack paddling desperately through dark misty moat water reaching for drenched Annie's outstretched hand",
     "wardrobe": "SOAKING-WET burgundy sweatshirt + wet backpack + water-streaked glasses; SOAKING-WET forest-teal sweatshirt", "mood": "action"},
    {"beat_id": "ch08_b02_wet_bank_mist_lost", "range": (660, 686), "camera_side": "OUTDOOR",
     "static_set": "Cold foggy wet grassy embankment beside the unseen misty castle moat at night — thick swirling dark fog swallowing everything — shivering drenched Jack and Annie shaking water off glasses and pulling out the dead flashlight in total misty darkness. STRICTLY ONLY Jack and Annie, NO knight yet",
     "chars": [JACK_WET, ANNIE_WET], "absent": ["knight", "guards"],
     "eyeline": "Drenched shivering Jack and Annie huddled together on wet grass peering helplessly into thick dark night mist",
     "wardrobe": "SOAKING-WET burgundy sweatshirt + wet backpack; SOAKING-WET forest-teal sweatshirt", "mood": "suspense"},
    {"beat_id": "ch08_b03_full_moon_knight_appears", "range": (687, 696), "camera_side": "OUTDOOR",
     "static_set": "Dramatic full silver moon suddenly breaking through dark night clouds casting a radiant spotlight pool across the misty wet embankment — revealing the towering mysterious medieval Knight in gleaming silver-lit steel plate armor with CLOSED visor sitting silently atop his massive glossy black warhorse staring straight at drenched Jack and Annie!",
     "chars": [JACK_WET, ANNIE_WET, KNIGHT], "absent": ["guards"],
     "eyeline": "Soaking-wet Jack and Annie frozen in awe on left looking up at the towering moonlit armored Knight atop the black warhorse on right",
     "wardrobe": "SOAKING-WET kids; Knight in moonlit gleaming steel plate armor with closed visor atop black warhorse", "mood": "suspense"},

    # === CH.09: 9. Under the Moon (#697..#782) ===
    {"beat_id": "ch09_b01_knight_moonlit_ride", "range": (697, 738), "camera_side": "OUTDOOR",
     "static_set": "Radiant full-moonlit grassy trail along the shimmering silver castle moat and misty oak grove at night — the noble silent Knight dismounts, gently lifts drenched Annie and Jack onto the back of his giant black warhorse, mounts behind them, and canters smoothly through the silver mist straight to the oak tree holding the Magic Tree House before riding away into the mist",
     "chars": [JACK_WET, ANNIE_WET, KNIGHT], "absent": ["guards"],
     "eyeline": "Drenched Annie in front, drenched Jack in middle, and towering armored Knight behind riding left-to-right atop the magnificent black warhorse under the full moon",
     "wardrobe": "SOAKING-WET burgundy & forest-teal sweatshirts; Knight in moonlit full plate armor with closed visor", "mood": "action"},
    {"beat_id": "ch09_b02_indoor_watch_knight_spin_home", "range": (739, 782), "camera_side": "INDOOR",
     "static_set": f"Dark misty interior of the rustic wooden Magic Tree House — drenched shivering Jack and Annie looking out the open side window catching one last silver glint of the Knight's armor on a distant hill before dark clouds swallow the moon, then feeling the red silk bookmark in the Pennsylvania book and spinning home! {TH_BLUEPRINT}",
     "chars": [JACK_WET, ANNIE_WET], "absent": ["guards"],
     "eyeline": "Soaking-wet shivering Jack and Annie peering out the dark window then pointing firmly at the Pennsylvania book as the room spins",
     "wardrobe": "SOAKING-WET burgundy sweatshirt + wet backpack; SOAKING-WET forest-teal sweatshirt", "mood": "suspense"},

    # === CH.10: 10. One Mystery Solved (#783..#850) ===
    {"beat_id": "ch10_b01_dawn_woods_run_home", "range": (783, 819), "camera_side": "OUTDOOR",
     "static_set": "Warm peaceful breaking-dawn Frog Creek Pennsylvania oak woods, deserted quiet suburban street, and wet front lawn bathed in soft early-morning rose-and-blue dawn light as damp Jack and Annie climb down the rope ladder and creep silently back into their warm suburban house",
     "chars": [JACK_WET, ANNIE_WET], "absent": ["knight", "guards", "castle"],
     "eyeline": "Damp Jack and Annie hurrying quietly left-to-right out of the dawn woods across their quiet suburban lawn into their house",
     "wardrobe": "Damp burgundy sweatshirt + wet backpack; damp forest-teal sweatshirt", "mood": "action"},
    {"beat_id": "ch10_b02_bedroom_lamp_m_mystery", "range": (820, 845), "camera_side": "INDOOR",
     "static_set": "Warm glowing bedside lamp in Jack's cozy Frog Creek bedroom at early dawn — ONLY Jack sitting on his bed pulling the blue leather bookmark from his damp backpack, discovering the matching letter 'M' on the leather bookmark, and placing it side-by-side beside the gleaming gold 'M' medallion and wet notebook!",
     "chars": [JACK_WET], "absent": ["Annie", "knight", "guards", "castle"],
     "eyeline": "Jack leaning closely under the warm bedside lamp studying the matching letter 'M' on both the blue leather bookmark and gold medallion",
     "wardrobe": "Jack damp burgundy sweatshirt sitting on bedroom bed", "mood": "prop"},
    {"beat_id": "ch10_b03_dream_moonlit_knight_mist", "range": (846, 850), "camera_side": "OUTDOOR",
     "static_set": "Dreamlike ethereal silver-moonlit medieval hilltop beyond the distant castle walls shrouded in luminous floating mist — Jack, Annie, and the silent armored Knight riding together atop the giant black warhorse soaring peacefully up over the moonlit hill into the silver mist",
     "chars": [JACK_DRY, ANNIE_DRY, KNIGHT], "absent": ["guards"],
     "eyeline": "All three riding majestically left-to-right up the moonlit misty hilltop into glowing silver clouds",
     "wardrobe": "Soft luminous dreamlike silver-moonlight atmosphere", "mood": "suspense"},
]

SANITIZE_RULES = {
    "knight": [
        (r"\bknights?\b", "armored storybook figure mentioned in words"),
    ],
    "guards": [
        (r"\bguards?\b", "unseen castle danger mentioned in words"),
    ],
    "castle": [
        (r"\bcastle book\b", "old illustrated hardcover book"),
        (r"\bcastles?\b", "distant storybook fortress mentioned in words"),
    ],
    "tree house": [
        (r"\btree house\b", "secret wooden hideout mentioned in words"),
    ],
}


def sanitize_action(text, absent_list):
    s = text.strip()
    for entity in absent_list:
        for pat, rep in SANITIZE_RULES.get(entity, []):
            s = re.sub(pat, rep, s, flags=re.IGNORECASE)
    return s


def pick_shot(mood, text, prev_shot, prev_cat, shot_counts):
    t = text.lower()
    if any(k in t for k in ["book", "bookmark", "medallion", "flashlight", "helmet", "map", "trapdoor", "glasses", "notebook", "letter m", "lamp", "picture"]):
        pool = POOL_PROP
    elif mood == "action" or any(k in t for k in ["ran", "run", "climb", "dash", "swim", "fell", "splash", "spin", "leap", "ride", "canter", "march", "crash"]):
        pool = POOL_ACTION
    elif mood == "suspense" or any(k in t for k in ["whisper", "dark", "fog", "mist", "torch", "dungeon", "moon", "froze", "shiver", "creepy", "shriek"]):
        pool = POOL_SUSPENSE
    else:
        pool = POOL_DIALOGUE

    candidates = [s for s in pool if s != prev_shot and SHOTS[s]["cat"] != prev_cat]
    if not candidates:
        candidates = [s for s in SHOTS.keys() if s != prev_shot and SHOTS[s]["cat"] != prev_cat]
    candidates.sort(key=lambda s: (shot_counts[s], (pool.index(s) if s in pool else 99)))
    return candidates[0]


def build():
    bundle_path = os.path.join(DATA_DIR, 'reader_bundle.js')
    with open(bundle_path, 'r', encoding='utf-8') as f:
        raw_js = f.read()
    m = re.search(r'window\.READER_DATA\s*=\s*(\{.*\})\s*;?\s*$', raw_js, re.S)
    bundle = json.loads(m.group(1))
    flat_scenes = bundle['scenes']
    total = len(flat_scenes)
    assert total == 850, f"Expected 850 clean scenes, got {total}"

    beat_by_idx = {}
    for b in BEATS:
        lo, hi = b['range']
        for idx in range(lo, hi + 1):
            assert idx not in beat_by_idx, f"Overlap at #{idx}"
            beat_by_idx[idx] = b
    assert len(beat_by_idx) == total, f"Coverage mismatch: {len(beat_by_idx)} vs {total}"

    scenes_out = []
    prev_shot, prev_cat = None, None
    shot_counts = Counter()

    for idx_1, sc in enumerate(flat_scenes, start=1):
        beat = beat_by_idx[idx_1]
        shot_id = pick_shot(beat['mood'], sc['text'], prev_shot, prev_cat, shot_counts)
        shot_info = SHOTS[shot_id]
        shot_counts[shot_id] += 1
        prev_shot, prev_cat = shot_id, shot_info['cat']

        clean_action = sanitize_action(sc['text'], beat['absent'])
        sc['index'] = idx_1
        sc['beat_id'] = beat['beat_id']
        sc['camera_side'] = beat['camera_side']
        sc['camera_angle'] = shot_id
        sc['image'] = f"assets/scenes/{sc['scene_id']}.jpg"

        ch_num = int(sc['book_page'])
        scenes_out.append({
            "index": idx_1,
            "scene_id": sc['scene_id'],
            "chapter_id": f"ch{ch_num:02d}",
            "chapter_title": sc['chapter'],
            "book_page": sc['orig_page'],
            "text": sc['text'],
            "beat_id": beat['beat_id'],
            "camera_side": beat['camera_side'],
            "static_set": beat['static_set'],
            "on_stage_characters": beat['chars'],
            "absent_guard": beat['absent'],
            "wardrobe_and_prop_state": beat['wardrobe'],
            "eyeline_and_direction": beat['eyeline'],
            "camera_angle": shot_id,
            "camera_category": shot_info['cat'],
            "camera_desc": shot_info['desc'],
            "single_beat_action": clean_action,
        })

    sheets = []
    sheet_num = 0
    for b in BEATS:
        lo, hi = b['range']
        beat_scenes = [scenes_out[i - 1] for i in range(lo, hi + 1)]
        for cs in range(0, len(beat_scenes), 6):
            chunk = beat_scenes[cs : cs + 6]
            sheet_num += 1
            sid = f"sheet_{sheet_num:03d}"
            padded = list(chunk)
            while len(padded) < 6:
                padded.append(chunk[-1])

            panel_lines = []
            for p_i, p_sc in enumerate(padded, start=1):
                row_lbl = "Top" if p_i <= 3 else "Bottom"
                col_lbl = ["Left", "Center", "Right"][(p_i - 1) % 3]
                panel_lines.append(
                    f"Panel {p_i} ({row_lbl}-{col_lbl}): [{p_sc['camera_angle']}] {p_sc['camera_desc']}. "
                    f"Single-beat moment: \"{p_sc['single_beat_action']}\""
                )

            absent_clause = (
                f"STRICTLY ONLY [{', '.join(c.split('(')[0].strip() for c in b['chars']) or 'EMPTY LANDSCAPE'}] — "
                f"ABSOLUTE ZERO [{', '.join(b['absent'])}] ANYWHERE in any panel."
            )
            prompt = (
                "Create a crisp 16:9 horizontal film storyboard contact sheet divided strictly as follows: "
                "LEFT 84% contains a neat 3-column × 2-row grid of 6 equal 1:1 square cinematic panels separated by thin pure-white (#FFFFFF) 6px borders; "
                "RIGHT 16% of the entire 16:9 canvas is a COMPLETELY EMPTY pure solid white (#FFFFFF) blank margin for watermark isolation (NO art, NO text, NO borders in the right 16%).\n"
                f"STYLE: {STYLE_BASE}.\n"
                f"BEAT CONTINUITY ({b['beat_id']} | {b['camera_side']}): {b['static_set']}.\n"
                f"ON-STAGE CHARACTERS & WARDROBE: {('; '.join(b['chars']) if b['chars'] else 'NONE')}. {b['wardrobe']}.\n"
                f"EYELINE & 180-DEGREE RULE: {b['eyeline']}.\n"
                f"ABSENT GUARD: {absent_clause}\n"
                + "\n".join(panel_lines)
            )
            sheets.append({
                "sheet_id": sid,
                "beat_id": b['beat_id'],
                "camera_side": b['camera_side'],
                "chapter_id": chunk[0]['chapter_id'],
                "scene_ids": [x['scene_id'] for x in chunk],
                "scene_indices": [x['index'] for x in chunk],
                "real_panel_count": len(chunk),
                "prompt": prompt,
            })

    # === 7 AUTOMATED PRE-RENDER QA GATES ===
    print("=== RUNNING 7 AUTOMATED PRE-RENDER QA GATES (MTH #2) ===")
    ui_bad = [s['scene_id'] for s in scenes_out if re.search(r"[가-힣]|CHAPTERS|THE READING ROOM", s['text'])]
    assert len(ui_bad) == 0, f"Gate 1 FAILED: {ui_bad}"
    print(f"[PASS] Gate 1 (UI Cleanliness): 0 UI junk across {total} scenes")

    spoiler_bad = [b['beat_id'] for b in BEATS if ("guards" in b['absent'] and "three burly chainmail" in b['static_set'].lower())]
    assert len(spoiler_bad) == 0, f"Gate 2 FAILED: {spoiler_bad}"
    print(f"[PASS] Gate 2 (Static Set Spoiler-Free): 0 spoilers across {len(BEATS)} beats")

    leak_bad = []
    for s in scenes_out:
        al = s['single_beat_action'].lower()
        for ab in s['absent_guard']:
            if ab in ("knight", "guards", "castle", "tree house"):
                tok = ab.lower().rstrip('s')
                if re.search(rf"\b{re.escape(tok)}s?\b", al):
                    leak_bad.append((s['scene_id'], ab, s['single_beat_action']))
    assert len(leak_bad) == 0, f"Gate 3 FAILED: {leak_bad[:5]}"
    print(f"[PASS] Gate 3 (Absent Character Guard): 0 absent-entity leaks")

    ladder_bad = [sh['sheet_id'] for sh in sheets if "hanging from the window" in sh['prompt'].lower()]
    assert len(ladder_bad) == 0, f"Gate 4 FAILED: {ladder_bad}"
    print(f"[PASS] Gate 4 (Spatial Blueprint): 100% floor-opening ladder compliance")

    dup_shot = sum(1 for i in range(1, total) if scenes_out[i]['camera_angle'] == scenes_out[i - 1]['camera_angle'])
    dup_cat = sum(1 for i in range(1, total) if scenes_out[i]['camera_category'] == scenes_out[i - 1]['camera_category'])
    assert dup_shot == 0 and dup_cat == 0, f"Gate 5 FAILED: dup_shot={dup_shot}, dup_cat={dup_cat}"
    print(f"[PASS] Gate 5 (16-Shot Rhythm): 0 consecutive duplicate shots, 0 consecutive duplicate categories")

    mixed = [sh['sheet_id'] for sh in sheets if len({scenes_out[i - 1]['beat_id'] for i in sh['scene_indices']}) != 1]
    assert len(mixed) == 0, f"Gate 6 FAILED: {mixed}"
    print(f"[PASS] Gate 6 (Beat-Pure 3x2 Packing): {len(sheets)} sheets, 100% single-beat pure")

    assert len(shot_counts) == 16, f"Gate 7 FAILED: {len(shot_counts)}/16 shots"
    cat_counts = Counter(SHOTS[s['camera_angle']]['cat'] for s in scenes_out)
    print(f"[PASS] Gate 7 (16-Shot Balance): all 16/16 shots active | Categories: {dict(sorted(cat_counts.items()))}")

    with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
        json.dump({"version": "v2.0-mth02-beat-pure", "total_scenes": total, "total_beats": len(BEATS), "total_sheets": len(sheets), "scenes": scenes_out}, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, 'scene_sheets_3x2.json'), 'w', encoding='utf-8') as f:
        json.dump({"version": "v2.0-mth02-beat-pure", "total_sheets": len(sheets), "total_scenes": total, "sheets": sheets}, f, ensure_ascii=False, indent=2)
    with open(bundle_path, 'w', encoding='utf-8') as f:
        f.write('window.READER_DATA = ' + json.dumps(bundle, ensure_ascii=False) + ';\n')

    staged = os.path.join(ASIDE_SESSION, 'mth02_scenes_3x2.json')
    with open(staged, 'w', encoding='utf-8') as f:
        json.dump({"sheets": sheets}, f, ensure_ascii=False)
    print(f"\nALL 7 QA GATES PASSED! {total} scenes -> {len(sheets)} Beat-Pure 3x2 sheets staged to {staged}")


if __name__ == '__main__':
    build()
