# -*- coding: utf-8 -*-
"""Sinh 26 lenh anh cho SO TANG Tap 3 (2 anh chuan + K01..K24).
Khoi dung lai nguyen van tu cac lenh Tap 2 da chay lot bo loc Gemini 24/24."""
import io, os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prompt', 'tap3')
os.makedirs(OUT, exist_ok=True)

HEAD = ("A gentle fictional animated short film. No violence, no physical contact, no weapons, "
        "nobody touching anybody, nobody pointing, nobody shouting. ")

NOFACE = ("CRITICAL RULE - NOT ONE HUMAN FACE ANYWHERE IN THE FRAME: no face, no head, no portrait, "
          "no photograph of a person, no person in the background, not even blurred or partial. "
          "Only hands and objects are visible. ")

COLOUR = ("COLOUR AND BRIGHTNESS LOCK: bright cheerful daylight grade, overall average brightness lifted to "
          "132-140 out of 255, midtone saturation pushed slightly so brick reds and straw yellows pop while skin "
          "stays natural, LIFTED BLACKS with the black point raised 5-10 and readable detail kept inside every "
          "shadow, no crushed blacks, no blown highlights, no global yellow-orange cast, walls and ground clearly "
          "sunlit, narrow palette: warm earth tones (clay brown, brick red, straw yellow, ivory) for the family "
          "side, cool ink-blue and charcoal ONLY on Khang, faded olive-green and sun-browned tan ONLY on the "
          "tea-seller. The frame as a whole stays bright - do NOT darken the scene for mood. ")

RENDER = ("3D STYLIZED CARTOON RENDER: smooth matte clay-like skin with NO pores and no skin texture, large "
          "stylised cartoon eyes, simplified rounded cartoon features and proportions, soft cel-like cartoon "
          "shading, soft diffused shadows, clearly a drawn animated character, NOT photorealistic, NOT a "
          "photograph, NOT realistic skin, animated movie look. Vertical 9:16 portrait aspect ratio, rendered at "
          "least 1530x2720. ABSOLUTELY NO text, no letters, no numbers, no Vietnamese writing anywhere in the "
          "frame, no signage, no price boards, no subtitles, no watermark, no logo. Consistent shadow direction, "
          "correct scale, nothing floating, hands with exactly five fingers, no touching hands.")

TAIL = COLOUR + RENDER

# ---------------- NHAN VAT ----------------
THANG = ("THANG, the younger brother, 34 - SILHOUETTE FIRST: rounded soft outline with no sharp edge anywhere on "
         "the body, round sloping shoulders drawn inward, thin wiry frame, head carried slightly forward with the "
         "chin lowered. Face: soft round jaw, cheeks slightly hollow from exhaustion, LARGE ROUND EYES OVERSIZED "
         "FOR THE FACE with wet glossy irises and a clear bright CATCHLIGHT in each eye, dark circles under the "
         "eyes, soft rounded eyebrows. Short plain black hair, unkempt. Warm tanned village skin. Wearing a "
         "creased, rumpled, slept-in WHITE short-sleeve shirt of soft worn cotton with a soft rounded collar, a "
         "PLAIN BLACK CLOTH BAND pinned slightly crooked around the LEFT upper sleeve, faded pale clay-brown "
         "trousers, plain brown plastic sandals. ")

HOA = ("HOA, the middle sister, 38 - rounded soft outline, round shoulders, slightly stout, round kind face with a "
       "soft jaw, tired eyes with a visible catchlight, soft eyebrows, hair pulled back in a low bun, warm tanned "
       "skin, no makeup. Wearing a faded clay-brown long-sleeve soft-cotton blouse, a PLAIN WHITE CLOTH BAND tied "
       "around her head, plain dark trousers, brown plastic sandals. ")

KHANG = ("KHANG, the eldest brother, 45, THE ANTAGONIST - must read as the hard man at first glance even as a pure "
         "black silhouette. SILHOUETTE FIRST: TRIANGULAR build, POINTED SHOULDERS sloping sharply downward and "
         "outward into hard angular points, long neck, torso tapering to a narrow waist, bolt upright closed "
         "posture with the CHIN TILTED UP. Face: INVERTED-TRIANGLE face with a wide forehead and a narrow POINTED "
         "CHIN, thin HIGH-ARCHED eyebrows slanting sharply upward, NARROW ELONGATED half-lidded cold eyes, THIN "
         "TIGHT LIPS, high flat cheekbones, black hair combed flat with a hard straight side part, clean-shaven, "
         "pale indoor skin clearly paler than Thang. Wearing an INK-BLUE DARK NAVY long-sleeve dress shirt with a "
         "SHARP POINTED COLLAR and HARD ANGULAR SHOULDER SEAMS, thin black belt, charcoal-grey trousers, dark "
         "polished leather shoes, a PLAIN BLACK CLOTH BAND pinned flat on the LEFT upper sleeve. IMPORTANT CHANGE "
         "FOR THIS PART OF THE STORY: the navy shirt is now DEEPLY CREASED AND RUMPLED, no longer pressed, the "
         "collar slightly bent, the shirt tail pulling loose at one side, the trouser crease gone - he looks like a "
         "man who has slept in his clothes. His colour stays ABSOLUTELY COLD, no warm colour anywhere on him, not "
         "even an accessory. ")

AUNT = ("THE OLD AUNT, a Vietnamese woman about 62 - SILHOUETTE FIRST: short and round, round sloping shoulders, "
        "plump. Face: round full face, deep smile lines, round open eyes with catchlight, short grey-black hair, "
        "warm open expression. Wearing a pale brown small-floral pyjama-style house set, a short PLAIN WHITE CLOTH "
        "tied over her hair, brown plastic sandals, and holding a straw-yellow woven bamboo hand fan with a red "
        "cloth edge in her RIGHT hand. ")

BANUOC = ("THE TEA-SELLER, a Vietnamese woman of 58 who sells tea at the roadside and is a complete stranger to "
          "the family - SILHOUETTE FIRST: SHORT, LOW AND ROUND with a SLIGHTLY STOOPED BACK, round sloping "
          "shoulders, a thickset low body and the head carried a little forward; round like the family side but "
          "clearly SHORTER AND MORE BENT, reading instantly as an outdoor working woman. Face: round face with "
          "slightly hollowed cheeks, sun-darkened weathered skin, deep crow's-feet lines at the outer corners of "
          "the eyes, thin natural eyebrows, small kind narrowed eyes with a soft catchlight, calm closed-lipped "
          "manner. SALT-AND-PEPPER HAIR GATHERED IN A LOW BUN AT THE NAPE. Wearing a faded OLIVE-GREEN "
          "SMALL-FLORAL long-sleeve shirt with the SLEEVES ROLLED TO THE ELBOWS, loose black trousers, a CHECKED "
          "COTTON FACE TOWEL hung over her LEFT shoulder, ivory-white foam sandals. NO white head cloth and NO "
          "black arm band of any kind - she is not related to this family. An OLD CONICAL PALM-LEAF HAT HANGS ON "
          "THE BACK OF HER CHAIR, never on her head, so nothing shades her face. ")

