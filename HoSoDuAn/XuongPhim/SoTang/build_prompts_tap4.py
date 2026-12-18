# -*- coding: utf-8 -*-
"""Sinh 24 lenh anh K01..K24 cho SO TANG Tap 4.
Khoi dung lai nguyen van tu cac lenh Tap 2 / Tap 3 da chay lot bo loc 24/24."""
import io, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prompt', 'tap4')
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
          "side, cool ink-blue and charcoal ONLY on Khang, neutral warm pale blue and tan on the creditor. "
          "The frame as a whole stays bright - do NOT darken the scene for mood. ")

RENDER = ("3D STYLIZED CARTOON RENDER: smooth matte clay-like skin with NO pores and no skin texture, large "
          "stylised cartoon eyes, simplified rounded cartoon features and proportions, soft cel-like cartoon "
          "shading, soft diffused shadows, clearly a drawn animated character, NOT photorealistic, NOT a "
          "photograph, NOT realistic skin, animated movie look. Vertical 9:16 portrait aspect ratio, rendered at "
          "least 1530x2720. ABSOLUTELY NO text, no letters, no numbers, no Vietnamese writing anywhere in the "
          "frame, no signage, no price boards, no subtitles, no watermark, no logo. Consistent shadow direction, "
          "correct scale, nothing floating, hands with exactly five fingers, no touching hands.")

TAIL = COLOUR + RENDER

# Khoa muc cach dieu cua BAN TAY - bay da dinh o Tap 3
HANDSTYLE = ("HAND STYLE LOCK - VERY IMPORTANT: every hand in this picture is a CARTOON HAND belonging to the same "
             "3D stylised clay-like animated film as the characters - smooth matte clay-like skin with NO pores, "
             "NO skin texture, no visible veins, no hair, no wrinkled knuckle detail, no glossy manicured nails, "
             "simplified rounded cartoon fingers of even thickness, short plain unpolished nails, soft cel-like "
             "shading. It must NOT look like a photograph of a real hand, NOT realistic skin, NOT a live-action "
             "hand - exactly the same degree of stylisation as the characters' faces. ")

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
         "polished leather shoes, a PLAIN BLACK CLOTH BAND pinned flat on the LEFT upper sleeve. IMPORTANT STATE "
         "FOR THIS LAST PART OF THE STORY: the navy shirt is DEEPLY CREASED AND RUMPLED, no longer pressed, the "
         "collar slightly bent, the shirt tail pulling loose at one side, the trouser crease gone - a man who has "
         "slept in his clothes. His colour stays ABSOLUTELY COLD, no warm colour anywhere on him, not even an "
         "accessory. ")

AUNT = ("THE OLD AUNT, a Vietnamese woman about 62 - SILHOUETTE FIRST: short and round, round sloping shoulders, "
        "plump. Face: round full face, deep smile lines, round open eyes with catchlight, short grey-black hair, "
        "warm open expression. Wearing a pale brown small-floral pyjama-style house set, a short PLAIN WHITE CLOTH "
        "tied over her hair, brown plastic sandals, and holding a straw-yellow woven bamboo hand fan with a red "
        "cloth edge in her RIGHT hand. ")

DUNG = ("ONG DUNG, the country creditor, a Vietnamese man of 50 - NOT a thug, not threatening, a calm businesslike "
        "man. SILHOUETTE FIRST: BLOCKY RECTANGULAR build, shoulders perfectly LEVEL and square with no slope and "
        "no points, thick heavy torso of even width, slight round belly, short neck, feet apart with a LOW CENTRE "
        "OF GRAVITY. Face: SQUARE BROAD face with a wide heavy JAW, full cheeks, thin straight horizontal "
        "eyebrows, small narrow crinkled eyes that look mild but are not smiling, broad flat nose, calm closed "
        "mouth. Short neat salt-and-pepper hair, clean-shaven, sun-tanned outdoor skin, READING GLASSES with THIN "
        "GOLD METAL FRAMES worn low down the bridge of his nose. Wearing a PALE BLUE CHECKED short-sleeve shirt "
        "worn LOOSE OUTSIDE the trousers, light warm-grey dress trousers, BROWN LEATHER SANDALS, a plain "
        "leather-strap wristwatch, and a FLAT BLACK LEATHER DOCUMENT CASE tucked under his LEFT ARMPIT. No arm "
        "band - he is not family. He is calm, polite and completely unthreatening, NOT angry, NOT smiling, NOT "
        "menacing, NOT pointing, NOT raising a hand. ")

# ---------------- ANH SANG ----------------
L_DAWN = ("LIGHT LOCK: the FIRST CLEAN LIGHT OF DAY coming from the UPPER LEFT, exactly the same direction as every "
          "other scene in the film, the light still soft and even but already bright and clear, shadows very soft "
          "and short angled to the RIGHT, NOT golden-orange, no haze, no mist, no blue night tint - the picture "
          "STAYS BRIGHT, do NOT darken it for mood. ")

L_MORN = ("LIGHT LOCK: bright clear MORNING SUN from the UPPER LEFT, exactly the same direction as every other "
          "scene in the film, short soft shadows angled to the RIGHT, the white wall and the ground read as large "
          "clean bright areas, the light fresh and clear, NOT golden-orange, no haze, no mist. ")

L_LATEMORN = ("LIGHT LOCK: strong LATE-MORNING SUN, close to midday, still coming from the UPPER LEFT exactly as in "
              "every other scene of the film, the shadows now SHORT and tight under everything and angled slightly "
              "to the RIGHT, the brick yard and the white wall large clean bright sunlit areas, light clear and "
              "neutral, NOT golden-orange, no haze. ")

L_NOON = ("LIGHT LOCK: full MIDDAY SUN, still from the UPPER LEFT exactly as in every other scene of the film but "
          "very high, shadows VERY SHORT and tucked right under each figure and object, the brick yard and the "
          "white wall blazing clean and bright, light neutral and clear, NOT golden-orange, no haze. ")

L_ROOM = ("LIGHT LOCK: bright daylight pouring in through the open LEFT doorway as the ONE dominant key light, "
          "spilling a bright patch across the pale floor tiles and the honey-wood table top, the white walls "
          "staying bright and readable, soft shallow shadows. The lit doorway is the brightest clean area in the "
          "frame and its vertical edge touches the LEFT frame border. ")

L_TABLE = ("LIGHT: soft bright daylight from the UPPER LEFT falling across the pale wood, the surface clearly lit, "
           "no deep shadow, the picture bright and clean. ")

