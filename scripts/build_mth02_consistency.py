import json
import os

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mth02-knight-cinema-v2'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_SESSION = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-29_6jEHgJwbUgUyuFiP'

STYLE = (
    "Ultra-realistic 35mm Kodak live-action cinema production reference sheet, "
    "natural film grain, authentic skin and fabric textures, neutral studio lighting, "
    "strictly NO anime, NO cartoon, NO illustration, NO CGI look, NO text labels or watermarks in the art area"
)
MARGIN = (
    "CRITICAL LAYOUT: Left 84% of the 16:9 canvas holds the clean multi-panel reference sheet; "
    "Right 16% of the entire 16:9 canvas is a COMPLETELY EMPTY pure solid white (#FFFFFF) blank margin for watermark isolation (ZERO art, ZERO borders, ZERO text in the right 16%)."
)

CHARACTERS = [
    {
        "id": "c01_jack",
        "name": "Jack (잭)",
        "role": "8세 주인공 · 안경 · 새벽 스웨트셔츠 · 손전등",
        "height_cm": 128,
        "wardrobe_note": "Ch.1 잠옷 → 새벽 외출복(버건디 스웨트셔츠+청바지+운동화+갈색 백팩+은색 손전등) → Ch.8~10 해자 젖은 복장",
        "image": "assets/characters/c01_jack.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Character turnaround reference sheet of Jack, an 8-year-old American boy with messy dark-brown hair, "
            "curious hazel eyes behind round tortoiseshell glasses, wearing a warm burgundy-red cotton crewneck sweatshirt, dark-blue jeans, "
            "sneakers, worn brown leather backpack, and holding a small silver metal flashlight. Front view, 3/4 view, side profile, and close-up face portrait. Pure neutral light-grey studio backdrop."
        ),
    },
    {
        "id": "c02_annie",
        "name": "Annie (애니)",
        "role": "7세 여동생 · 양갈래 · 새벽 스웨트셔츠 · 손전등",
        "height_cm": 120,
        "wardrobe_note": "포레스트 틸 스웨트셔츠 + 청바지 + 운동화 + 허리 벨트에 건 은색 손전등 → Ch.8~10 해자 젖은 복장",
        "image": "assets/characters/c02_annie.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Character turnaround reference sheet of Annie, a 7-year-old American girl with bright blonde hair tied in twin pigtails, "
            "bold adventurous smile, wearing a warm forest-teal cotton crewneck sweatshirt, dark-blue jeans, comfortable sneakers, and a shiny silver metal flashlight clipped to her belt. "
            "Front view, 3/4 view, side profile, and close-up face portrait. Pure neutral light-grey studio backdrop."
        ),
    },
    {
        "id": "c03_black_knight",
        "name": "The Mysterious Knight & Black Warhorse (검은 말의 기사)",
        "role": "달빛 속 성 밖으로 잭과 애니를 구출하는 신비로운 중세 기사",
        "height_cm": 188,
        "wardrobe_note": "14세기 중세 판금 갑옷, 얼굴을 완전히 가린 닫힌 강철 바이저 투구, 거대한 검은 군마",
        "image": "assets/characters/c03_black_knight.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Historical 14th-century medieval live-action cinema reference sheet of a noble silent armored knight "
            "in gleaming dark-burnished full steel plate armor with a closed pointed bascinet helmet visor completely hiding his face, "
            "dark wool surcoat, broadsword at waist, shown both standing (front & side profile) AND mounted majestically atop a massive glossy black medieval warhorse with dark leather tack. Neutral studio backdrop."
        ),
    },
    {
        "id": "c04_castle_guards",
        "name": "Medieval Castle Guards (중세 성 경비병 3인)",
        "role": "Ch.5~6 무기고·지하 감옥의 중세 경비병",
        "height_cm": 178,
        "wardrobe_note": "14세기 사슬 갑옷(체인메일), 철제 케틀 헬멧, 거친 양모 튜닉, 창·횃불",
        "image": "assets/characters/c04_castle_guards.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Historical 14th-century English medieval live-action cinema costume reference sheet of three burly castle guards "
            "wearing authentic riveted chainmail hauberks under rough dark-wool surcoats, iron kettle helmets, heavy leather belts, worn boots, holding wooden-shafted iron spears and flickering torches. "
            "Front, 3/4 view, and intense close-up portrait. Neutral studio backdrop."
        ),
    },
    {
        "id": "c05_castle_feast_cast",
        "name": "Medieval Pie Servant & Feast Nobles (파이 하인 · 연회 귀족)",
        "role": "Ch.4 대연회장과 부엌 통로의 중세 인물들",
        "height_cm": 172,
        "wardrobe_note": "중세 아마포 앞치마·모자·거대한 파이 쟁반 하인, 14세기 벨벳·양모 연회 귀족 복식",
        "image": "assets/characters/c05_castle_feast_cast.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Historical 14th-century medieval English castle cast reference sheet: "
            "Left panels: medieval kitchen servant in rough linen tunic and apron balancing a huge wooden tray piled high with golden-crusted meat pies; "
            "Right panels: authentic medieval nobleman and noblewoman in richly woven wool tunics, velvet cloak, and linen headdress for a castle banquet hall. Neutral studio backdrop."
        ),
    },
    {
        "id": "c06_moat_creatures",
        "name": "Moat Crocodile, Castle Hawk & Hounds (해자 악어 · 매 · 사냥개)",
        "role": "Ch.3·Ch.8 중세 성 매 사육장·연회장 사냥개·해자 속 미지의 생물",
        "height_cm": 60,
        "wardrobe_note": "어두운 해자 물속 악어 눈·등줄기, 중세 가죽 두건 매, 연회장 대형 사냥개",
        "image": "assets/characters/c06_moat_creatures.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Live-action cinema wildlife reference sheet (3 panels on left 84%): "
            "Top-Left: Dark scaly crocodile eyes and ridged snout silently breaking the surface of misty black moat water at night; "
            "Top-Right: Regal medieval peregrine falcon/hawk perched on a wooden falconry stand inside a stone hawk house; "
            "Bottom: Large shaggy medieval Irish wolfhound resting on stone castle flagstones. Neutral natural lighting."
        ),
    },
]