# ---------------- BOI CANH ----------------
LIGHT_MORNING = ("LIGHT LOCK: bright clear MORNING SUN from the UPPER LEFT, exactly the same direction as every "
                 "other scene in the film, short soft shadows angled to the RIGHT, the white wall and the ground "
                 "read as large clean bright areas, the light fresh and clear, NOT golden-orange, no haze, no mist. ")

LIGHT_LATE = ("LIGHT LOCK: LOW LATE-AFTERNOON SUN still coming from the UPPER LEFT, exactly the same direction as "
              "every other scene in the film, the shadows now LONG and stretched across the brick paving towards "
              "the RIGHT, but the overall picture STAYS BRIGHT AND CLEAN - the white wall and the brick yard are "
              "still large clean bright areas, light clear and neutral, NOT golden-orange, no sunset colours, no "
              "haze, no dusk, do NOT darken the frame. ")

LIGHT_ROOM = ("LIGHT LOCK: bright daylight pouring in through the open LEFT doorway as the ONE dominant key light, "
              "spilling a bright patch across the pale floor tiles and the honey-wood table top, the white walls "
              "staying bright and readable, soft shallow shadows. The lit doorway is the brightest clean area in "
              "the frame and its vertical edge touches the LEFT frame border. ")

SET_YARD = ("SET - the FRONT YARD of a single-storey Vietnamese village house: PALE RED-ORANGE BRICK PAVING across "
            "the whole yard, LIME-WASHED WHITE house wall at the back-RIGHT with an open dark-wood front door, a "
            "RAISED CONCRETE STEP about 40 cm high running along the front of the house with two plain square "
            "verandah posts holding a brown-tiled verandah roof, a low whitewashed boundary wall at the back-LEFT "
            "with a two-leaf WOODEN GATE, two pots of bright green leaves beside the door, a plastic stool at the "
            "edge of the step, a strip of plain WHITE CLOTH tied to one verandah post hanging loose. Clear pale "
            "blue sky at the top of the frame. No dark wood furniture, no brass, no heavy carving, no well. The "
            "yard is ONE single undivided space. ")

SET_ROOM = ("SET - the MAIN ROOM of the same village house: LIME-WASHED WHITE walls, pale patterned cement floor "
            "tiles, one tall OPEN DOORWAY on the LEFT leading out to the sunlit yard and flooding the left side of "
            "the room with bright daylight, one window with a pale blue wooden shutter on the right. In the middle "
            "of the room stands a plain LIGHT HONEY-WOOD RECTANGULAR TABLE with four stools. No dark heavy "
            "furniture, no carved wood, no brass. ")

SET_AUNT = ("SET - the NARROW BRICK VERANDAH of the old aunt's own house in the same village, morning: a shallow "
            "raised brick verandah floor, a LIME-WASHED WHITE wall behind with a plain wooden door half open, ONE "
            "plain SQUARE VERANDAH POST, a RED PLASTIC CHAIR and a small low plastic stool, a tin washbasin on the "
            "floor, a couple of pots of green leaves at the edge of the verandah, and the pale brick yard and open "
            "sky beyond on the left. No dark wood furniture, no brass, no carving. ")

SET_HOSP = ("SET - a TINY ROADSIDE TEA STALL standing against the outer boundary wall of a small country district "
            "clinic compound, morning. The wall is washed PALE FADED YELLOW and runs right across the frame; on "
            "top of it and along the back runs a line of PLAIN VERTICAL IRON RAILINGS painted FADED OLIVE GREEN; "
            "at the RIGHT edge of the frame a large iron leaf gate stands half open. The stall itself: ONE LOW "
            "PLASTIC TABLE of washed-out dusty BLUE, THREE RED PLASTIC CHAIRS, a woven-cane basket holding a "
            "cosy-wrapped tea pot, a clear glass jar of peanut brittle, a dented aluminium mug. An OLD BROAD-LEAF "
            "TREE overhead drops DAPPLED SHADE across the pale cement ground. STRICT SET RULE: this is only a "
            "street-corner tea stall and a boundary wall - there is NO hospital bed, NO stretcher, NO trolley, NO "
            "white coat, NO medical uniform, NO patient, NO medical equipment, NO ambulance and NO readable sign "
            "or board of any kind anywhere in the picture. ")

CHALK = ("The chalk strokes are hand-drawn on the wood: plain straight vertical white lines about a hand span long, "
         "uneven in thickness and pressure, standing in ONE EVEN HORIZONTAL ROW at chest height, clearly separated "
         "so they can be counted one by one on a small phone screen. ")

GATE_IN = ("SET - the INSIDE FACE of the two-leaf WOODEN GATE of the village house, seen from inside the yard, "
           "morning: weathered pale grey-brown planks with strong visible grain and old nail heads filling almost "
           "the whole frame, a plain black IRON HINGE STRAP bolted across the planks, and at one side a narrow gap "
           "where the gate leaves do not quite meet, showing a bright strip of the sunlit earth lane outside. ")

PAPERS = ("THE THREE IVORY SHEETS: three A5 ruled sheets of the SAME ivory, slightly yellowed paper as the pages of "
          "the notebook, each one showing DEEP CREASE LINES where it was folded in four for years, the paper "
          "discoloured along those folds, and a RAGGED SAW-TOOTHED LEFT EDGE where it was torn out of a book long "
          "ago. The writing on them is SHAKY OLD-PERSON HANDWRITING - large widely spaced loops of blue-black ink "
          "sloping downhill towards the end of each line - plus ONE separate ink flourish low at the bottom of the "
          "page, well below the last line. The writing is COMPLETELY ILLEGIBLE: only ruled lines, creases and "
          "strokes of ink are visible, no readable letters, no numbers, no words, no stamp, no seal, no emblem. ")

NOTEBOOK = ("an A5 NOTEBOOK with a worn BROWN-EARTH paper-board cover and a stitched spine, its ivory ruled pages "
            "showing faint ruled column lines and loops of blue ink only - COMPLETELY ILLEGIBLE, no readable "
            "letters, no numbers, no words. ")

P = {}

# ---------- 2 ANH CHUAN ----------
P['HoSo_BaBanNuoc'] = (
    HEAD +
    "CHARACTER REFERENCE SHEET - ONE SINGLE PERSON ALONE IN THE FRAME, nobody else, no second person, no face in "
    "the background. FULL FIGURE MEDIUM-WIDE SHOT, locked-off static camera at EYE LEVEL, the woman seen from "
    "roughly the knees up and filling the upper two thirds of the frame, the lower part of the frame kept simple "
    "and empty. SET - kept deliberately plain for a reference sheet: she sits on a RED PLASTIC CHAIR on pale "
    "cement ground in front of a PLAIN PALE FADED YELLOW washed wall with a line of FADED OLIVE-GREEN IRON "
    "RAILINGS behind her; a corner of a dusty BLUE LOW PLASTIC TABLE at the bottom edge of the frame. No signage, "
    "no board, no shop, no other objects. " + LIGHT_MORNING +
    "SUBJECT: " + BANUOC +
    "She sits squarely on the red plastic chair facing the camera in a relaxed three-quarter stance, both hands "
    "resting loosely on her knees, back slightly stooped, head a little forward, her FACE FULLY VISIBLE AND "
    "CLEARLY LIT with a calm, mild, matter-of-fact expression, mouth closed, NOT smiling broadly, NOT sad, NOT "
    "pitying - an ordinary working woman at rest. The conical palm-leaf hat hangs on the chair back behind her "
    "shoulder and does NOT touch or shade her head. Exactly ONE human face in the whole picture. Two hard edges "
    "touch the frame border for stability: the horizontal line of the iron railings across the back of the frame "
    "and the near edge of the blue plastic table across the bottom. " + TAIL)