# ---------------- BOI CANH ----------------
SET_YARD = ("SET - the FRONT YARD of a single-storey Vietnamese village house: PALE RED-ORANGE BRICK PAVING across "
            "the whole yard, LIME-WASHED WHITE house wall at the back-RIGHT with an open dark-wood front door, a "
            "RAISED CONCRETE STEP about 40 cm high running along the front of the house with two plain square "
            "verandah posts holding a brown-tiled verandah roof, a low whitewashed boundary wall at the back-LEFT "
            "with a two-leaf WOODEN GATE, two pots of bright green leaves beside the door, a plastic stool at the "
            "edge of the step, a strip of plain WHITE CLOTH tied to one verandah post hanging loose. Clear pale "
            "blue sky at the top of the frame. No dark wood furniture, no brass, no heavy carving, no well. The "
            "yard is ONE single undivided space. ")

SET_ROOM = ("SET - the MAIN ROOM of the same village house: LIME-WASHED WHITE walls, pale patterned cement floor "
            "tiles, one tall OPEN DOORWAY at the LEFT EDGE OF THE FRAME leading out to the sunlit yard and "
            "flooding the left side of the room with bright daylight, one window with a pale blue wooden shutter "
            "on the right. In the middle of the room stands a plain LIGHT HONEY-WOOD RECTANGULAR TABLE with four "
            "stools. At the BACK of the room, in the CENTRE-RIGHT, a plain household altar table stands against "
            "the white wall, slightly SOFT AND OUT OF FOCUS, showing only a simple ceramic incense bowl and a "
            "small vase of yellow chrysanthemums - THERE IS NO FRAMED PORTRAIT, NO PHOTOGRAPH AND NO PICTURE OF A "
            "PERSON anywhere in this frame. No dark heavy furniture, no brass. ")

SET_TABLE = ("SET - a plain LIGHT HONEY-WOOD TABLE TOP in the main room of the village house, lime-washed white "
             "wall and a bright sunlit doorway softly out of focus far behind. ")

SET_VER = ("SET - the shallow front VERANDAH of the village house: a smooth pale GREY CONCRETE STEP EDGE about "
           "40 cm high, PALE RED-ORANGE BRICK PAVING of the sunlit yard below and in front of it, a plain SQUARE "
           "VERANDAH POST of whitewashed concrete, a LIME-WASHED WHITE wall behind, and a strip of plain WHITE "
           "CLOTH tied around the post hanging loose. No dark wood furniture, no brass, no carving. ")

SET_AUNT = ("SET - the NARROW BRICK VERANDAH of the old aunt's own house in the same village, morning: a shallow "
            "raised brick verandah floor, a LIME-WASHED WHITE wall behind with a plain wooden door half open, ONE "
            "plain SQUARE VERANDAH POST, a RED PLASTIC CHAIR and a small low plastic stool, a tin washbasin on the "
            "floor, a couple of pots of green leaves at the edge of the verandah, and the pale brick yard and open "
            "sky beyond on the left. No dark wood furniture, no brass, no carving. ")

SET_LANE = ("SET - a NARROW VILLAGE LANE between TWO BRICK BOUNDARY WALLS: the wall on the LEFT is bare pale "
            "red-orange brick, the wall on the RIGHT is lime-washed WHITE over brick with the render flaking at "
            "the bottom, both running in perspective towards a small bright opening at the far end where a "
            "brown-tiled roof and a green bamboo clump show; the lane floor is pale red-orange brick and packed "
            "earth with a few green weeds at the foot of the walls, a strip of clear pale blue sky at the top of "
            "the frame. ")

SET_WALLTOP = ("SET - the flat TOP OF A LOW BRICK BOUNDARY WALL in a narrow village lane: a level course of bare "
               "pale red-orange bricks with crumbly grey mortar joints forming a flat ledge, a few green weeds at "
               "one side, and behind it, soft and out of focus, the lime-washed white wall on the other side of "
               "the lane and a strip of pale blue sky. ")

GATE_IN = ("SET - the INSIDE FACE of the two-leaf WOODEN GATE of the village house, seen from inside the yard: "
           "weathered pale grey-brown planks with strong visible grain and old nail heads filling almost the whole "
           "frame, a plain black IRON HINGE STRAP bolted across the planks, and at one side a narrow gap where "
           "the gate leaves do not quite meet, showing a bright strip of the sunlit earth lane outside. ")

# ---------------- VACH PHAN ----------------
CHALK_HOW = ("HOW THE CHALK MARKS MUST BE DRAWN - READ CAREFULLY: each mark is ONE PLAIN STRAIGHT VERTICAL WHITE "
             "LINE about a hand span long, hand-drawn, slightly uneven in thickness and pressure, all of them "
             "PARALLEL and standing side by side in ONE EVEN HORIZONTAL ROW at chest height, evenly spaced with a "
             "clear gap between each one so they can be counted one by one on a small phone screen. ABSOLUTELY "
             "NOT tally marks: NO bundles, NO groups of four, NO diagonal stroke slashed across a group, NO "
             "crossing lines, NO slanted lines, NO joined lines, NO letters, NO numbers - every single mark is a "
             "separate upright line on its own. ")

CHALK15 = ("SUBJECT: a row of EXACTLY FIFTEEN white chalk strokes on the planks. COUNT: fifteen - one, two, three, "
           "four, five, six, seven, eight, nine, ten, eleven, twelve, thirteen, fourteen, fifteen - fifteen "
           "separate upright lines, not fourteen, not sixteen, and NOTHING else is written anywhere on the wood. "
           + CHALK_HOW)

# ---------------- DAO CU ----------------
NOTEBOOK = ("an A5 NOTEBOOK with a worn BROWN-EARTH paper-board cover and a stitched spine, its ivory ruled pages "
            "showing faint ruled column lines and loops of blue ink only - COMPLETELY ILLEGIBLE, no readable "
            "letters, no numbers, no words ")

GREYBOOK = ("the creditor's SMALL A6 POCKET NOTEBOOK - a little hard-board notebook with a plain ASH-GREY cover, "
            "all four corners worn round and soft, and its unmistakable mark: a BLACK ELASTIC BAND STRETCHED "
            "AROUND THE COVER. It is clearly a DIFFERENT, SMALLER, GREYER book from the family's brown-earth A5 "
            "notebook. Its ruled pages show nothing but faint horizontal rules and loops of blue ballpoint ink "
            "arranged in narrow date-like columns - COMPLETELY ILLEGIBLE, no readable letters, no numbers, no "
            "words, no stamp, no seal ")

PAPERS = ("THE THREE IVORY SHEETS: three A5 ruled sheets of the same ivory, slightly yellowed paper as the pages "
          "of the brown notebook, each one showing DEEP CREASE LINES where it was folded in four for years, the "
          "paper discoloured along those folds, and a RAGGED SAW-TOOTHED LEFT EDGE where it was torn out of a book "
          "long ago. On them is only SHAKY OLD-PERSON HANDWRITING - large widely spaced loops of blue-black ink "
          "sloping downhill - COMPLETELY ILLEGIBLE: only ruled lines, creases and strokes of ink, no readable "
          "letters, no numbers, no words, no stamp, no seal, no emblem. ")