LINEUPS = [
    {
        "id": "lineup_mth02_cast",
        "name": "MTH 02 전 등장인물 상대 신장 비교 라인업 (cm)",
        "image": "assets/lineups/lineup_mth02_cast.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. Full-body side-by-side live-action cast height comparison lineup standing straight on a neutral light-grey studio floor from tallest on left to shortest on right: "
            "(1) Armored Medieval Knight (188cm in full gleaming dark steel plate armor with closed visor hiding face), "
            "(2) Medieval Castle Guard (178cm in chainmail hauberk, iron kettle helmet, wool surcoat, holding spear), "
            "(3) Medieval Kitchen Servant (172cm in rough linen tunic and apron), "
            "(4) Jack (128cm 8-year-old boy with round glasses, burgundy sweatshirt, dark jeans, sneakers, brown backpack), "
            "(5) Annie (120cm 7-year-old girl with blonde twin pigtails, forest-teal sweatshirt, jeans, sneakers, silver flashlight on belt). Accurate real-world human scale."
        ),
    }
]

BACKGROUNDS = [
    {
        "id": "bg01_dawn_bedroom_woods",
        "name": "새벽 프로그 크릭 침실 · 어두운 숲 · 나무집 내부",
        "role": "Ch.1 · Ch.2 · Ch.10 (새벽 침실 · 손전등 숲 · 바닥 해치 나무집)",
        "image": "assets/backgrounds/bg01_dawn_bedroom_woods.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel environment reference sheet (2x2 grid on left 84%): "
            "Top-Left: Dim pre-dawn suburban boy's bedroom lit by a warm bedside lamp showing a gold 'M' medallion and blue leather bookmark on the desk; "
            "Top-Right: Pitch-dark pre-dawn Frog Creek oak woods pierced by a bright narrow silver flashlight beam illuminating wet tree trunks; "
            "Bottom-Left: Tallest ancient oak tree at breaking blue dawn with the rustic wooden Magic Tree House perched high and rope ladder hanging strictly from its underside floor opening; "
            "Bottom-Right: Rustic wooden Magic Tree House interior with ONE open square side window, ONE square wooden FLOOR OPENING (trapdoor) for the rope ladder, and castle book with blue leather bookmark. EMPTY of people."
        ),
    },
    {
        "id": "bg02_castle_fog_bridge",
        "name": "안개 속 14세기 중세 성 · 도개교 · 해자 · 풍차",
        "role": "Ch.2 · Ch.3 · Ch.4 (안개 낀 중세 성 외관 · 도개교)",
        "image": "assets/backgrounds/bg02_castle_fog_bridge.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel historical 14th-century medieval castle exterior reference sheet (2x2 grid on left 84%): "
            "Top-Left: Towering grey-stone medieval castle with crenellated battlements and flickering torchlit watchtowers looming dramatically out of thick silver night fog; "
            "Top-Right: Heavy timber-and-iron drawbridge spanning across a dark misty water-filled castle moat toward the torchlit stone gatehouse; "
            "Bottom-Left: Fog-shrouded stone hawk house and wooden medieval windmill on a grassy hill beside the castle; "
            "Bottom-Right: Torchlit cobbled medieval castle courtyard gateway under swirling blue-grey night mist. EMPTY of people."
        ),
    },
    {
        "id": "bg03_great_hall_feast",
        "name": "성 대연회장 (Great Hall) & 횃불 복도",
        "role": "Ch.4 · Ch.5 (거대한 중세 연회장 · 횃불 · 깃발)",
        "image": "assets/backgrounds/bg03_great_hall_feast.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel historical 14th-century medieval castle Great Hall interior reference sheet (2x2 grid on left 84%): "
            "Top-Left: Cavernous timber-beamed stone Great Hall lit by roaring hearth fires and dozens of iron wall torches, colorful heraldic tapestries hanging from stone walls; "
            "Top-Right: Long heavy oak banquet tables laden with pewter trenchers, goblets, roasted feasts, and meat pies; "
            "Bottom-Left: Shadowed arched stone corridor just outside the Great Hall lit by flickering resin torches; "
            "Bottom-Right: Close architectural detail of ancient stone archways, iron torch sconces, and rush-strewn flagstone floor. EMPTY of people."
        ),
    },
    {
        "id": "bg04_armory_room",
        "name": "어둡고 차가운 중세 무기고 (Armory)",
        "role": "Ch.5 (갑옷 · 투구 · 검 · 방패 창고)",
        "image": "assets/backgrounds/bg04_armory_room.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel historical 14th-century medieval castle Armory interior reference sheet (2x2 grid on left 84%): "
            "Top-Left: Dark cold stone castle armory room illuminated by a single narrow flashlight beam revealing tall wooden racks of steel plate armor and shields; "
            "Top-Right: Heavy wooden shelf lined with weighty 14th-century steel bascinet helmets with hinged visors; "
            "Bottom-Left: Racks of medieval broadswords, iron halberds, crossbows, and chainmail shirts against rough limestone walls; "
            "Bottom-Right: Heavy iron-banded wooden armory door with shadowy corridor beyond. EMPTY of people."
        ),
    },
    {
        "id": "bg05_dungeon_storeroom",
        "name": "습기 찬 지하 감옥 & 비밀 문 저장실 (Dungeon / Storeroom)",
        "role": "Ch.6 · Ch.7 (물방울 떨어지는 감옥 · 바닥 비밀 트랩도어)",
        "image": "assets/backgrounds/bg05_dungeon_storeroom.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel historical medieval castle dungeon & storeroom reference sheet (2x2 grid on left 84%): "
            "Top-Left: Cold clammy stone subterranean dungeon chamber with water dripping from damp stone ceiling into dark floor puddles; "
            "Top-Right: Heavy iron-studded oak dungeon door with rusted iron bars and torchlit corridor outside; "
            "Bottom-Left: Dusty stone medieval storeroom stacked with wooden wine barrels, grain sacks, and crates lit by a single flashlight beam; "
            "Bottom-Right: Close-up of a hidden wooden trapdoor with a heavy rusted iron ring set flush into the dark stone floor. EMPTY of people."
        ),
    },
    {
        "id": "bg06_secret_passage_moat",
        "name": "비밀 지하 통로 & 해자 위 절벽 (Secret Passage & Precipice)",
        "role": "Ch.7 · Ch.8 (좁은 돌 터널 · 작은 사다리 · 검은 해자 절벽)",
        "image": "assets/backgrounds/bg06_secret_passage_moat.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel medieval secret passage & moat precipice reference sheet (2x2 grid on left 84%): "
            "Top-Left: Steep small wooden ladder descending through an open square stone trapdoor into a dark narrow secret passage; "
            "Top-Right: Claustrophobic rough-hewn damp stone secret tunnel barely wide enough for two children, lit only by a narrow silver flashlight beam; "
            "Bottom-Left: Narrow arched stone exit opening onto a sheer rocky precipice jutting directly above pitch-black misty castle moat water; "
            "Bottom-Right: Low waterline view of dark swirling black castle moat water reflecting silver moonlight against mossy castle foundations. EMPTY of people."
        ),
    },
    {
        "id": "bg07_moonlit_moat_hill",
        "name": "보름달 뜬 해자 둑길 & 안개 속 언덕 성",
        "role": "Ch.8 · Ch.9 (보름달 · 안개 낀 해자 둑 · 언덕 위 성 · 참나무 숲)",
        "image": "assets/backgrounds/bg07_moonlit_moat_hill.jpg",
        "prompt": (
            f"{MARGIN} {STYLE}. 4-panel dramatic moonlit medieval countryside reference sheet (2x2 grid on left 84%): "
            "Top-Left: Full silver moon breaking through swirling black night clouds casting a bright silver pool of light across wet grass along the dark castle moat embankment; "
            "Top-Right: Towering medieval stone castle silhouetted dramatically on a mist-wrapped hill under the full moon; "
            "Bottom-Left: Misty dark medieval oak grove edge with the rustic wooden Magic Tree House hidden high in the moonlit branches (rope ladder from underside floor opening); "
            "Bottom-Right: Thick swirling black night mist swallowing the grassy hillside as clouds cover the moon. EMPTY of people."
        ),
    },
]