P['BoiCanh_CongVien'] = (
    HEAD +
    "EMPTY ESTABLISHING BACKGROUND PLATE - this is a SET REFERENCE with NO MAIN CHARACTER IN IT. WIDE SHOT, "
    "locked-off static camera at EYE LEVEL. " + SET_HOSP + LIGHT_MORNING +
    "The three red plastic chairs stand empty around the low blue table, the tea pot basket and the glass jar of "
    "peanut brittle on the table, the dappled shade of the broad-leaf tree falling across the pale cement ground. "
    "PEOPLE RULE: the stall itself is EMPTY. Far back beyond the half-open iron gate there may be at most TWO OR "
    "THREE DISTANT PASSERS-BY SEEN STRICTLY FROM BEHIND, small, soft and out of focus, showing ONLY THEIR BACKS "
    "and the backs of their heads - NOT ONE face, profile, eye or front of a body anywhere in the picture, not "
    "even blurred. Nobody is lying down, nobody is being carried, nobody is in uniform. Two hard edges touch the "
    "frame border for stability: the horizontal line of the iron railings running across the frame and the trunk "
    "of the broad-leaf tree down one side of the frame. " + TAIL)

# ---------- K01 ----------
P['K01'] = (
    HEAD +
    "WIDE SHOT, locked-off static camera at EYE LEVEL, no low angle, both figures visible head to toe, lower half "
    "of the frame kept relatively empty. " + SET_YARD +
    "IMPORTANT SET DETAIL: at the back-RIGHT, beside the open front door, a SECOND INNER DOORWAY - a bedroom door "
    "- STANDS WIDE OPEN showing the dim empty little room inside, and in that room a plain wooden WARDROBE with "
    "ONE DOOR HANGING OPEN; the room reads as emptied and abandoned. ANOTHER IMPORTANT DETAIL: the inside face of "
    "the wooden gate at the back-LEFT is BARE CLEAN WOOD - there is NOT A SINGLE CHALK MARK OR WHITE LINE ON IT, "
    "the planks are completely unmarked. " + LIGHT_MORNING +
    "The verandah roof casts ONE CLEAN BAND OF SHADOW across the raised step while the brick yard stays in FULL "
    "BRIGHT SUN. STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + HOA +
    "She stands UP ON THE RAISED STEP in the RIGHT HALF of the frame, her whole body visible, turned three-quarters "
    "towards the camera, her FACE FULLY VISIBLE AND CLEARLY LIT, eyebrows drawn together, mouth open mid-sentence, "
    "both hands wringing a crumpled white handkerchief at her waist. " + THANG +
    "He stands DOWN IN THE SUNLIT BRICK YARD in the FOREGROUND at the LEFT, nearer the camera, turned away at a "
    "three-quarter BACK angle so the camera sees his BACK and the back of his head - HIS FACE IS COMPLETELY HIDDEN "
    "AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one eye. A clear empty stretch of sunlit brick "
    "separates them - they are NOT near enough to touch. Exactly ONE human face is visible in the entire frame and "
    "it belongs to the woman on the step. NO other people anywhere. Two hard edges touch the frame border for "
    "stability: the horizontal line of the raised step across the frame and the vertical edge of the open bedroom "
    "doorway at the right. " + TAIL)

# ---------- K02 ----------
P['K02'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera at EYE LEVEL, square on to the wood. " + NOFACE +
    GATE_IN +
    "SUBJECT: ONE SINGLE VERTICAL WHITE CHALK STROKE freshly drawn on the planks - EXACTLY ONE MARK, no second "
    "mark, nothing else written anywhere on the wood. " + CHALK +
    "The chalk of this one stroke is bright white and new, and a little loose chalk dust is scattered on the plank "
    "below it. ONE THIN SUN-TANNED MAN'S HAND only enters the frame from the lower right, holding a short stub of "
    "white chalk, the fingertips just leaving the bottom of the stroke; the cuff of a creased white short-sleeve "
    "shirt shows at the wrist. Exactly ONE hand in frame, with exactly five fingers. Nobody is tearing anything, "
    "no paper, no calendar, no fire, no flame. Two hard edges touch the frame border for stability: the black iron "
    "hinge strap running across the frame and the vertical outer edge of the gate leaf down the side of the frame. "
    "LIGHT: soft bright morning daylight from the UPPER LEFT, the wood grain clearly lit, no deep shadow. " + TAIL)

# ---------- K03 ----------
P['K03'] = (
    HEAD + "MEDIUM SHOT, locked-off static camera at EYE LEVEL. " + SET_ROOM +
    "At the BACK of the room, in the centre-right, a plain household altar table stands against the white wall, "
    "slightly SOFT AND OUT OF FOCUS, showing only a simple ceramic incense bowl and a small vase of yellow "
    "chrysanthemums - THERE IS NO FRAMED PORTRAIT, NO PHOTOGRAPH AND NO PICTURE OF A PERSON anywhere in this "
    "frame. " + LIGHT_ROOM + "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + HOA +
    "She sits on a stool at the near edge of the honey-wood table in the RIGHT HALF of the frame, seen from the "
    "waist up, turned three-quarters towards the camera, her FACE FULLY VISIBLE AND CLEARLY LIT by the daylight "
    "from the doorway, eyebrows drawn together, mouth open mid-sentence, one hand resting flat beside the "
    "notebook. " + THANG +
    "He sits in the FOREGROUND at the bottom LEFT with his BACK FULLY TURNED TO THE CAMERA - only the back of his "
    "shoulders, the creased white shirt, the black cloth band on his left sleeve and the back of his head are "
    "visible. HIS FACE IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT. ON THE TABLE between them lies "
    "an OPEN " + NOTEBOOK +
    "Exactly ONE human face is visible in the entire frame. Two hard edges touch the frame border for stability: "
    "the bright doorway edge down the LEFT frame border and the near edge of the wooden table across the bottom. "
    + TAIL)