PINK = ("a small PALE PINK slip of thin paper, soft and slightly limp, showing only faint printed rules and a few "
        "loops of blue ink - COMPLETELY ILLEGIBLE, no readable letters, no numbers, no stamp, no seal ")

BILLS = ("a thick wad of small thin WHITE AND PALE YELLOW slips held together by a plain STEEL BULLDOG CLIP, the "
         "slips dog-eared and uneven, showing only faint printed rules and ink loops - COMPLETELY ILLEGIBLE ")

KEYS = ("a small bunch of MOTORBIKE KEYS on a worn SCUFFED BROWN LEATHER FOB, the leather cracked and pale at the "
        "folds, two plain brass keys hanging from it ")

ENVELOPES = ("a stack of about FIFTEEN PAPER ENVELOPES, some IVORY WHITE and some PALE PINK, piled slightly askew "
             "so their edges fan out, the paper softly creased and a few still showing their folded flaps. "
             "STRICT RULE: only the COLOUR and the BLOCKY SHAPE of the envelopes is visible - NOTHING is readable "
             "on them, no letters, no numbers, no writing, NO BANKNOTE of any kind is sticking out or visible, "
             "NO printed face of a person on any paper, no money on the table ")

SIGNPAPER = ("one A4 sheet of pale RULED PAPER lying COMPLETELY FLAT AND PERFECTLY SMOOTH with NO FOLD LINES AT "
             "ALL - it has never been folded - and near the bottom of the sheet TWO EMPTY RULED LINES left blank "
             "and waiting. The sheet carries no readable writing at all: only the faint horizontal rules, no "
             "letters, no numbers, no words, no stamp, no seal, no emblem, no official crest ")

P = {}

# ---------------- C01 ----------------
P['K01'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera at EYE LEVEL, square on to the wood. " + NOFACE +
    GATE_IN + CHALK15 +
    "The row now FILLS THE WHOLE WIDTH of the plank face and there is no bare space left at the end of it. The "
    "first fourteen strokes are slightly DULLED AND DUSTY, the LAST stroke at the right-hand end of the row is "
    "BRIGHT NEW WHITE, and a little loose chalk dust is scattered on the plank below it. ONE THIN SUN-TANNED "
    "MAN'S HAND only enters the frame from the LOWER RIGHT, holding a short stub of white chalk, the fingertips "
    "just leaving the bottom of that last bright stroke; the cuff of a creased white short-sleeve shirt shows at "
    "the wrist. Exactly ONE hand in frame, with exactly five fingers. " + HANDSTYLE +
    "Nothing is torn, nothing is burnt, no paper, no calendar, no fire, no flame. Two hard edges touch the frame "
    "border for stability: the black iron hinge strap running across the frame and the vertical outer edge of the "
    "gate leaf down the side of the frame. " + L_DAWN + TAIL)

# ---------------- C02 ----------------
P['K02'] = (
    HEAD + "WIDE SHOT, locked-off static camera at EYE LEVEL, no low angle, the figures visible head to toe, lower "
    "half of the frame kept relatively empty. " + SET_ROOM + L_ROOM +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + KHANG +
    "He sits on a LOW WOODEN STOOL in the RIGHT HALF of the frame, his whole body visible, TURNED TO FACE THE "
    "ALTAR TABLE at the back so his head is seen at a THREE-QUARTER ANGLE, his FACE CLEARLY VISIBLE AND LIT by "
    "the daylight from the doorway, chin for once lowered, mouth closed, both forearms resting on his knees, "
    "hands empty and loose. " + THANG +
    "He stands in the FOREGROUND at the LEFT EDGE of the frame, stopped on the door sill, with his BACK FULLY "
    "TURNED TO THE CAMERA - only the back of his shoulders, the creased white shirt, the black cloth band on his "
    "left sleeve and the back of his head are visible. HIS FACE IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT "
    "ANY POINT, not in profile, not one eye. A clear empty stretch of floor tiles separates them - they are NOT "
    "near enough to touch. Exactly ONE human face is visible in the entire frame and it belongs to the seated man. "
    "NO other people anywhere. Two hard edges touch the frame border for stability: the bright doorway edge down "
    "the LEFT frame border and the near edge of the honey-wood table across the bottom of the frame. " + TAIL)

# ---------------- C03 ----------------
P['K03'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 45 degree angle onto a "
    "honey-wood table top. " + NOFACE + SET_TABLE +
    "ON THE TABLE, laid out clearly side by side: " + NOTEBOOK + ", lying OPEN AND FACE-UP ON ITS SPINE so the "
    "stitched gutter shows, with a RAGGED SAW-TOOTHED PAPER STUB still left in the gutter where sheets were taken "
    "out long ago; beside it " + PAPERS +
    "All three ivory sheets lie OPEN AND FLAT next to the notebook. In the near part of the frame lies " + KEYS +
    "and next to the keys ONE THIN SHEET OF PAPER FOLDED ONCE IN HALF, plain and unreadable. TWO HANDS, FAR "
    "APART: a MAN'S HAND with a dark navy shirt cuff rests at the FAR edge of the table just beyond the keys, "
    "fingers open and relaxed; a THIN SUN-TANNED HAND with a creased white shirt cuff rests at the NEAR edge of "
    "the table on the opposite side. A WIDE EMPTY STRETCH OF BARE WOOD lies between the two hands - THEY ARE FAR "
    "APART, THEY DO NOT TOUCH, they do not reach for each other, nothing is being passed. Each hand has exactly "
    "five fingers. " + HANDSTYLE +
    "Nothing is torn, nothing is folded shut, nothing is burnt, no fire, no tool, no blade, no money, no "
    "banknote. Two hard edges touch the frame border for stability: the near edge of the honey-wood table across "
    "the BOTTOM frame border and the vertical table leg down the side of the frame. " + L_TABLE + TAIL)

# ---------------- C04 ----------------
P['K04'] = (
    HEAD + "MEDIUM CLOSE SHOT OF ONE PERSON, locked-off static camera at EYE LEVEL - upper body only, from the "
    "waist up, the head and face occupying about ONE QUARTER of the frame height in the UPPER HALF of the frame, "
    "the lower half of the frame left simple and empty. This is NOT an extreme close-up, NOT a face filling the "
    "frame. " + SET_ROOM + L_ROOM +
    "SUBJECT: " + KHANG +
    "He stands at a slight angle in front of the altar table, the altar soft and OUT OF FOCUS behind his shoulder "
    "(incense bowl and yellow chrysanthemums only, NO framed portrait, NO photograph of a person anywhere), his "
    "FACE FULLY VISIBLE AND CLEARLY LIT and turned towards the camera, eyes looking slightly DOWN and away, mouth "
    "open mid-sentence, hands empty at his sides. SECOND PERSON, DELIBERATELY FACELESS: at the very LEFT EDGE of "
    "the frame, in the near foreground and soft out of focus, only a dark MASS OF ONE SHOULDER AND UPPER ARM in a "
    "creased white short-sleeve shirt with a black cloth band - NO head, NO face, NO eye, NO profile of this "
    "second person is in the frame at all, only the shoulder. Exactly ONE human face is visible in the entire "
    "picture. NO other people anywhere. Two hard edges touch the frame border for stability: the horizontal edge "
    "of the altar table across the back of the frame and the vertical edge of the bright doorway at the left. "
    + TAIL)