def main():
    with open(os.path.join(DATA_DIR, "characters.json"), "w", encoding="utf-8") as f:
        json.dump({"book": "MTH #2: The Knight at Dawn", "characters": CHARACTERS, "lineups": LINEUPS}, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, "backgrounds.json"), "w", encoding="utf-8") as f:
        json.dump({"book": "MTH #2: The Knight at Dawn", "backgrounds": BACKGROUNDS}, f, ensure_ascii=False, indent=2)

    bundle = {
        "title": "MTH #2: The Knight at Dawn — Independent Character & Background Consistency Bible",
        "subtitle": "완전 독립 신규 제작 14종 (캐릭터 6종 · 상대 신장 라인업 1종 · 핵심 배경 7종) · v2.0 35mm 실사 영화 고정",
        "characters": CHARACTERS,
        "lineups": LINEUPS,
        "backgrounds": BACKGROUNDS,
    }
    with open(os.path.join(DATA_DIR, "consistency_bundle.js"), "w", encoding="utf-8") as f:
        f.write("window.CONSISTENCY_DATA = " + json.dumps(bundle, ensure_ascii=False) + ";\n")

    all_sheets = (
        [{"sheet_id": c["id"], "out_rel": c["image"], "prompt": c["prompt"]} for c in CHARACTERS]
        + [{"sheet_id": l["id"], "out_rel": l["image"], "prompt": l["prompt"]} for l in LINEUPS]
        + [{"sheet_id": b["id"], "out_rel": b["image"], "prompt": b["prompt"]} for b in BACKGROUNDS]
    )
    os.makedirs(ASIDE_SESSION, exist_ok=True)
    staged = os.path.join(ASIDE_SESSION, "mth02_consistency_sheets.json")
    with open(staged, "w", encoding="utf-8") as f:
        json.dump({"sheets": all_sheets}, f, ensure_ascii=False, indent=2)
    print(f"Built MTH 02 consistency master: {len(all_sheets)} sheets staged to {staged}")


if __name__ == "__main__":
    main()