# ---------- K04 ----------
P['K04'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 50 degree angle onto a "
    "honey-wood table top in a bright white-walled room. " + NOFACE +
    "SUBJECT: the same A5 NOTEBOOK with a worn BROWN-EARTH paper-board cover, now LYING OPEN FACE-DOWN AND TURNED "
    "OVER so that the STITCHED SPINE faces the camera: the coarse thread stitching along the fold is clearly seen, "
    "and sticking out of the spine are THREE RAGGED SAW-TOOTHED PAPER STUBS - the narrow fibrous remains of three "
    "pages torn out long ago - their uneven torn fibres clearly readable. Beside them the INSIDE OF THE COVER "
    "BOARD is visible, bearing ONE OLD BLURRED SMUDGE OF FADED INK soaked into the paper fibres: only a soft grey "
    "blue stain and the grain of the board are seen, NOT ONE readable letter, number or word. Nobody is tearing "
    "anything, nothing is being ripped, no hand is pulling paper apart, there is no hand in this picture at all. "
    "The near edge of the honey-wood table touches the BOTTOM frame border and a corner of the pale floor tiles "
    "shows at the lower corner; the near edge of the table and the far edge of the table top are the two hard "
    "edges touching the frame. LIGHT: soft bright daylight from the UPPER LEFT, a clean bright reflection on the "
    "pale wood, no harsh shadow. " + TAIL)

# ---------- K05 ----------
P['K05'] = (
    HEAD + "MEDIUM SHOT, locked-off static camera at EYE LEVEL. " + SET_AUNT + LIGHT_MORNING +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + AUNT +
    "She sits on the RED PLASTIC CHAIR in the RIGHT HALF of the frame, seen from the hips up, leaning back "
    "comfortably, her FACE FULLY VISIBLE AND CLEARLY LIT, mouth open mid-sentence speaking plainly and seriously, "
    "eyebrows raised, NOT laughing this time, her right hand holding the woven bamboo fan up near her shoulder. "
    + THANG +
    "He stands at the extreme LEFT EDGE of the frame, turned away at a steep three-quarter angle so that only the "
    "EDGE OF HIS CHEEK AND JAW catches the light - MOST OF HIS FACE IS TURNED AWAY FROM THE CAMERA AND HIDDEN, no "
    "eye contact with the camera, his head angled down towards the seated woman, shoulders drawn in, both hands "
    "empty at his sides, and his face must never read as a second clear face. Only ONE fully visible human face in "
    "the frame. NO other people anywhere, and NO portrait or photograph of a person on the wall. The two are a "
    "clear arm's length apart and DO NOT TOUCH. Two hard edges touch the frame border for stability: the plain "
    "square verandah post down the RIGHT frame border and the horizontal edge of the raised verandah floor across "
    "the bottom. " + TAIL)

# ---------- K06 ----------
P['K06'] = (
    HEAD + "WIDE SHOT, locked-off static camera at EYE LEVEL, both figures visible head to toe, the lower half of "
    "the frame kept relatively empty, the pale brick yard of the aunt's house in the foreground. " + SET_AUNT +
    "Seen wider than before, so the whole shallow verandah, the full white wall and a stretch of the swept pale "
    "brick yard in front of it are in shot. " + LIGHT_MORNING +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + AUNT +
    "She sits on the RED PLASTIC CHAIR up on the verandah in the RIGHT HALF of the frame, her whole body visible, "
    "turned three-quarters towards the camera, her FACE FULLY VISIBLE AND CLEARLY LIT, mouth open mid-sentence, "
    "the woven bamboo fan resting on her knee. " + THANG +
    "He stands DOWN IN THE BRICK YARD at the LEFT EDGE of the frame, his whole body visible, turned away at a "
    "three-quarter BACK angle so the camera sees his BACK and the back of his head - HIS FACE IS COMPLETELY HIDDEN "
    "AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one eye. Exactly ONE human face is visible in the "
    "entire frame. NO other people anywhere, and NO portrait or photograph of a person on the wall. They are far "
    "apart and DO NOT TOUCH. Two hard edges touch the frame border for stability: the LIME-WASHED WHITE wall line "
    "running across the back of the frame and the horizontal edge of the raised verandah floor. " + TAIL)

# ---------- K07 ----------
P['K07'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera at EYE LEVEL, square on to the wood, exactly the same "
    "camera position and the same piece of gate as the earlier chalk-mark shot. " + NOFACE + GATE_IN +
    "SUBJECT: EXACTLY THREE VERTICAL WHITE CHALK STROKES standing side by side in one even row on the planks - "
    "COUNT THEM: ONE, TWO, THREE, no more and no fewer, nothing else written anywhere on the wood. " + CHALK +
    "The first two strokes are already dulled and dusty, the third is bright white and new. There is NO HAND and "
    "NO PERSON in this picture at all - only the gate. Through the narrow gap where the gate leaves do not meet, a "
    "bright strip of the sunlit earth lane outside is visible, completely empty of people. Nobody is tearing "
    "anything, no paper, no calendar, no fire, no flame. Two hard edges touch the frame border for stability: the "
    "black iron hinge strap running across the frame and the vertical outer edge of the gate leaf down the side of "
    "the frame. LIGHT: soft bright morning daylight from the UPPER LEFT, the wood grain clearly lit, no deep "
    "shadow. " + TAIL)

# ---------- K08 ----------
P['K08'] = (
    HEAD + "WIDE SHOT, locked-off static camera at EYE LEVEL, both figures visible head to toe, the lower part of "
    "the frame kept relatively empty. " + SET_HOSP + LIGHT_MORNING +
    "STAGING - ONLY TWO PEOPLE WITH ANY DETAIL IN THE WHOLE FRAME: " + BANUOC +
    "She sits on a red plastic chair BEHIND the low blue table in the RIGHT HALF of the frame, her whole seated "
    "body visible, turned three-quarters towards the camera, her FACE FULLY VISIBLE AND CLEARLY LIT, mouth open "
    "mid-sentence speaking in a calm everyday way, NOT sad, NOT pitying, one hand flat on the table. The conical "
    "palm-leaf hat hangs on the back of her chair. " + THANG +
    "He stands IN FRONT OF THE TABLE on the LEFT, nearer the camera, his whole body visible, turned away at a "
    "three-quarter BACK angle so the camera sees his BACK and the back of his head - HIS FACE IS COMPLETELY HIDDEN "
    "AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one eye. The table stands between them and they DO "
    "NOT TOUCH. BACKGROUND RULE - beyond the half-open iron gate at the right there may be at most TWO DISTANT "
    "PASSERS-BY SEEN STRICTLY FROM BEHIND, small, soft and out of focus, showing ONLY THEIR BACKS: NOT ONE face, "
    "profile or eye anywhere in the background, not even blurred; nobody lying down, nobody carried, nobody in "
    "uniform, no bed, no stretcher, no white coat. Exactly ONE fully visible human face in the entire frame. Two "
    "hard edges touch the frame border for stability: the horizontal line of the olive-green iron railings running "
    "across the frame and the trunk of the broad-leaf tree down the LEFT frame border. " + TAIL)