# ---------------- C05 ----------------
P['K05'] = (
    HEAD + "WIDE SHOT, locked-off static camera at EYE LEVEL, no low angle, both figures visible head to toe, "
    "lower half of the frame kept relatively empty. " + SET_YARD +
    "IMPORTANT SET DETAIL: the two-leaf WOODEN GATE in the back-LEFT stands PARTLY OPEN, swung inward so that the "
    "INSIDE FACE of the near gate leaf is turned towards the camera, and on that inside face, clearly visible "
    "though small, is a ROW OF EXACTLY FIFTEEN PLAIN VERTICAL WHITE CHALK STROKES - fifteen separate upright "
    "parallel lines side by side in one even horizontal row, evenly spaced and countable, NO bundles, NO groups of "
    "four, NO diagonal stroke across them, NO crossing lines, no letters, no numbers. " + L_MORN +
    "The verandah roof casts ONE CLEAN BAND OF SHADOW across the raised step while the brick yard stays in FULL "
    "BRIGHT SUN. STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + DUNG +
    "He stands OUTSIDE the gate in the village lane, in the BACK-LEFT of the frame, in full daylight, his whole "
    "body visible, turned three-quarters towards the camera, his FACE FULLY VISIBLE AND CLEARLY LIT, mouth open "
    "mid-sentence, expression calm and businesslike, an OLD MOTORBIKE parked on its stand behind him. " + THANG +
    "He stands INSIDE the sunlit brick yard in the FOREGROUND at the RIGHT, nearer the camera, turned away at a "
    "three-quarter BACK angle so the camera sees his BACK and the back of his head - HIS FACE IS COMPLETELY HIDDEN "
    "AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one eye. The gateway and a clear empty stretch of "
    "ground separate the two men - they are NOT near enough to touch. Exactly ONE human face is visible in the "
    "entire frame and it belongs to the man outside the gate. NO other people anywhere, the lane beyond is empty. "
    "Two hard edges touch the frame border for stability: the open wooden gate leaf running down the frame and the "
    "horizontal line of the raised step across the frame. " + TAIL)

# ---------------- C06 ----------------
P['K06'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 45 degree angle onto the SEAT "
    "OF AN OLD MOTORBIKE parked in a sunlit village lane. " + NOFACE +
    "SET: the worn black vinyl SEAT of an old step-through motorbike, its stitching split in one place, the dusty "
    "chrome of the handlebar crossing the upper part of the frame, pale sunlit earth lane softly out of focus "
    "below. ON THE SEAT: a FLAT BLACK LEATHER DOCUMENT CASE lying OPEN AND FLAT, and inside it a small stack of "
    "RED AND PINK CARD-PAPER DOCUMENTS FOLDED ONCE IN HALF, showing only coloured paper, fold lines and faint "
    "printed rules - COMPLETELY ILLEGIBLE, no readable letters, no numbers, no stamp, no seal, no emblem. Beside "
    "the case lies " + GREYBOOK + ", lying OPEN. ONE OLDER MAN'S HAND only enters the frame from the RIGHT - a "
    "broad sun-tanned hand with a pale blue checked short sleeve at the wrist - and its INDEX FINGER RESTS FLAT ON "
    "ONE RULED LINE low down the open page. Exactly ONE hand in frame, with exactly five fingers. " + HANDSTYLE +
    "No money, no banknote, no coins, nothing torn, nothing burnt. Two hard edges touch the frame border for "
    "stability: the curved near edge of the motorbike seat across the BOTTOM frame border and the straight "
    "handlebar running to the side frame border. " + L_MORN + TAIL)

# ---------------- C07 ----------------
P['K07'] = (
    HEAD + "MEDIUM SHOT, locked-off static camera at EYE LEVEL, both figures seen from roughly the knees up, lower "
    "part of the frame kept simple. " + SET_YARD + L_MORN +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + DUNG +
    "He stands in the RIGHT HALF of the frame on the sunlit brick yard, turned three-quarters towards the camera, "
    "his FACE FULLY VISIBLE AND CLEARLY LIT, chin level, mouth open mid-sentence, calm and matter-of-fact, and in "
    "ONE HAND he holds " + GREYBOOK + ", now CLOSED with its BLACK ELASTIC BAND around it. " + THANG +
    "He stands at the LEFT EDGE of the frame, turned mostly away in a three-quarter back angle so ONLY A SLIVER OF "
    "THE SIDE OF HIS FACE is glimpsed, his eyes cast DOWN towards the little grey notebook, mouth closed. A clear "
    "empty stretch of sunlit brick separates them - they are NOT near enough to touch, nobody is reaching, nobody "
    "is pointing. Exactly ONE fully visible human face in the frame plus one partly turned-away head. NO other "
    "people anywhere. Two hard edges touch the frame border for stability: the vertical square verandah post down "
    "the side of the frame and the horizontal line of the raised step across the frame. " + TAIL)

# ---------------- C08 ----------------
P['K08'] = (
    HEAD + "MEDIUM SHOT, locked-off static camera at EYE LEVEL, both figures seen from roughly the knees up. "
    + SET_AUNT + L_MORN + "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + AUNT +
    "She sits on the RED PLASTIC CHAIR in the RIGHT HALF of the frame, turned three-quarters towards the camera, "
    "her FACE FULLY VISIBLE AND CLEARLY LIT, mouth open mid-sentence, eyebrows lifted in mild surprise, and the "
    "STRAW-YELLOW BAMBOO FAN HELD STILL AND LOWERED ONTO HER LAP in her right hand, not raised, not fanning. "
    + THANG +
    "He stands at the LEFT EDGE of the frame on the brick yard just below the verandah, turned mostly away in a "
    "three-quarter angle so ONLY A SLIVER OF THE SIDE OF HIS FACE is glimpsed, mouth closed. A clear empty stretch "
    "of verandah separates them - they are NOT near enough to touch. Exactly ONE fully visible human face in the "
    "frame plus one partly turned-away head. NO other people anywhere. Two hard edges touch the frame border for "
    "stability: the plain SQUARE VERANDAH POST down the side of the frame and the horizontal line of the white "
    "wall and verandah floor across the frame. " + TAIL)

# ---------------- C09 ----------------
P['K09'] = (
    HEAD + "TIGHT CLOSE-UP OF A HAND AND A SHOULDER ONLY, locked-off static camera at EYE LEVEL. " + NOFACE +
    "CRITICAL FRAMING RULE: the picture is CROPPED LOW, BELOW THE NECK - the top of the frame cuts off well below "
    "any head, so NO head, NO chin, NO jaw, NO ear, NO hair and NO face appears in the picture at all, not even "
    "partly, not even blurred. " + SET_VER +
    "SUBJECT: a THIN SUN-TANNED MAN'S HAND holding an OLD SMALL BAR-SHAPED MOBILE PHONE of scuffed dark grey "
    "plastic pressed up and slightly back, as if against an ear that is OUTSIDE THE FRAME ABOVE; visible are only "
    "the hand, the wrist, and a patch of the SHOULDER AND UPPER SLEEVE of a creased WHITE short-sleeve shirt with "
    "a PLAIN BLACK CLOTH BAND around the upper arm. The phone's little screen is nothing but a FAINT PALE GLOWING "
    "RECTANGLE - absolutely no text, no numbers, no icons, no buttons legible on it. The THUMB is closed tight "
    "around the body of the phone, the knuckles pale with pressure. Exactly ONE hand in frame, with exactly five "
    "fingers. " + HANDSTYLE +
    "Behind and below, the sunlit brick yard and the grey concrete step edge. Two hard edges touch the frame "
    "border for stability: the horizontal concrete step edge running right across the frame and the vertical foot "
    "of the square verandah post at the side of the frame. " + L_MORN + TAIL)

# ---------------- C10 ----------------
P['K10'] = (
    HEAD + "MEDIUM CLOSE SHOT OF ONE PERSON, locked-off static camera at EYE LEVEL - upper body only, from the "
    "waist up, the head and face occupying about ONE QUARTER of the frame height in the UPPER HALF of the frame, "
    "the lower half of the frame left simple and empty. This is NOT an extreme close-up, NOT a face filling the "
    "frame. " + SET_VER + L_MORN +
    "SUBJECT - ONE SINGLE PERSON ALONE IN THE FRAME: " + THANG +
    "He SITS ON THE EDGE OF THE CONCRETE STEP, turned three-quarters towards the camera, his FACE FULLY VISIBLE "
    "AND CLEARLY LIT, HEAD BOWED LOW with the chin down towards his chest and the eyes looking down, the LARGE "
    "ROUND EYES WET AND GLOSSY WITH A CLEAR BRIGHT CATCHLIGHT in each, mouth closed, eyebrows pulled together. "
    "The old small dark-grey mobile phone lies FLAT ON HIS THIGH, its screen a faint pale glow with no text and "
    "no icons. Behind him the lime-washed WHITE wall and the square verandah post with the strip of plain white "
    "cloth. He is NOT crying out, NOT shouting, NOT covering his face. NOBODY ELSE IS IN THE PICTURE - exactly ONE "
    "human face in the entire frame, no second person, no face in the background. Two hard edges touch the frame "
    "border for stability: the vertical square verandah post down the side of the frame and the horizontal "
    "concrete step edge across the lower part of the frame. " + TAIL)

# ---------------- C11 ----------------
P['K11'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 45 degree angle onto a "
    "honey-wood table top. " + NOFACE + SET_TABLE +
    "ON THE TABLE, laid out side by side: " + GREYBOOK + ", lying OPEN at a page whose ruled lines run low down "
    "the sheet; next to it " + PAPERS + "All three ivory sheets lie OPEN AND FLAT. Also on the table, " + BILLS +
    "ONE THIN SUN-TANNED MAN'S HAND only enters the frame from the lower right, the cuff of a creased white "
    "short-sleeve shirt at the wrist: its INDEX FINGER IS PRESSED FLAT ONTO ONE RULED LINE LOW DOWN the open grey "
    "notebook, the fingertip whitened with pressure, the rest of the fingers curled in as if about to close. "
    "Exactly ONE hand in frame, with exactly five fingers. " + HANDSTYLE +
    "Nothing is torn, nothing is crushed, no fire, no money, no banknote. Two hard edges touch the frame border "
    "for stability: the near edge of the honey-wood table across the BOTTOM frame border and the vertical table "
    "leg down the side of the frame. " + L_TABLE + TAIL)

# ---------------- C12 ----------------
P['K12'] = (
    HEAD + "MEDIUM SHOT, locked-off static camera at EYE LEVEL, both figures seen from roughly the knees up. "
    + SET_LANE + L_MORN + "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + HOA +
    "She stands in the RIGHT HALF of the frame TURNED TOWARDS THE BRICK WALL, her head seen at a THREE-QUARTER "
    "ANGLE so her FACE IS CLEARLY VISIBLE AND LIT, eyebrows drawn together, mouth open mid-sentence, both hands "
    "wringing a crumpled white handkerchief at her waist. " + THANG +
    "He stands BEHIND HER in the near foreground at the LEFT, with his BACK FULLY TURNED TO THE CAMERA - only his "
    "back, his shoulders, the creased white shirt, the black cloth band on his left sleeve and the back of his "
    "head are visible. HIS FACE IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one "
    "eye. A clear gap of lane separates them - they are NOT near enough to touch, nobody is reaching, nobody is "
    "blocking the way. Exactly ONE human face is visible in the entire frame. NO other people anywhere, the lane "
    "beyond is empty. Two hard edges touch the frame border for stability: the two brick boundary walls running "
    "down the LEFT and RIGHT frame borders. " + TAIL)

# ---------------- C13 ----------------
P['K13'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 45 degree angle onto the flat "
    "top of a low brick wall. " + NOFACE + SET_WALLTOP +
    "LAID OUT ON THE BRICK LEDGE IN ONE NEAT HORIZONTAL ROW, two items together: " + GREYBOOK + ", lying closed "
    "with its black elastic band on, and beside it " + PAPERS +
    "SET APART FROM THAT ROW, pulled right out of the line and lying on its own with a WIDE CLEAR GAP OF BARE "
    "BRICK between it and the other two, is " + PINK + ". A SMALL CHIP OF BROKEN BRICK rests on one corner of the "
    "pink slip to stop it blowing away. The separation must be obvious at a glance: two things together, one "
    "thing alone. ONE THIN SUN-TANNED MAN'S HAND only enters the frame from the lower right with a creased white "
    "shirt cuff, its fingertips just leaving the edge of the pink slip. Exactly ONE hand in frame, with exactly "
    "five fingers. " + HANDSTYLE +
    "Nothing is torn, nothing is burnt, no fire, no money, no banknote. Two hard edges touch the frame border for "
    "stability: the flat top course of the brick wall running right across the frame and the vertical outer face "
    "of the wall down the side of the frame. " + L_MORN + TAIL)