# ---------- K09 ----------
P['K09'] = (
    HEAD + "MEDIUM SHOT, locked-off static camera at EYE LEVEL, the low blue table running across the lower third "
    "of the frame, the woman seen from the hips up. " + SET_HOSP + LIGHT_MORNING +
    "STAGING - ONLY TWO PEOPLE WITH ANY DETAIL IN THE FRAME: " + BANUOC +
    "She sits behind the low blue table filling the CENTRE AND LEFT of the frame, her FACE FULLY VISIBLE AND "
    "CLEARLY LIT, her head TURNED AND TILTED UP slightly to look away past the camera towards something outside "
    "the frame, mouth open mid-sentence, her expression flat and matter-of-fact as if talking about the weather, "
    "NOT crying, NOT pitying. She is POURING pale tea from a small clay teapot into the dented aluminium mug on "
    "the table, the stream of tea thin and clear. " + THANG +
    "He is at the extreme RIGHT EDGE of the frame, cut off by the frame border so only his near shoulder and a "
    "SLIVER OF THE SIDE OF HIS HEAD are in shot, turned away at a steep three-quarter angle so at most the EDGE OF "
    "HIS CHEEK AND JAW catches the light - MOST OF HIS FACE IS OUT OF SIGHT, no eye contact with the camera, and "
    "his face must never read as a second clear face. Only ONE fully visible human face in the frame. BACKGROUND "
    "RULE - behind the stall only the pale yellow wall, the olive-green railings and empty ground: NOT ONE face, "
    "profile or eye anywhere in the background, not even blurred; no bed, no stretcher, no white coat, no patient, "
    "no readable sign. They DO NOT TOUCH, the table is between them. Two hard edges touch the frame border for "
    "stability: the horizontal line of the olive-green iron railings across the back and the near edge of the blue "
    "plastic table across the bottom of the frame. " + TAIL)

# ---------- K10 ----------
P['K10'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 50 degree angle onto the top "
    "of a low washed-out dusty BLUE plastic table in bright outdoor daylight. " + NOFACE +
    "SUBJECT: on the blue table top stands a DENTED ALUMINIUM MUG with a thin wisp of steam rising from it, and "
    "beside it a SMALL RECTANGULAR PLASTIC PARKING TOKEN, its corners rounded and worn smooth, its surface scuffed "
    "dull, with a FADED PINK-RED RUBBER BAND looped through one corner. The token is COMPLETELY BLANK - no number, "
    "no letter, no mark of any kind on it. TWO HANDS, FAR APART AND NOT TOUCHING: an OLDER SUN-BROWNED WOMAN'S "
    "HAND with a rolled-up olive-green floral sleeve enters from the upper LEFT and is PUSHING the little token "
    "sliding across the table away from itself, the fingers already drawing back; a THINNER YOUNGER MAN'S HAND "
    "with a creased white short-sleeve shirt cuff rests flat on the near edge of the table at the lower RIGHT, a "
    "CLEAR WIDE EMPTY GAP OF BARE BLUE TABLE between the two hands - THE TWO HANDS DO NOT TOUCH AND DO NOT "
    "OVERLAP. Each hand has exactly five fingers. The near edge of the blue table touches the BOTTOM frame border "
    "and a red plastic chair leg stands at the side of the frame - these are the two hard edges. LIGHT: bright "
    "morning daylight from the UPPER LEFT with soft dappled tree shade across part of the table. " + TAIL)

# ---------- K11 ----------
P['K11'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 50 degree angle onto a "
    "honey-wood table top in a bright white-walled room. " + NOFACE +
    "SUBJECT: a CLOUDY YELLOWED THIN PLASTIC BAG lying open-mouthed on the pale wood, and sliding out of it a "
    "THICK WAD OF SMALL NARROW SLIPS OF THIN THERMAL PAPER, about a finger-joint thick, their colour faded to a "
    "silvery grey, their top edges clamped together by a LIGHTLY RUSTED STEEL STAPLE; the slips are slightly "
    "curled and uneven so the layered edges of the stack are clearly seen. On their faces only faint ruled lines "
    "and soft grey smudges of printing are visible - COMPLETELY ILLEGIBLE, no readable letters, no numbers, no "
    "words, no stamp, no seal, no emblem. TWO THIN SUN-TANNED MAN'S HANDS with creased white short-sleeve shirt "
    "cuffs come in from the bottom of the frame and are SMOOTHING THE WAD FLAT AND SQUARING IT UP, the palms "
    "pressing gently on the paper. Nothing is being torn, nothing is being ripped, no fire, no flame. Each hand has "
    "exactly five fingers. The near edge of the honey-wood table touches the BOTTOM frame border and one turned "
    "table leg shows at the side - these are the two hard edges. LIGHT: soft bright daylight from the UPPER LEFT, "
    "a clean bright reflection on the pale wood. " + TAIL)

# ---------- K12 ----------
P['K12'] = (
    HEAD + "MEDIUM CLOSE SHOT OF ONE PERSON - the upper half of the body, NOT a tight face close-up: the head "
    "occupies only about one quarter of the frame height, there is clear space above the head and the chest and "
    "shoulders are fully in shot. Locked-off static camera at EYE LEVEL. " + SET_ROOM +
    "The altar is COMPLETELY OUTSIDE THE FRAME - only the plain bright white wall is behind her, and there is NO "
    "framed portrait, NO photograph and NO picture of a person anywhere in the frame. " + LIGHT_ROOM +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + HOA +
    "She stands slightly angled in front of the bright open doorway, seen from the waist up, turned three-quarters "
    "towards the camera, her FACE VISIBLE AND CLEARLY LIT, eyes lowered and wet with a bright catchlight, eyebrows "
    "drawn together, mouth open mid-sentence, both hands twisting the crumpled white handkerchief at her waist, "
    "her expression ashamed and quiet, NOT shouting. " + THANG +
    "is only a SOFT SHOULDER MASS in the extreme FOREGROUND at the bottom corner of the frame, his back to the "
    "camera, slightly out of focus - a blurred shoulder in a creased white short-sleeve shirt with a black cloth "
    "band on the left upper sleeve, no head detail, NO HAIR DETAIL, NO FACE. Exactly ONE human face exists in the "
    "entire image. Two hard edges touch the frame border for stability: the bright doorway edge down the LEFT "
    "frame border and the horizontal line where the white wall meets the floor tiles. " + TAIL)