# ---------------- C14 ----------------
P['K14'] = (
    HEAD + "WIDE SHOT, locked-off static camera at EYE LEVEL, no low angle, both figures visible head to toe, "
    "lower half of the frame kept relatively empty. " + SET_YARD +
    "IMPORTANT SET DETAIL: the two-leaf WOODEN GATE in the back-LEFT stands ALMOST CLOSED but swung slightly "
    "inward, so its INSIDE FACE is turned towards the camera, and on that inside face, clearly visible though "
    "small, is a ROW OF EXACTLY FIFTEEN PLAIN VERTICAL WHITE CHALK STROKES - fifteen separate upright parallel "
    "lines side by side in one even horizontal row, evenly spaced and countable, NO bundles, NO groups of four, NO "
    "diagonal stroke across them, NO crossing lines, no letters, no numbers. " + L_LATEMORN +
    "The verandah roof casts ONE NARROW BAND OF SHADOW along the raised step while the whole brick yard blazes in "
    "FULL BRIGHT SUN. STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME, DELIBERATELY REVERSED: " + KHANG +
    "He stands DOWN IN THE SUNLIT BRICK YARD, in the middle of the open yard in the LEFT-CENTRE of the frame, his "
    "whole body visible, turned three-quarters towards the camera, his FACE FULLY VISIBLE AND CLEARLY LIT IN THE "
    "SUN, mouth open mid-sentence, both hands empty and hanging at his sides. " + THANG +
    "He stands UP ON THE RAISED STEP at the RIGHT, INSIDE THE BAND OF VERANDAH SHADOW, one foot a step lower than "
    "the other, turned away at a three-quarter BACK angle so the camera sees his BACK and the back of his head - "
    "HIS FACE IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one eye. THE WHOLE "
    "WIDTH OF THE EMPTY SUNLIT YARD lies between the two men - they are FAR APART, nobody is walking towards "
    "anybody, nobody is reaching, nobody is pointing. The strip of plain white cloth on the verandah post hangs "
    "loose. Exactly ONE human face is visible in the entire frame and it belongs to the man standing in the sun. "
    "NO other people anywhere. Two hard edges touch the frame border for stability: the horizontal line of the "
    "raised step across the frame and the vertical square verandah post down the side of the frame. " + TAIL)

# ---------------- C15 ----------------
P['K15'] = (
    HEAD + "MEDIUM SHOT, locked-off static camera at EYE LEVEL, the two figures STAGGERED one behind the other, "
    "seen from roughly the knees up. " + SET_YARD + L_LATEMORN +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME, DELIBERATELY REVERSED: " + KHANG +
    "He stands DOWN IN THE SUNLIT BRICK YARD, nearer the camera, filling the RIGHT HALF of the frame, his FACE "
    "FULLY VISIBLE AND CLEARLY LIT IN THE SUN but TURNED SLIGHTLY AWAY with the eyes CAST DOWN ONTO THE BRICK "
    "PAVING, mouth open mid-sentence, hands empty at his sides. " + THANG +
    "He stands FURTHER BACK, UP ON THE RAISED STEP in the LEFT HALF of the frame INSIDE THE BAND OF VERANDAH "
    "SHADOW, turned away from the camera so that ONLY HIS SHOULDERS AND THE NAPE OF HIS NECK are seen - HIS FACE "
    "IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one eye. A clear empty stretch "
    "of sunlit brick separates them - they are NOT near enough to touch. Exactly ONE human face is visible in the "
    "entire frame. NO other people anywhere. Two hard edges touch the frame border for stability: the horizontal "
    "line of the raised step across the frame and the vertical edge of the lime-washed white wall at the side of "
    "the frame. " + TAIL)

# ---------------- C16 ----------------
P['K16'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 45 degree angle onto the pale "
    "grey CONCRETE SURFACE of the verandah step. " + NOFACE +
    "SET: the smooth pale grey concrete of the verandah step, its near edge rounded and slightly chipped, the "
    "sunlit red-orange brick yard softly out of focus beyond, and the whitewashed foot of a square verandah post "
    "at one side. SUBJECT: lying flat and smoothed out on the concrete is " + PINK + ", pressed perfectly flat "
    "with its corners down. ONE MAN'S HAND ONLY enters the frame FROM ABOVE - a pale hand with a DARK NAVY "
    "long-sleeve cuff - and it STOPS IN MID-AIR A CLEAR DISTANCE SHORT OF THE PAPER, hovering above the concrete "
    "with the fingers half open, NOT touching the slip, NOT touching the ground, not picking anything up. There "
    "is a visible gap of empty concrete between the fingertips and the edge of the paper. STRICT RULE: there is "
    "EXACTLY ONE HAND in the whole picture - no second hand anywhere, nothing for it to touch. Exactly five "
    "fingers. " + HANDSTYLE +
    "Nothing is torn, nothing is burnt, no fire, no money, no banknote. Two hard edges touch the frame border for "
    "stability: the horizontal concrete step edge running right across the frame and the vertical foot of the "
    "square verandah post at the side of the frame. " + L_LATEMORN + TAIL)

# ---------------- C17 ----------------
P['K17'] = (
    HEAD + "MEDIUM SHOT, locked-off static camera at EYE LEVEL, the two figures STAGGERED one behind the other, "
    "seen from roughly the knees up. " + SET_YARD + L_LATEMORN +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME, DELIBERATELY REVERSED: " + KHANG +
    "He stands DOWN IN THE SUNLIT BRICK YARD, nearer the camera, filling the RIGHT HALF of the frame, STANDING UP "
    "STRAIGHT AND SQUARE with his head level and his chin DOWN in a single clear nod towards the step, his FACE "
    "FULLY VISIBLE AND CLEARLY LIT IN THE SUN, mouth open mid-sentence, hands empty at his sides. " + THANG +
    "He stands FURTHER BACK, UP ON THE RAISED STEP in the LEFT HALF of the frame INSIDE THE BAND OF VERANDAH "
    "SHADOW, turned away at a three-quarter BACK angle so the camera sees his BACK and the back of his head - HIS "
    "FACE IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one eye. A clear empty "
    "stretch of sunlit brick separates them - they are NOT near enough to touch, nobody is pointing. Exactly ONE "
    "human face is visible in the entire frame. NO other people anywhere. Two hard edges touch the frame border "
    "for stability: the horizontal line of the raised step across the frame and the vertical square verandah post "
    "down the side of the frame. " + TAIL)