# ---------- K13 ----------
P['K13'] = (
    HEAD + "WIDE SHOT, locked-off static camera at EYE LEVEL, the whole room in shot. " + SET_ROOM +
    "At the BACK of the room in the centre-right stands the plain household altar table against the white wall, "
    "showing a simple ceramic incense bowl and a small vase of yellow chrysanthemums. THROUGH THE OPEN LEFT "
    "DOORWAY the sunlit yard is visible and in it the two-leaf wooden gate standing half closed, and on the inside "
    "face of the gate a row of EXACTLY NINE VERTICAL WHITE CHALK STROKES is clearly visible and countable - COUNT "
    "THEM: NINE strokes, no more and no fewer, standing in one even horizontal row, hand-drawn and uneven in "
    "thickness, bright against the grey-brown wood. " + LIGHT_ROOM +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + HOA +
    "She stands squarely in front of the altar table at the back centre-right, her whole body visible, her head "
    "turned in a THREE-QUARTER PROFILE that is clearly lit and readable, a soft cloth draped over one wrist, and "
    "she is HOLDING UP A CARVED DARK-WOOD PICTURE FRAME IN BOTH HANDS AND HAS TURNED IT ROUND SO THAT THE PICTURE "
    "SIDE FACES AWAY FROM THE CAMERA: only the plain BROWN-GREY BACKING BOARD of the frame is seen, and her eyes "
    "are down on that backing board. CRITICAL: because the frame is turned away, NO photograph, NO portrait and NO "
    "second face appears anywhere in the picture, not even blurred. " + THANG +
    "He sits in the FOREGROUND at the bottom LEFT at the edge of the honey-wood table with his BACK FULLY TURNED "
    "TO THE CAMERA - only the back of his shoulders, the creased white shirt, the black cloth band and the back of "
    "his head are visible. HIS FACE IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT. Exactly ONE human "
    "face is visible in the entire frame. Nothing is broken, nothing is being pulled apart. Two hard edges touch "
    "the frame border for stability: the bright doorway edge down the LEFT frame border and the near edge of the "
    "wooden table across the bottom. " + TAIL)

# ---------- K14 ----------
P['K14'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 45 degree angle onto a "
    "honey-wood table top in a bright white-walled room. " + NOFACE +
    "SUBJECT: a carved DARK-WOOD PICTURE FRAME standing PROPPED AT A SLANT on the pale table with its BACK TO THE "
    "CAMERA, so the camera sees only the BROWN-GREY BACKING BOARD and the four flat METAL TURN-TABS that hold it "
    "in - THREE of the tabs are still lying flat, ONE HAS BEEN SWIVELLED ASIDE, and at that corner the backing "
    "board has lifted about a finger-joint, opening a dark slot. CRITICAL: because the frame faces away, NO "
    "photograph, NO portrait and NO picture of a person is visible anywhere in the image. Sliding out of that slot "
    "is a SMALL PACKET OF IVORY PAPER FOLDED IN FOUR, its folds pressed deep and the paper discoloured yellow "
    "along every crease line. ONE WOMAN'S HAND only enters from the lower right - a soft hand with a clay-brown "
    "long sleeve - DRAWING THE FOLDED PACKET GENTLY OUT and laying it flat on the wood. Nothing is torn, nothing "
    "is ripped, nothing is prised or broken, the frame is undamaged, no tool, no blade, no fire. Exactly ONE hand "
    "in frame with exactly five fingers. The near edge of the honey-wood table touches the BOTTOM frame border and "
    "the straight outer edge of the picture frame runs to the side frame border - these are the two hard edges. "
    "LIGHT: soft bright daylight from the UPPER LEFT. " + TAIL)

# ---------- K15 ----------
P['K15'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking straight down at about a 60 degree angle onto "
    "a honey-wood table top in a bright white-walled room. " + NOFACE +
    "SUBJECT - TWO THINGS SIDE BY SIDE IN ONE FRAME: on the left, " + PAPERS +
    "The three sheets lie OPENED OUT FLAT, overlapping each other in a loose fan so all three are seen. On the "
    "right, lying right beside them, the A5 NOTEBOOK with the worn BROWN-EARTH paper-board cover, TURNED OVER ONTO "
    "ITS FRONT so its STITCHED SPINE and the THREE RAGGED SAW-TOOTHED PAPER STUBS left in it face the sheets: the "
    "torn edges of the loose sheets and the torn stubs in the spine LIE DIRECTLY OPPOSITE EACH OTHER so the eye "
    "reads that they match. There is NO HAND and NO PERSON in this picture at all. Nothing is being torn, nothing "
    "is ripped in this moment, no fire, no flame. The near edge of the honey-wood table touches the BOTTOM frame "
    "border and the far edge of the table top runs across the upper frame - these are the two hard edges. LIGHT: "
    "soft bright daylight from the UPPER LEFT, the ivory paper reading as a large clean bright area. " + TAIL)

# ---------- K16 ----------
P['K16'] = (
    HEAD + "MEDIUM SHOT, locked-off static camera at EYE LEVEL. " + SET_ROOM +
    "Just behind her shoulder at the back of the room the plain household altar table is slightly SOFT AND OUT OF "
    "FOCUS, showing only a simple ceramic incense bowl and a small vase of yellow chrysanthemums - THERE IS NO "
    "FRAMED PORTRAIT, NO PHOTOGRAPH AND NO PICTURE OF A PERSON anywhere in this frame. " + LIGHT_ROOM +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + HOA +
    "She stands beside the honey-wood table in the RIGHT HALF of the frame, seen from the knees up, turned "
    "three-quarters towards the camera, her FACE FULLY VISIBLE AND CLEARLY LIT, eyes wide with a bright "
    "catchlight, eyebrows lifted, mouth open mid-sentence, one hand laid flat on the edge of THREE OPENED IVORY "
    "SHEETS of ruled paper lying on the table, their deep fold creases and ragged torn left edges clearly seen, "
    "the shaky looping ink on them completely illegible with no readable letters or numbers. " + THANG +
    "He is in the FOREGROUND at the bottom LEFT, just risen to his feet, with his BACK FULLY TURNED TO THE CAMERA "
    "- only the back of his shoulders, the creased white shirt, the black cloth band and the back of his head are "
    "visible. HIS FACE IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT. Exactly ONE human face is "
    "visible in the entire frame. Two hard edges touch the frame border for stability: the bright doorway edge "
    "down the LEFT frame border and the near edge of the wooden table across the bottom. " + TAIL)

# ---------- K17 ----------
P['K17'] = (
    HEAD + "MEDIUM-WIDE SHOT, locked-off static camera at EYE LEVEL. " + SET_ROOM +
    "At the back of the room stands the plain household altar table against the white wall. " + LIGHT_ROOM +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + AUNT +
    "She stands slightly angled in front of the altar table in the CENTRE-RIGHT of the frame, seen from the knees "
    "up, turned three-quarters towards the camera, her FACE FULLY VISIBLE AND CLEARLY LIT, mouth open mid-sentence "
    "speaking seriously and quietly, NOT laughing, the woven bamboo fan hanging down loosely in her lowered RIGHT "
    "hand. On the altar table behind her: a simple ceramic incense bowl in which THREE SLENDER INCENSE STICKS ARE "
    "ALREADY STANDING UPRIGHT AND PLANTED, each giving off only ONE THIN THREAD OF PALE SMOKE curling upward. "
    "CRITICAL SAFETY RULE: there is NO FLAME, NO FIRE, NO GLOWING EMBER, NO SPARK, NO MATCH, NO LIGHTER and NOBODY "
    "LIGHTING ANYTHING anywhere in the picture - only three already-planted sticks and a faint wisp of smoke. "
    "ALSO CRITICAL: the framed portrait that would normally stand on the altar is COMPLETELY HIDDEN BEHIND HER "
    "HEAD AND SHOULDER, so NO portrait, NO photograph, NO picture of a person and NO second face appears anywhere "
    "in the frame, not even blurred. " + THANG +
    "He is in the FOREGROUND at the bottom LEFT with his BACK FULLY TURNED TO THE CAMERA - only the back of his "
    "shoulders, the creased white shirt, the black cloth band and the back of his head are visible. HIS FACE IS "
    "COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT. There is no third person in the room. Exactly ONE "
    "human face is visible in the entire frame. Two hard edges touch the frame border for stability: the straight "
    "edge of the altar table running to one frame border and the bright doorway edge down the LEFT frame border. "
    + TAIL)

# ---------- K18 ----------
P['K18'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 60 degree angle onto a "
    "honey-wood table top in a bright white-walled room. " + NOFACE +
    "SUBJECT - THREE THINGS LAID OUT IN ONE ROW ACROSS THE FRAME: on the LEFT, THREE OPENED IVORY SHEETS of ruled "
    "paper with deep fold creases and ragged saw-toothed torn left edges, covered in shaky looping ink; in the "
    "MIDDLE, ONE SINGLE SMALL SLIP OF PALE PINK PAPER lying flat and slightly crumpled; on the RIGHT, a CLOUDY "
    "YELLOWED PLASTIC BAG holding a stapled wad of small silvery thermal-paper slips. Every piece of paper is "
    "COMPLETELY ILLEGIBLE - only ruled lines, fold creases, paper fibre and strokes of ink are visible, no "
    "readable letters, no numbers, no words, no stamp, no seal, no emblem. TWO THIN SUN-TANNED MAN'S HANDS with "
    "creased white short-sleeve shirt cuffs come in from the bottom of the frame smoothing the papers straight, "
    "and ONE INDEX FINGER HAS COME TO REST IN THE BARE EMPTY GAP OF WOOD BETWEEN THE PINK SLIP AND THE PLASTIC "
    "BAG, not touching either of them. Nothing is torn, nothing is ripped, no fire, no flame. Each hand has "
    "exactly five fingers and the two hands do not overlap. The near edge of the honey-wood table touches the "
    "BOTTOM frame border and one table leg shows at the side - these are the two hard edges. LIGHT: soft bright "
    "daylight from the UPPER LEFT, the ivory paper reading as a large clean bright area. " + TAIL)

# ---------- K19 ----------
P['K19'] = (
    HEAD + "WIDE SHOT, locked-off static camera at EYE LEVEL, no low angle, both figures visible head to toe, "
    "lower half of the frame kept relatively empty. " + SET_YARD +
    "IMPORTANT SET DETAIL at the back-LEFT: the two-leaf WOODEN GATE stands half closed and its INSIDE FACE is "
    "turned towards the camera, carrying a row of EXACTLY TWELVE VERTICAL WHITE CHALK STROKES - COUNT THEM: TWELVE "
    "strokes, no more and no fewer, in one even horizontal row, clearly separated and countable on a small phone "
    "screen. " + CHALK + LIGHT_LATE +
    "The verandah roof casts ONE CLEAN BAND OF SHADOW across the raised step while the brick yard in front stays "
    "in clear bright sun. The strip of plain WHITE CLOTH tied to the verandah post lifts a little in the air. "
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME, AND THEIR PLACES ARE NOW SWAPPED ROUND: " + KHANG +
    "He stands DOWN IN THE BRIGHT SUNLIT BRICK YARD in the CENTRE-LEFT of the frame, lower than the step, standing "
    "in full open light with nothing in his hands and his arms hanging at his sides, his whole body visible, "
    "turned three-quarters towards the camera, his FACE FULLY VISIBLE AND CLEARLY LIT, chin no longer high, thin "
    "lips parted mid-sentence, tired and controlled, NOT shouting. " + THANG +
    "He stands UP ON THE RAISED STEP on the RIGHT, higher than the other man and INSIDE the band of verandah "
    "shade, his whole body visible, turned away at a three-quarter BACK angle so the camera sees his BACK and the "
    "back of his head - HIS FACE IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT. The whole width of the "
    "yard separates the two men - they are far apart, nobody steps towards anybody, nobody points, nobody blocks "
    "the way, they are NOT near enough to touch. Exactly ONE human face is visible in the entire frame and it "
    "belongs to the man standing in the sunlit yard. NO other people anywhere. Two hard edges touch the frame "
    "border for stability: the horizontal line of the raised step across the frame and the square verandah post "
    "down the RIGHT frame border. " + TAIL)

# ---------- K20 ----------
P['K20'] = (
    HEAD + "MEDIUM CLOSE SHOT OF ONE PERSON - the upper half of the body, NOT a tight face close-up: the head "
    "occupies only about one quarter of the frame height, there is clear space above the head and the chest and "
    "shoulders are fully in shot. Locked-off static camera at EYE LEVEL. " + SET_ROOM + LIGHT_ROOM +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + KHANG +
    "He stands slightly angled in front of the plain household altar table at the back of the room, seen from the "
    "waist up, turned three-quarters towards the camera, his FACE VISIBLE AND CLEARLY LIT, the chin LOWERED rather "
    "than raised, eyes tired with a faint catchlight, thin lips parted mid-sentence, both hands at his sides, "
    "quiet and controlled, NOT shouting, NOT sneering. CRITICAL: the altar behind him shows only a plain dark "
    "wooden table edge, a simple ceramic incense bowl and a small vase of yellow chrysanthemums - THE FRAMED "
    "PHOTOGRAPH THAT WOULD NORMALLY STAND ON IT IS COMPLETELY HIDDEN BEHIND HIS SHOULDER AND HEAD, so NO portrait, "
    "NO photograph, NO picture of a person and NO second face appears anywhere in the frame, not even blurred. "
    + "THANG is only a SOFT SHOULDER MASS in the extreme FOREGROUND at the bottom corner of the frame, his back "
    "to the camera, out of focus - no head, no hair detail, NO FACE, just a blurred shoulder in a creased white "
    "shirt sleeve with a black cloth band. Exactly ONE human face exists in the entire image. Two hard edges touch "
    "the frame border for stability: the vertical edge of the altar table down one side and the bright doorway "
    "edge down the LEFT frame border. " + TAIL)