# ---------------- C18 ----------------
P['K18'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 45 degree angle onto a "
    "honey-wood table top. " + NOFACE + SET_TABLE +
    "SUBJECT: " + NOTEBOOK + ", lying OPEN AND FACE-UP ON ITS SPINE so the stitched gutter runs across the frame, "
    "and in that gutter a line of RAGGED SAW-TOOTHED PAPER STUBS left from sheets taken out long ago. " + PAPERS +
    "ONE MAN'S HAND ONLY enters the frame from the upper right - a pale hand with a DARK NAVY long-sleeve cuff - "
    "and it HOLDS THE THREE IVORY SHEETS OPENED FLAT AND LAID GENTLY AGAINST THE GUTTER OF THE NOTEBOOK, so that "
    "the RAGGED SAW-TOOTHED LEFT EDGE OF THE SHEETS SITS EXACTLY AGAINST THE MATCHING SAW-TOOTHED STUBS in the "
    "spine, the two torn edges visibly fitting together tooth for tooth, and the palm SMOOTHS THEM FLAT. Nothing "
    "is glued, nothing is stapled, nothing is torn, nothing is bent, nothing is damaged, no tool, no tape, no "
    "fire. Exactly ONE hand in frame, with exactly five fingers. " + HANDSTYLE +
    "Two hard edges touch the frame border for stability: the near edge of the honey-wood table across the BOTTOM "
    "frame border and the vertical table leg down the side of the frame. " + L_TABLE + TAIL)

# ---------------- C19 ----------------
P['K19'] = (
    HEAD + "WIDE SHOT, locked-off static camera at EYE LEVEL, no low angle, both figures visible head to toe, "
    "lower half of the frame kept relatively empty. " + SET_YARD + L_LATEMORN +
    "A WARM, RELIEVED, ALMOST CHEERFUL MOMENT - the brightest, most open frame of the film. STAGING - ONLY TWO "
    "PEOPLE IN THE WHOLE FRAME: " + AUNT +
    "She stands IN THE MIDDLE OF THE SUNLIT BRICK YARD, her whole body visible, turned three-quarters towards the "
    "camera, her FACE FULLY VISIBLE AND CLEARLY LIT with a firm warm open expression, mouth open mid-sentence, "
    "chin lifted, and the STRAW-YELLOW BAMBOO FAN HELD LOW IN HER RIGHT HAND AIMED DOWN AT THE BRICK PAVING, not "
    "raised, NOT pointed at any person. " + KHANG +
    "He stands at the RIGHT EDGE of the frame, HALF A STEP BACK as if he has just given ground, his head turned so "
    "that his face is seen at a THREE-QUARTER ANGLE - a cold narrow-eyed profile-ish view, mouth closed, hands "
    "empty at his sides. A wide empty stretch of sunlit brick separates them - they are NOT near enough to touch. "
    "TWO people only, TWO faces only in the whole picture: one fully visible, one at three-quarters. NO other "
    "people anywhere - no third person, nobody on the step, nobody in the doorway, nobody at the gate, no face in "
    "any window. Two hard edges touch the frame border for stability: the horizontal line of the raised step "
    "across the frame and the vertical square verandah post down the side of the frame. " + TAIL)

# ---------------- C20 ----------------
P['K20'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 45 degree angle onto a "
    "honey-wood table top. " + NOFACE + SET_TABLE +
    "ON THE TABLE: " + ENVELOPES + ". Beside the stack lies " + NOTEBOOK + ", lying OPEN AND FACE-UP. TWO HANDS, "
    "FAR APART: an OLDER WOMAN'S HAND with a pale brown small-floral sleeve enters from the FAR side and rests "
    "flat on top of the stack of envelopes, squaring up their edges; a THIN SUN-TANNED HAND with a creased white "
    "shirt cuff enters from the NEAR side at the opposite corner of the table, fingertips at the edge of the open "
    "notebook. A WIDE EMPTY STRETCH OF BARE WOOD lies between the two hands - THEY ARE FAR APART AND DO NOT TOUCH, "
    "nothing is being passed from one to the other. Each hand has exactly five fingers. " + HANDSTYLE +
    "ABSOLUTE RULE: no money, NO BANKNOTE, no coins, no cash of any kind is visible anywhere, nothing is sticking "
    "out of any envelope, and NO PRINTED FACE OF A PERSON appears on any piece of paper. Two hard edges touch the "
    "frame border for stability: the near edge of the honey-wood table across the BOTTOM frame border and the "
    "vertical table leg down the side of the frame. " + L_TABLE + TAIL)

# ---------------- C21 ----------------
P['K21'] = (
    HEAD + "WIDE SHOT, locked-off static camera at EYE LEVEL, no low angle, both figures visible head to toe, "
    "lower half of the frame kept relatively empty. " + SET_YARD +
    "IMPORTANT SET DETAIL: the two-leaf WOODEN GATE in the back-LEFT stands PARTLY OPEN, swung inward so that the "
    "INSIDE FACE of the near gate leaf is turned towards the camera, and on that inside face, clearly visible "
    "though small, is a ROW OF EXACTLY FIFTEEN PLAIN VERTICAL WHITE CHALK STROKES - fifteen separate upright "
    "parallel lines side by side in one even horizontal row, evenly spaced and countable, NO bundles, NO groups of "
    "four, NO diagonal stroke across them, NO crossing lines, no letters, no numbers. Through the gap of the open "
    "gate there is nothing but a BRIGHT EMPTY STRIP OF SUNLIT EARTH LANE - NOT ONE PERSON out there, no crowd, no "
    "onlookers, no vehicle. " + L_NOON +
    "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + DUNG +
    "He has stepped INSIDE and now stands IN THE MIDDLE OF THE SUNLIT BRICK YARD in the RIGHT-CENTRE of the frame, "
    "his whole body visible, turned three-quarters towards the camera, his FACE FULLY VISIBLE AND CLEARLY LIT, "
    "chin level, mouth open mid-sentence, calm and matter-of-fact; the flat black leather case is tucked under his "
    "LEFT armpit and HIS THIN GOLD-RIMMED READING GLASSES HAVE BEEN TAKEN OFF AND ARE HELD FOLDED IN HIS FREE "
    "HAND, so his eyes are bare. " + THANG +
    "He stands at the LEFT EDGE of the frame, turned away in a three-quarter BACK angle so the camera sees his "
    "BACK and the back of his head - HIS FACE IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT, not in "
    "profile, not one eye. A wide empty stretch of sunlit brick separates the two men - they are NOT near enough "
    "to touch, nobody is blocking anybody. Exactly ONE human face is visible in the entire frame. Two hard edges "
    "touch the frame border for stability: the horizontal line of the raised step across the frame and the open "
    "wooden gate leaf running down the frame. " + TAIL)