# ---------- K21 ----------
P['K21'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 55 degree angle onto a "
    "honey-wood table top in a bright white-walled room. " + NOFACE +
    "SUBJECT: lying on the pale wood, a BUNCH OF MOTORBIKE KEYS on a small ring with a BROWN LEATHER FOB whose "
    "edges are frayed and furred with wear, and next to it ONE THIN SHEET OF PAPER FOLDED ONCE IN HALF with a "
    "slightly crumpled edge - the paper shows only faint ruled lines and a soft grey smudge of ink, COMPLETELY "
    "ILLEGIBLE, no readable letters, no numbers, no stamp, no seal. Beside them, a little further off, lie THREE "
    "OPENED IVORY SHEETS with deep fold creases and ragged torn left edges. TWO HANDS, FAR APART AND NOT TOUCHING: "
    "at the very TOP RIGHT frame edge a pale man's hand with a creased INK-BLUE DARK NAVY buttoned shirt cuff is "
    "ALREADY LIFTING AWAY AND LEAVING THE FRAME, only the fingertips still in shot, well clear of the keys; at the "
    "LOWER LEFT a thinner sun-tanned hand with a creased white short-sleeve cuff rests flat on the near edge of "
    "the table, a WIDE EMPTY STRETCH OF BARE WOOD between the two hands - THE TWO HANDS DO NOT TOUCH, DO NOT "
    "OVERLAP AND NOTHING IS PASSED FROM HAND TO HAND. Each hand has exactly five fingers. Nothing is torn, no "
    "fire, no flame. The near edge of the honey-wood table touches the BOTTOM frame border and one table leg shows "
    "at the side - these are the two hard edges. LIGHT: soft bright daylight from the UPPER LEFT. " + TAIL)

# ---------- K22 ----------
P['K22'] = (
    HEAD + "MEDIUM SHOT, locked-off static camera at EYE LEVEL. " + SET_ROOM +
    "The altar is OUTSIDE THE FRAME - only the plain bright white wall is behind, and there is NO framed portrait, "
    "NO photograph and NO picture of a person anywhere in the frame. " + LIGHT_ROOM +
    "STAGING - EXACTLY THREE PEOPLE AND NO MORE: " + KHANG +
    "He stands beside the honey-wood table in the RIGHT HALF of the frame, seen from the knees up, turned "
    "three-quarters towards the camera, his FACE FULLY VISIBLE AND CLEARLY LIT, chin level, thin lips parted "
    "mid-sentence, both hands loose at his sides, calm and flat, NOT shouting, NOT pointing. " + AUNT +
    "She sits on a stool at the extreme LEFT EDGE of the frame, seen from the hips up, her head in a plain SIDE "
    "PROFILE turned away towards the man, her MOUTH FIRMLY CLOSED AND SILENT, her eyes lowered, the woven bamboo "
    "fan STOPPED HALFWAY in her right hand - her profile is deliberately smaller, softer and less lit than his "
    "face and must never compete with it. " + THANG +
    "He is in the FOREGROUND at the bottom centre-left with his BACK FULLY TURNED TO THE CAMERA - only the back of "
    "his shoulders, the creased white shirt, the black cloth band and the back of his head are visible. HIS FACE "
    "IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT. So the picture has ONE fully visible face and ONE "
    "quiet side profile, and NO other people anywhere. Nobody touches anybody and they stand well apart. Two hard "
    "edges touch the frame border for stability: the near edge of the wooden table across the bottom and the "
    "bright doorway edge down the LEFT frame border. " + TAIL)

# ---------- K23 ----------
P['K23'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking straight down at about a 60 degree angle onto "
    "a honey-wood table top in a bright white-walled room. " + NOFACE +
    "SUBJECT - TWO PIECES OF PAPER LYING SIDE BY SIDE: on the LEFT, ONE SINGLE IVORY RULED SHEET with deep fold "
    "creases and a ragged saw-toothed torn left edge, covered in shaky looping ink; on the RIGHT, ONE SMALL NARROW "
    "SLIP OF SILVERY THERMAL PAPER drawn out of a stapled wad, slightly curled. On each piece of paper there is "
    "ONE SMUDGED MARK OF INK and the two smudges sit at ALMOST THE SAME HEIGHT in the frame, as if lined up with "
    "each other. Both papers are COMPLETELY ILLEGIBLE - only ruled lines, fold creases, paper fibre and blurred "
    "strokes of ink, no readable letters, no numbers, no words, no stamp, no seal. ONE THIN SUN-TANNED MAN'S HAND "
    "only enters from the bottom of the frame with the INDEX FINGER RESTING STILL IN THE BARE EMPTY GAP OF WOOD "
    "BETWEEN THE TWO PAPERS, touching neither of them. Exactly ONE hand in frame with exactly five fingers. "
    "Nothing is torn, nothing is ripped, no fire, no flame. The near edge of the honey-wood table touches the "
    "BOTTOM frame border and one table leg shows at the side - these are the two hard edges. LIGHT: soft bright "
    "daylight from the UPPER LEFT. " + TAIL)

# ---------- K24 ----------
P['K24'] = (
    HEAD + "WIDE SHOT, locked-off static camera at EYE LEVEL, no low angle, both figures visible head to toe, "
    "lower half of the frame kept relatively empty. " + SET_YARD +
    "IMPORTANT SET DETAIL at the back: the two-leaf WOODEN GATE stands half closed with its INSIDE FACE turned "
    "towards the camera, carrying a row of EXACTLY FOURTEEN VERTICAL WHITE CHALK STROKES - COUNT THEM: FOURTEEN "
    "strokes, no more and no fewer - and at the END of that row ONE CLEARLY EMPTY SPACE of bare wood the width of "
    "one more stroke, so the row reads as almost but not quite finished. " + CHALK + LIGHT_LATE +
    "The strip of plain WHITE CLOTH tied to the verandah post lifts a little in the air. STAGING - ONLY TWO PEOPLE "
    "IN THE WHOLE FRAME: " + THANG +
    "He stands alone in the MIDDLE OF THE SUNLIT BRICK YARD, his whole body visible, arms hanging down, his head "
    "TURNED AWAY AT AN ANGLE FROM THE CAMERA so that only a dim three-quarter rear view of his cheek and jaw is "
    "caught - HE DOES NOT FACE THE CAMERA, his features are not clearly readable and he must not read as a clear "
    "front-on face. " + KHANG +
    "He is at the RIGHT EDGE of the frame, nearer the gate, WALKING AWAY TOWARDS THE GATE WITH HIS BACK FULLY "
    "TURNED TO THE CAMERA - only his back, his shoulders and the back of his head are visible, HIS FACE IS "
    "COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one eye. THERE IS NOT ONE CLEAR "
    "FRONT-ON HUMAN FACE IN THIS PICTURE. The two men are far apart with a wide stretch of empty sunlit brick "
    "between them, nobody follows anybody, nobody touches. NO other people anywhere. Long late-afternoon shadows "
    "stretch across the brick paving to the right. Two hard edges touch the frame border for stability: the "
    "horizontal line of the raised step across the frame and the vertical edge of the wooden gate leaf at the back "
    "of the frame. " + TAIL)

bad = []
for k, v in P.items():
    v = re.sub(r'\s+', ' ', v).strip()
    assert '\n' not in v
    for w in ['tang', 'mourning', 'Pixar', 'pixar', 'Disney', 'studio']:
        if re.search(r'\b' + w + r'\b', v):
            bad.append((k, w))
    io.open(os.path.join(OUT, k + '.txt'), 'w', encoding='utf-8').write(v)
    print(f"{k:20s} {len(v):5d} ky tu")
print('TONG:', len(P), 'lenh')
print('TU CAM:', bad if bad else 'khong co')