# ---------------- C22 ----------------
P['K22'] = (
    HEAD + "MEDIUM SHOT, locked-off static camera at EYE LEVEL, both figures seen from roughly the knees up. "
    + SET_YARD + L_NOON + "STAGING - ONLY TWO PEOPLE IN THE WHOLE FRAME: " + DUNG +
    "He stands in the RIGHT HALF of the frame on the sunlit brick yard, turned three-quarters towards the camera, "
    "his FACE FULLY VISIBLE AND CLEARLY LIT, chin level, mouth open mid-sentence, perfectly calm; HIS THIN "
    "GOLD-RIMMED READING GLASSES ARE BACK ON low down his nose, and the FLAT BLACK LEATHER CASE is now HELD IN "
    "BOTH HANDS IN FRONT OF HIM AND OPENED, showing nothing inside but the edges of red and pink folded card-paper "
    "documents - no readable writing, no stamp, no seal, no emblem, no money. " + THANG +
    "He stands at the LEFT EDGE of the frame, turned mostly away in a three-quarter angle so ONLY A SLIVER OF THE "
    "SIDE OF HIS FACE is glimpsed, mouth closed, eyes towards the open case. A clear empty stretch of sunlit brick "
    "separates them - they are NOT near enough to touch, nobody is handing anything over, nobody is pointing. "
    "Exactly ONE fully visible human face in the frame plus one partly turned-away head. NO other people anywhere. "
    "Two hard edges touch the frame border for stability: the vertical square verandah post down the side of the "
    "frame and the horizontal line of the raised step across the frame. " + TAIL)

# ---------------- C23 ----------------
P['K23'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera looking down at about a 45 degree angle onto a "
    "honey-wood table top. " + NOFACE + SET_TABLE +
    "SUBJECT: " + SIGNPAPER + ". The two empty ruled lines, one above the other, are the clear centre of the "
    "picture. ONE MAN'S HAND ONLY enters the frame from the upper right - a pale hand with a DARK NAVY "
    "long-sleeve cuff - holding a plain blue ballpoint pen, with THE TIP OF THE PEN JUST SET DOWN ON THE UPPER OF "
    "THE TWO EMPTY LINES, leaving one short fresh stroke of blue ink there; the LOWER LINE IS STILL COMPLETELY "
    "EMPTY AND UNTOUCHED. STRICT RULE: there is EXACTLY ONE HAND in the whole picture - no second hand anywhere, "
    "no other arm, nothing being passed. Exactly five fingers. " + HANDSTYLE +
    "The ink stroke is only a stroke: no readable letters, no words, no numbers, no name, no stamp, no seal, no "
    "official crest. Nothing is torn, nothing is folded, no fire. Two hard edges touch the frame border for "
    "stability: the near edge of the honey-wood table across the BOTTOM frame border and the vertical table leg "
    "down the side of the frame. " + L_TABLE + TAIL)

# ---------------- C24 ----------------
P['K24'] = (
    HEAD + "TIGHT OBJECT CLOSE-UP, locked-off static camera at EYE LEVEL, square on to the wood. " + NOFACE +
    GATE_IN +
    "SUBJECT - TWO SEPARATE ROWS OF CHALK MARKS, ONE ABOVE THE OTHER, WITH A CLEAR BARE GAP ABOUT A HAND SPAN DEEP "
    "BETWEEN THEM. THE UPPER ROW: EXACTLY FIFTEEN white chalk strokes - count them: one, two, three, four, five, "
    "six, seven, eight, nine, ten, eleven, twelve, thirteen, fourteen, fifteen - all of them OLD, DULLED AND "
    "DUSTY, filling the whole width of the plank face with no space left at its end. THE LOWER ROW: EXACTLY ONE "
    "single stroke, BRIGHT BRAND-NEW WHITE and much crisper than the row above, standing ALONE AT THE LEFT-HAND "
    "START of the lower row with the whole rest of that lower row still BARE EMPTY WOOD waiting. Between the two "
    "rows the plank is completely bare. " + CHALK_HOW +
    "A little fresh chalk dust is falling and scattered on the wood below the new stroke. ONE THIN SUN-TANNED "
    "MAN'S HAND only enters the frame from the LOWER RIGHT, holding a short stub of white chalk, the fingertips "
    "just leaving the bottom of the new lower stroke; the cuff of a creased white short-sleeve shirt shows at the "
    "wrist. Exactly ONE hand in frame, with exactly five fingers. " + HANDSTYLE +
    "At one side the gate leaves stand OPEN WIDER than before, showing a BROAD BRIGHT STRIP OF SUNLIT EARTH LANE "
    "beyond with NOT ONE PERSON in it - no crowd, no onlookers, no vehicle, nobody at all. Nothing is torn, "
    "nothing is burnt, no fire. Two hard edges touch the frame border for stability: the black iron hinge strap "
    "running across the frame and the vertical outer edge of the gate leaf down the side of the frame. " + L_NOON
    + TAIL)

assert len(P) == 24, len(P)

# ===================== LOP BO CUC TAP 4 (LuatBoCuc_Tap4.md) =====================
import bocuc_tap4 as BC

_LIGHTS = [L_DAWN, L_MORN, L_LATEMORN, L_NOON, L_ROOM, L_TABLE]
_bao = []
for k in sorted(P):
    t = P[k]
    # 0. bo cau may quay chung o dau lenh (no cai nhau voi khoi bo cuc moi)
    i = len(HEAD)
    j = [p for p in (t.find('CRITICAL RULE', i), t.find('SET - ', i)) if p > 0]
    assert j, k
    t = t[:i] + 'Locked-off static camera, no camera movement, no zoom. ' + t[min(j):]
    # 1. doi mat nen cho K18 / K20 truoc (con dung SET_TABLE)
    for find, rep in BC.DOI_NEN.get(k, []):
        if find == '__SET_TABLE__':
            find = SET_TABLE
        assert find in t, (k, find[:50])
        t = t.replace(find, rep)
    # 2. thay khoi anh sang cu bang moc gio rieng cua canh
    n = 0
    for L in _LIGHTS:
        if L in t:
            t = t.replace(L, BC.LIGHT[k])
            n += 1
    if n == 0:
        t = t.rstrip() + ' ' + BC.LIGHT[k]
    # 3. bo canh quay sau gay thua
    for find, rep in BC.GIAU_MAT.get(k, []):
        assert find in t, (k, 'GIAU_MAT')
        t = t.replace(find, rep)
    # 4. chen khoi bo cuc ba lop ngay truoc TAIL
    assert t.count(TAIL) == 1, k
    t = t.replace(TAIL, BC.B[k] + TAIL)
    P[k] = t
    _bao.append('%s light=%d' % (k, n))

for k in sorted(P):
    one = ' '.join(P[k].split())
    with io.open(os.path.join(OUT, k + '.txt'), 'w', encoding='utf-8') as f:
        f.write(one)
with io.open(os.path.join(OUT, '_kq.txt'), 'w', encoding='utf-8') as f:
    for k in sorted(P):
        f.write('%s %d ky tu\n' % (k, len(' '.join(P[k].split()))))
