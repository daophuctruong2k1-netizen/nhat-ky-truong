# -*- coding: utf-8 -*-
"""Sinh 24 lenh anh K01-K24 cho SO TANG Tap 5 'DOC TEN' + 1 lenh anh ho so BAC TRUONG HO.

Nguon: KichBan_Tap5.md (bang mo ta anh) + bible.json + LuatBoCuc_Tap4.md.
Chay:  python build_prompts_tap5.py   -> ghi prompt/tap5/K01.txt .. K24.txt + HoSo_BacTruongHo.txt
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'prompt', 'tap5')
os.makedirs(OUT, exist_ok=True)

# ===================== KHOI CHUNG =====================
HEAD = ("A gentle fictional animated short film. No violence, no physical contact, no weapons, nobody touching "
        "anybody, nobody pointing at anybody, nobody shouting. Locked-off static camera, no camera movement, "
        "no zoom. ")

NOFACE = ("CRITICAL RULE - NOT ONE HUMAN FACE ANYWHERE IN THE FRAME: no face, no head, no portrait, no photograph "
          "of a person, no person in the background, not even blurred or partial. Only hands and objects are "
          "visible. ")

HANDLOCK = ("HAND STYLE LOCK - VERY IMPORTANT: every hand in this picture is a CARTOON HAND belonging to the same "
            "3D stylised clay-like animated film as the characters - smooth matte clay-like skin with NO pores, NO "
            "skin texture, no visible veins, no hair, no wrinkled knuckle detail, NO FINGERNAILS drawn at all and "
            "absolutely no glossy or manicured nails, simplified rounded cartoon fingers of even thickness, soft "
            "cel-like shading. It must NOT look like a photograph of a real hand, NOT realistic skin, NOT a "
            "live-action hand - exactly the same degree of stylisation as the characters' faces. ")

NOPAPERTEXT = ("STRICT PAPER RULE: on every piece of paper in this frame only RULED LINES, FOLD CREASES, PAPER GRAIN "
               "and INK SMUDGES are visible - COMPLETELY ILLEGIBLE, not one readable letter, not one number, no "
               "Vietnamese writing, no diacritics, no stamp, no seal, no printed face of a person, and NO BANKNOTE "
               "or money of any kind anywhere. ")

COLOUR = ("COLOUR AND BRIGHTNESS LOCK: bright cheerful daylight grade, overall average brightness lifted to 132-140 "
          "out of 255, midtone saturation pushed slightly so brick reds and straw yellows pop while skin stays "
          "natural, LIFTED BLACKS with the black point raised 5-10 and readable detail kept inside every shadow, no "
          "crushed blacks, no blown highlights, no global yellow-orange cast, walls and ground clearly sunlit, "
          "narrow palette: warm earth tones (clay brown, brick red, straw yellow, ivory) for the family side, cool "
          "ink-blue and charcoal ONLY on Khang, dark indigo-black and ivory ONLY on the clan elder, neutral warm "
          "pale blue and tan on the creditor. At least 20% of the frame reads as a bright white or cream mass. "
          "The frame as a whole stays bright - do NOT darken the scene for mood. ")

RENDER = ("3D STYLIZED CARTOON RENDER: smooth matte clay-like skin with NO pores and no skin texture, large stylised "
          "cartoon eyes, simplified rounded cartoon features and proportions, soft cel-like cartoon shading, soft "
          "diffused shadows, clearly a drawn animated character, NOT photorealistic, NOT a photograph, NOT realistic "
          "skin, animated movie look. Vertical 9:16 portrait aspect ratio, rendered at least 1530x2720. ABSOLUTELY "
          "NO text, no letters, no numbers, no Vietnamese writing anywhere in the frame, no signage, no price "
          "boards, no subtitles, no watermark, no logo. Consistent shadow direction, correct scale, nothing "
          "floating, hands with exactly five fingers, no touching hands. ")

TAIL = COLOUR + RENDER

# ===================== ANH SANG - 6 MOC =====================
L_DAWN = ("LIGHT LOCK - FIRST GREY LIGHT BEFORE SUNRISE: cool pale dawn light of about 5500 Kelvin coming from the "
          "UPPER LEFT, no direct sun yet, a thin layer of cold MIST beyond the gate so everything far away reads "
          "pale milky white and almost colourless, shadows VERY LONG, very soft and faintly blue, stretching away "
          "to the WEST, the wood lit by flat even skylight and still DAMP WITH DEW so the grain holds a dull sheen. "
          "Silvery, pale and COLD - and still BRIGHT overall, NOT a dark night frame, NOT golden-orange. ")

L_EARLY = ("LIGHT LOCK - LOW EARLY MORNING SUN JUST CLEARING THE ROOFS: warm 3800 Kelvin sunlight raking in almost "
           "horizontally from the UPPER LEFT, LONG shadows stretching far across the ground to the RIGHT, the tops "
           "of walls and roof tiles catching a warm rim of light while the lower ground is still in cool soft "
           "shade, a THIN RIBBON OF KITCHEN SMOKE drifting beyond the back wall. Bright and clear, warm but with NO "
           "heavy orange cast. ")

L_MORN = ("LIGHT LOCK - CLEAR MID-MORNING SUN CLIMBING HIGHER: bright neutral daylight from the UPPER LEFT at a "
          "medium-high angle, shadows SHORTENING and angled to the RIGHT with crisp but still soft edges, ONE LARGE "
          "GLARING WHITE PATCH thrown across the lime-washed wall, the sky clean bright pale blue with a few thin "
          "high clouds, the far distance slightly hazy and pale. Fresh, clear and neutral - NOT golden, NOT misty. ")

L_NEAR = ("LIGHT LOCK - HARSH LATE-MORNING SUN CLOSE TO MIDDAY: strong almost white sunlight from high up on the "
          "LEFT, shadows PULLED IN TIGHT almost under everything, the brick ground glaring hot, the air over it "
          "shimmering faintly with heat, the far background bleached pale and hazy by the glare. Detail still "
          "readable inside every shadow. ")

L_NOON = ("LIGHT LOCK - FULL VERTICAL NOON SUN: hard white light coming almost straight down and only slightly from "
          "the LEFT, shadows shrunk to SMALL TIGHT POOLS directly beneath each object, the verandah roof throwing "
          "ONE CLEAN BAND OF SHADE that falls exactly across the raised concrete step, highlights bright and crisp, "
          "the distant lane and sky bleached almost white with glare and heat haze. Strong contrast, but readable "
          "detail is kept inside every shadow. ")

L_NOONSHADE = ("LIGHT LOCK - DEEP VERANDAH SHADE AT FULL NOON: the subject sits entirely inside the ONE COOL DEEP "
               "BAND OF SHADE thrown by the verandah roof, lit only by soft blue-grey bounced light, clearly and "
               "visibly DARKER and COOLER than the blazing yard - while just beyond it the open brick yard burns "
               "white with vertical noon sun and heat haze. THE CONTRAST BETWEEN SHADE AND OPEN SUN IS THE POINT OF "
               "THE FRAME: noon in the shade and noon in the open must read as TWO COMPLETELY DIFFERENT THINGS. "
               "Shade kept soft and fully readable, never black. ")

L_INSHADE_ROOM = ("LIGHT LOCK - INSIDE THE COOL MAIN ROOM AT FULL NOON: the room is in soft cool shade lit only by "
                  "daylight bouncing in through the open doorway at the LEFT, clearly DARKER and COOLER than the "
                  "blazing yard, while through that doorway a hard blinding panel of white noon sun lies on the "
                  "bricks outside. Noon indoors and noon outdoors read as TWO COMPLETELY DIFFERENT THINGS. No lamp "
                  "is switched on. Shade soft and fully readable, never black. ")

L_GOLD = ("LIGHT LOCK - LATE AFTERNOON GOLDEN LIGHT: warm 3200 Kelvin sun raking in low from the UPPER LEFT, the "
          "lime-washed walls turned warm ORANGE-CREAM, LONG soft shadows stretching away to the EAST, dust and thin "
          "incense smoke catching the light as visible beams, the far lane glowing pale amber. Warm and golden but "
          "still BRIGHT and clearly readable, NOT dim, NOT an evening or night frame. ")


def surf(bucket, direction):
    return bucket + "LIGHT ON THE SURFACE: the light falls " + direction + " "


# ===================== BOI CANH =====================
S_GATE = ("SET - the INSIDE FACE of the two-leaf WOODEN GATE of the village house, seen from inside the yard: "
          "weathered pale grey-brown planks with strong visible grain and old nail heads filling almost the whole "
          "frame, a plain black IRON HINGE STRAP bolted across the planks, and at one side a narrow gap where the "
          "gate leaves do not quite meet, showing a bright strip of the sunlit earth lane outside. ")

S_ROOM = ("SET - the MAIN ROOM of the village house: LIME-WASHED WHITE walls, pale patterned cement floor tiles, "
          "one tall OPEN DOORWAY at the LEFT EDGE OF THE FRAME leading out to the sunlit brick yard and flooding "
          "the left side of the room with bright daylight, one window with a pale blue wooden shutter on the right. "
          "In the middle of the room stands a plain LIGHT HONEY-WOOD RECTANGULAR TABLE with four low stools. "
          "Against the back wall at the CENTRE-RIGHT stands a plain household altar table, SOFT AND OUT OF FOCUS, "
          "holding a white-and-blue porcelain incense bowl, a small vase of yellow chrysanthemums and a plain "
          "light-wood picture frame TURNED AT AN ANGLE AND SO STRONGLY OUT OF FOCUS THAT ITS SURFACE READS ONLY AS "
          "A PALE BLURRED RECTANGLE - no face, no portrait and no photograph of a person is visible or "
          "recognisable anywhere in this frame. A STRIP OF WHITE CLOTH is tied around one verandah post seen "
          "through the doorway. No dark heavy furniture, no carved wood, no brass. ")

S_TABLE = ("SET - the top of the plain LIGHT HONEY-WOOD RECTANGULAR TABLE in the main room of the village house, "
           "its pale warm grain and worn corners filling the frame, with the lime-washed white wall, the pale "
           "patterned cement floor tiles and one low wooden stool softly out of focus beyond it. ")

S_ALTAR = ("SET - the top of the plain household ALTAR TABLE against the lime-washed white back wall of the main "
           "room: a WHITE-AND-BLUE PORCELAIN INCENSE BOWL filled with pale ash, a small vase of yellow "
           "chrysanthemums, and behind them a plain light-wood PICTURE FRAME standing at an angle and SO STRONGLY "
           "OUT OF FOCUS THAT ITS SURFACE READS ONLY AS A PALE BLURRED RECTANGLE - no face, no portrait and no "
           "photograph of a person is visible or recognisable anywhere in this frame. ")

S_YARD = ("SET - the front yard of a single-storey Vietnamese village house: PALE RED-ORANGE BRICK PAVING across "
          "the whole yard, a LIME-WASHED WHITE house wall at the BACK-RIGHT with an open dark-wood front door, a "
          "RAISED CONCRETE STEP about 40 cm high running along the front of the house with two plain square "
          "verandah posts holding a brown-tiled verandah roof, a STRIP OF WHITE CLOTH tied to one post, and a low "
          "whitewashed boundary wall at the BACK-LEFT with a two-leaf WOODEN GATE. A ROW OF RED PLASTIC CHAIRS is "
          "set out along the wall and a LINE OF SANDALS is left in pairs at the edge of the step - but THERE IS NOT "
          "ONE PERSON sitting in them and not one extra person anywhere. Two pots of bright green leaves beside the "
          "door. NO dark wood furniture, no brass, no heavy carving, no well. The yard is ONE single undivided "
          "space. ")

S_LANE = ("SET - the brick front yard of the village house looking OUT through the two-leaf WOODEN GATE standing "
          "half open, to the earth LANE of the village beyond: a straw stack, a bicycle leaning against a low wall, "
          "a vegetable bed, a bare concrete electricity pole with a sagging wire, and the brown-tiled roof of a "
          "neighbour's house rising behind the boundary wall. THERE IS NOT ONE PERSON in the lane and not one extra "
          "person anywhere. ")

S_PLINTH = ("SET - the low RED BRICK PLINTH at the foot of the gate pillar of the village house, its rough "
            "red-orange bricks and crumbling mortar joints filling the frame, with the weathered planks of the "
            "half-open wooden gate and a slice of the bright earth lane softly out of focus beyond. ")

S_CHUM = ("SET - the lid of a big brown GLAZED EARTHENWARE WATER JAR standing in the brick yard, its dark brown "
          "glossy glazed surface filling the frame like a low round table, the shoulder and one handle of the jar "
          "at the frame edge, with the pale brick paving and the lime-washed wall softly out of focus beyond. ")

S_CHAIR = ("SET - the seat of a RED PLASTIC CHAIR standing on the raised concrete step under the verandah of the "
           "village house, its glossy bright red moulded surface filling the frame, with the lime-washed white "
           "wall, the verandah post and a hard strip of blinding noon sun on the brick yard softly out of focus "
           "beyond. ")

S_VERANDAH = ("SET - the raised CONCRETE STEP and VERANDAH of the village house: two plain square verandah posts "
              "holding a brown-tiled roof, a STRIP OF WHITE CLOTH tied around the near post, the lime-washed white "
              "wall behind, a row of RED PLASTIC CHAIRS and a line of sandals left in pairs along the step - and "
              "NOT ONE PERSON sitting in them. Beyond the step the open brick yard burns white in the noon sun. ")

# ===================== NHAN VAT =====================
THANG = ("THANG, the younger brother, 35. SILHOUETTE FIRST: rounded soft outline, round sloping shoulders drawn "
         "inward, thin wiry frame, head carried slightly forward and chin lowered, no sharp edge anywhere on the "
         "body. Face: soft round jaw, full cheeks gone slightly hollow from exhaustion, LARGE ROUND EYES OVERSIZED "
         "FOR THE FACE with wet glossy irises and a clear bright CATCHLIGHT in each eye, dark circles under the "
         "eyes, soft rounded eyebrows, slightly parted lips. Short plain black hair, unkempt. Warm tanned village "
         "skin. Wearing a CREASED RUMPLED WHITE short-sleeve shirt with a soft rounded collar, faded pale "
         "clay-brown trousers, plain brown plastic sandals. IMPORTANT: there is NO black cloth band on his sleeve "
         "any more - both sleeves are plain white. ")

KHANG = ("KHANG, the eldest brother, 46. SILHOUETTE FIRST: TRIANGULAR build, POINTED SHOULDERS sloping sharply "
         "downward and outward into hard angular points, long neck, torso tapering to a narrow waist, bolt upright "
         "closed posture with the CHIN TILTED UP. Face: INVERTED-TRIANGLE face with a wide forehead and a narrow "
         "POINTED CHIN, thin HIGH-ARCHED eyebrows slanting sharply upward, NARROW ELONGATED half-lidded cold eyes, "
         "THIN TIGHT LIPS, high flat cheekbones, black hair combed flat with a hard straight side part, "
         "clean-shaven, pale indoor skin clearly paler than Thang. Wearing an INK-BLUE DARK NAVY long-sleeve dress "
         "shirt with a SHARP POINTED COLLAR and HARD ANGULAR SHOULDER SEAMS TUCKED INTO charcoal-grey trousers with "
         "a thin black belt, dark polished leather shoes. THE SHIRT IS DEEPLY CREASED AND RUMPLED, no longer "
         "pressed, the collar slightly bent - a man who has been up all night. No cloth band on either sleeve. His "
         "colour stays ABSOLUTELY COLD - ink-blue and charcoal grey only, NOT ONE WARM COLOUR anywhere on him, not "
         "even an accessory. ")

HOA = ("HOA, the younger brother's wife, 39. SILHOUETTE FIRST: rounded soft outline, round shoulders, slightly "
       "stout, head tilted to one side when she speaks, hands held together at her waist. Face: round kind face "
       "with a soft jaw, tired eyes with a visible catchlight, soft eyebrows, hair pulled back in a LOW BUN. Warm "
       "tanned skin, no makeup. Wearing a faded CLAY-BROWN long-sleeve soft cotton blouse, plain dark trousers, "
       "brown plastic sandals. IMPORTANT: her head is BARE - there is NO white cloth tied around her head any "
       "more. ")

BACO = ("THE GREAT-AUNT of the clan, 63. SILHOUETTE FIRST: short and round, round sloping shoulders, plump, "
        "standing with her feet apart. Face: round full face, deep smile lines, round open eyes, short grey-black "
        "hair, warm open expression. Wearing a PALE BROWN SMALL-FLORAL pyjama-style house set, brown plastic "
        "sandals, her head BARE with no cloth tied over it. She carries a STRAW-YELLOW WOVEN PALM-LEAF FAN - the "
        "ONE blazing warm accent of the whole frame. ")

DUNG = ("ONG DUNG, the moneylender from the district market, 51. SILHOUETTE FIRST: BLOCKY RECTANGULAR build, "
        "shoulders perfectly LEVEL and square with no slope and no points, thick heavy torso of even width, slight "
        "round belly, short neck, standing with his feet apart and a LOW CENTRE OF GRAVITY. Face: SQUARE BROAD face "
        "with a wide heavy JAW, full cheeks, thin straight horizontal eyebrows, small narrow crinkled eyes that "
        "look kind but are not smiling, broad flat nose, calm closed mouth. Short neat salt-and-pepper hair, "
        "clean-shaven, sun-tanned skin. READING GLASSES WITH THIN GOLD METAL FRAMES worn low on his nose. Wearing a "
        "PALE BLUE CHECKED short-sleeve shirt worn LOOSE OUTSIDE light warm-grey trousers, brown leather sandals, a "
        "FLAT BLACK LEATHER DOCUMENT CASE tucked under his LEFT ARMPIT. No cloth band - he is not family. ")

TAM = ("ONG TAM, the old neighbour, 71. SILHOUETTE FIRST: soft ROUNDED outline, thin and spare, round sloping "
       "shoulders, a slight stoop, no sharp edge anywhere on him. Face: thin kind weathered face, deep crow's feet, "
       "soft round eyes with a catchlight, sparse grey hair, a few days of white stubble, mouth slightly open as he "
       "speaks. Wearing a faded CLAY-BROWN loose button shirt, dark cotton trousers rolled at the ankle, a "
       "BLACK-AND-WHITE CHECKED SCARF slung over one shoulder, brown plastic sandals. ")

TRUONGHO = ("THE CLAN ELDER, 68 - a minor character, NOT a villain, never angry, never shouting. SILHOUETTE FIRST: "
            "upright NARROW TRAPEZOID build, shoulders level but NARROW, a long straight back held stiffly upright, "
            "his weight leaning onto a POLISHED BAMBOO CANE held in his RIGHT HAND. Face: LONG THIN face, high flat "
            "cheekbones, deep vertical lines beside the mouth, THIN WHITE eyebrows, short WHITE hair cropped close "
            "to the skull, small steady eyes with a clear catchlight, NO SMILE. Weathered sun-browned skin. Wearing "
            "a DARK INDIGO-BLACK traditional Vietnamese long tunic worn open over an IVORY-WHITE collarless shirt, "
            "IVORY-WHITE loose cloth trousers, brown plastic sandals, and carrying a CONICAL PALM-LEAF HAT in his "
            "LEFT HAND. THE POLISHED BAMBOO CANE IN HIS RIGHT HAND IS HIS IDENTIFYING PROP AND MUST BE IN THE "
            "FRAME. His colour is dark indigo-black and ivory white only. ")

# ===================== DAO CU =====================
SO_NAU = ("an A5 NOTEBOOK with a worn BROWN-EARTH paper-board cover and a visibly SAW-TOOTHED STITCHED PAPER SPINE, "
          "its ivory ruled pages showing faint ruled column lines and loops of dark ink only")

SO_BAC = ("an older, fatter notebook with a FADED SILVER-GREY paper cover, its yellowed pages showing old ruled "
          "columns and faded ink only")

BA_TO = ("THREE IVORY-COLOURED SHEETS OF PAPER already fitted back into the saw-toothed spine of the notebook, the "
         "torn saw-tooth edge of each sheet matching exactly into the saw-toothed paper grain of the spine - they "
         "are WHOLE AND MENDED, nothing is torn, nothing is being removed, nothing is damaged")


def layers(fg, bg, strongline, third, focus, counterweight, shot):
    return ("COMPOSITION AND DEPTH - FOLLOW THIS EXACTLY, IT MATTERS AS MUCH AS THE SUBJECT. " + shot + " "
            "THE FRAME MUST READ AS THREE SEPARATE DEPTH LAYERS, EACH GRADED DIFFERENTLY. FOREGROUND LAYER: " + fg +
            " It occupies roughly 8-18% of the picture area hard against the frame edge, it is 18-30 brightness "
            "units DARKER than the subject, and it is slightly out of focus. MIDGROUND LAYER: the subject itself - "
            "the SHARPEST layer, the MOST SATURATED layer and the best lit. BACKGROUND LAYER: " + bg +
            " The background MUST VISIBLY RECEDE: desaturate it by 10-18% compared with the subject, make it 8-15 "
            "brightness units BRIGHTER and paler, slightly soft, with a thin veil of atmospheric haze between it "
            "and the subject. THE THREE LAYERS MUST NOT SHARE THE SAME SATURATION - the far layer is visibly washed "
            "out and silvery while the subject keeps full colour. This is a deep frame, not a flat pasted-on "
            "backdrop. HORIZON: the strongest horizontal line in the frame - " + strongline + " - sits " + third +
            ". IT MUST NOT RUN ACROSS THE MIDDLE OF THE FRAME. PLACEMENT AND BALANCE: the subject is NOT in the "
            "middle of the frame - its centre of interest (" + focus + ") sits on the " + counterweight +
            " NOT ONE EXTRA PERSON in any of the three layers - the background shows the life of the village "
            "through OBJECTS ONLY, never through people. ")


def bal(side, mass):
    other = 'RIGHT' if side == 'LEFT' else 'LEFT'
    return (side + " THIRD LINE, about one third of the way across the frame. A heavier dark mass - " + mass +
            " - is placed on the " + other + " side so the visual weight of the whole picture still balances about "
            "the centre.")


UP = "ABOUT ONE THIRD DOWN FROM THE TOP of the frame"
DOWN = "ABOUT TWO THIRDS DOWN the frame"

EDGES = "Two hard edges touch the frame border for stability: %s and %s. "

P = {}

# ---------------- K01 ----------------
P['K01'] = (
    HEAD + NOFACE + S_GATE +
    "SUBJECT - TWO SEPARATE ROWS OF WHITE CHALK STROKES on the planks, one above the other with a clear HAND-SPAN "
    "OF BARE WOOD between them. THE UPPER ROW: EXACTLY FIFTEEN strokes, and to make the count unmistakable they are drawn as THREE CLEAR SETS OF FIVE with a slightly WIDER GAP after the fifth stroke and after the tenth stroke - five, then a gap, then five, then a gap, then five, FIFTEEN IN ALL, never fourteen, never sixteen - all of them DULLED AND DUSTY AND "
    "GREYED WITH AGE, and the row FILLS THE WHOLE WIDTH of the plank face with no bare space left at either end. "
    "THE LOWER ROW: EXACTLY TWELVE strokes, drawn as TWO CLEAR SETS OF SIX with a slightly WIDER GAP after the sixth stroke - six, then a gap, then six, TWELVE IN ALL, never eleven, never thirteen - all BRIGHT FRESH WHITE, the last one at the right-hand end being drawn at this very moment "
    "and the lower row reaching only about a third of the way across the planks so there is plenty of BARE WOOD "
    "left after it. HOW EVERY CHALK MARK MUST BE DRAWN - READ CAREFULLY: each mark is ONE PLAIN STRAIGHT VERTICAL "
    "WHITE LINE about a hand span long, hand-drawn, slightly uneven in thickness, all of them PARALLEL and standing "
    "side by side in ONE EVEN HORIZONTAL ROW, evenly spaced with a clear gap between each one so they can be "
    "counted one by one on a small phone screen. ABSOLUTELY NOT tally marks: NO bundles, NO groups of four, NO "
    "diagonal stroke slashed across a group, NO crossing lines, NO slanted lines, NO joined lines, NO letters, NO "
    "numbers - every single mark is a separate upright line on its own, and NOTHING else is written anywhere on the "
    "wood. ONE THIN SUN-TANNED MAN'S HAND ONLY enters the frame from the LOWER RIGHT, holding a short stub of white "
    "chalk, the fingertips just leaving the foot of that last bright stroke of the LOWER row; the cuff of a creased "
    "white short-sleeve shirt shows at the wrist, and a little loose chalk dust is scattered on the plank below. "
    "Exactly ONE hand in frame, with exactly five fingers. " + HANDLOCK +
    "Nothing is torn, nothing is burnt, no fire, no flame, no calendar, no paper. " +
    (EDGES % ("the black iron hinge strap running across the frame",
              "the vertical outer edge of the gate leaf down the side of the frame")) +
    L_DAWN +
    layers("the black iron hinge strap and the thick near edge of the gate leaf crossing the LOWER RIGHT corner of "
           "the frame in deep shade.",
           "through the narrow gap where the two gate leaves do not meet, a sliver of the misty lane with the ridge "
           "of a neighbour's brown-tiled roof and the top of a bamboo clump behind it - all pale, colourless and "
           "almost dissolved in the dawn mist, and NOT ONE PERSON in it.",
           "the UPPER row of fifteen dusty chalk strokes", UP,
           "the last bright stroke of the lower row with the chalk stub held at its foot",
           bal('LEFT', "the dark iron hinge strap and the shadowed gate edge"),
           "TIGHT OBJECT CLOSE-UP, locked-off static camera at EYE LEVEL, square on to the planks.") +
    TAIL)

# ---------------- K02 ----------------
P['K02'] = (
    HEAD + S_ROOM + L_EARLY +
    "SUBJECT: " + KHANG +
    "He is SEATED on a low wooden stool at the light honey-wood table in the RIGHT HALF of the frame, leaning "
    "forward over it, his FACE SEEN IN CLEAR THREE-QUARTER PROFILE, fully lit and fully visible, eyes down on the "
    "page, WRITING into " + SO_NAU + " that lies open in front of him, a plain dark fountain pen in his right "
    "hand. " + NOPAPERTEXT +
    "SECOND PERSON, DELIBERATELY FACELESS: in the near foreground at the LEFT EDGE of the frame, standing in the "
    "open doorway and TURNED THREE-QUARTERS AWAY FROM THE CAMERA, only the BACK AND ONE SHOULDER of a thin man in a "
    "creased white short-sleeve shirt and the BACK OF HIS HEAD - NO face, NO eye, NO profile and NO feature of this "
    "second person is visible at all. EXACTLY ONE HUMAN FACE is visible in the entire picture. NO other people "
    "anywhere, nobody in the yard beyond the doorway. " +
    (EDGES % ("the bright vertical edge of the open doorway at the left",
              "the long horizontal front edge of the altar table across the back of the frame")) +
    layers("the dark turned-away shoulder and back of the second man at the LEFT frame edge together with the near "
           "corner of the honey-wood table.",
           "the altar table along the back wall with its porcelain incense bowl, yellow chrysanthemums and the "
           "pale blurred out-of-focus picture frame, plus a stack of unwashed trays and bowls on the floor beside "
           "it, and through the doorway a bleached slice of the early-morning yard.",
           "the long front edge of the altar table behind him", DOWN,
           "Khang's eyes", bal('RIGHT', "the dark turned-away shoulder of the second man at the left edge"),
           "WIDE SHOT showing Khang from head to knee, locked-off static camera at EYE LEVEL. His eyes sit about "
           "one third down the frame and he occupies the UPPER HALF of the tall frame, the lower half left clear.") +
    TAIL)

# ---------------- K03 ----------------
P['K03'] = (
    HEAD + NOFACE + S_TABLE + surf(L_EARLY, "ACROSS THE TABLE FROM THE LEFT, almost horizontally, so every ridge of "
                                            "the wood grain and every crease in the paper throws a long soft "
                                            "shadow to the right.") +
    "SUBJECT: " + SO_NAU + ", lying OPEN AND FACE-UP in the middle of the table. On the open page there is ONE TALL "
    "DENSE COLUMN of hand-ruled lines running down the sheet, line after line after line, the ink still dark and "
    "faintly wet-looking - AND THE VERY LAST LINE OF THE COLUMN IS COMPLETELY EMPTY, a clean bare gap of ivory "
    "paper where a line should be. That one empty line is the thing the picture is about. " + NOPAPERTEXT +
    "A plain dark FOUNTAIN PEN lies beside the notebook, and ONE PALE MAN'S HAND ONLY enters from the UPPER RIGHT, "
    "fingertips just leaving the barrel of the pen, the cuff of a creased ink-blue dark navy shirt at the wrist. "
    "Exactly ONE hand in frame, with exactly five fingers, and it is NOT touching any other hand. " + HANDLOCK +
    (EDGES % ("the straight near edge of the table across the BOTTOM frame border",
              "the vertical turned leg of the table down the side of the frame")) +
    layers("the dark near edge and rounded corner of the honey-wood table crossing the BOTTOM LEFT of the frame in "
           "shade.",
           "the pale lime-washed wall and the low wooden stool well behind the table, out of focus, with a bleached "
           "wedge of early sunlight lying on the cement floor tiles.",
           "the far edge of the table top", UP, "the empty last line at the foot of the written column",
           bal('LEFT', "the dark shaded table corner and the pen's long shadow"),
           "TIGHT OBJECT CLOSE-UP, locked-off static camera looking DOWN AT ABOUT 60 DEGREES onto the table top.") +
    TAIL)

# ---------------- K04 ----------------
P['K04'] = (
    HEAD + S_YARD + L_EARLY +
    "SUBJECT: " + TRUONGHO +
    "He stands FULL LENGTH, head to sandals, FRAMED INSIDE THE HALF-OPEN WOODEN GATE in the BACK-LEFT of the yard, "
    "his FACE FULLY VISIBLE AND CLEARLY LIT and turned towards the camera, mouth open mid-sentence, eyes level and "
    "steady, the conical palm-leaf hat in his LEFT hand and the polished bamboo cane planted on the brick paving in "
    "his RIGHT hand. The cane is PLANTED STRAIGHT DOWN ON THE GROUND, never raised towards anyone, never pointed at "
    "anybody. SECOND PERSON, DELIBERATELY FACELESS: out in the brick yard, TURNED THREE-QUARTERS AWAY FROM THE "
    "CAMERA, a thin man in a creased white short-sleeve shirt seen from BEHIND - only his back, one shoulder and "
    "the back of his head, NO face, NO eye, NO profile. The two men stand A WHOLE YARD APART, neither one moving "
    "towards the other. EXACTLY ONE HUMAN FACE is visible in the entire picture. NO other people anywhere, nobody "
    "in the lane beyond the gate. " +
    (EDGES % ("the vertical plank edge of the open gate leaf", "the horizontal edge of the raised concrete step")) +
    layers("a big dark BANANA LEAF hanging into the frame across the BOTTOM EDGE, deep green and in shade.",
           "the brown-tiled roof of a neighbour's house rising behind the boundary wall, the top of a bamboo clump, "
           "a washing line with faded cloth on it and a thin ribbon of kitchen smoke - all bleached pale, silvery "
           "and faintly misted, with NOT ONE PERSON among them.",
           "the top line of the low whitewashed boundary wall", DOWN, "the clan elder's eyes",
           bal('LEFT', "the dark banana leaf and the shaded verandah at the right"),
           "WIDE SHOT, the whole figure from head to sandals, locked-off static camera at EYE LEVEL. His eyes sit "
           "about one third down the frame and he occupies the UPPER HALF of the tall frame.") +
    TAIL)

# ---------------- K05 ----------------
P['K05'] = (
    HEAD + S_YARD + L_EARLY +
    "TWO PEOPLE, TWO DIFFERENT POOLS OF LIGHT. FIRST: " + KHANG +
    "He stands DOWN IN THE OPEN BRICK YARD IN FULL EARLY SUNLIGHT in the LEFT HALF of the frame, full length, his "
    "FACE IN CLEAR THREE-QUARTER PROFILE, holding " + SO_NAU + " OPEN IN BOTH HANDS AT CHEST HEIGHT so both dense "
    "written pages face the camera. SECOND: " + TRUONGHO +
    "He stands at the RIGHT EDGE of the frame UP ON THE RAISED CONCRETE STEP, INSIDE THE COOL BAND OF VERANDAH "
    "SHADE, clearly darker and cooler than the sunlit yard, his FACE FULLY VISIBLE AND CLEARLY LIT BY SOFT BOUNCED "
    "LIGHT, leaning on the bamboo cane in his right hand, hat in his left. THE SHADE BAND CUTS EXACTLY ALONG THE "
    "EDGE OF THE STEP so the two men are in visibly different light. The two men are A WHOLE YARD APART, neither "
    "moving towards the other, NOT TOUCHING, nothing being passed. EXACTLY TWO HUMAN FACES in the entire picture "
    "and NOT ONE MORE PERSON anywhere. " + NOPAPERTEXT +
    (EDGES % ("the square vertical verandah post at the right", "the horizontal edge of the raised concrete step")) +
    layers("the near square VERANDAH POST running down the RIGHT edge of the frame in deep shade, together with the "
           "dark band of shade along the step.",
           "the two-leaf wooden gate standing half open in the back-left with the faint chalk rows on it, the "
           "brown-tiled neighbour roof and a water jar beyond - bleached pale and slightly hazy, with NOT ONE "
           "PERSON among them.",
           "the horizontal edge of the raised concrete step", DOWN, "the clan elder's eyes in the verandah shade",
           bal('RIGHT', "Khang's dark ink-blue figure standing in the sunlit yard at the left"),
           "MEDIUM WIDE SHOT showing both men from head to knee, locked-off static camera at EYE LEVEL. The faces "
           "sit about one third down the tall frame.") +
    TAIL)

# ---------------- K06 ----------------
P['K06'] = (
    HEAD + NOFACE + S_ALTAR + surf(L_MORN, "FROM THE UPPER LEFT across the altar top in one clean bright wedge, so "
                                           "the rim of every bowl is lit and soft shadows fall to the right.") +
    "SUBJECT: a DEATH-ANNIVERSARY OFFERING TRAY being set down on the altar top - a shallow round tray holding an "
    "UPTURNED BOWL OF WHITE RICE, a dish of golden steamed sticky rice, ONE PEELED BOILED EGG, a dish of plain "
    "sliced boiled meat and a small cup of clear water, all plain home food, no decoration. TWO HANDS OF THE SAME "
    "PERSON, one at each side of the tray, thin and sun-tanned with creased white shirt cuffs, hold the tray level "
    "and are lowering it onto the wood - they are both the same man's hands and they touch nothing but the tray, "
    "and they do not touch each other. THREE SLENDER INCENSE STICKS already stand upright in the white-and-blue "
    "porcelain bowl of ash, and THREE THIN STRAIGHT RIBBONS OF PALE SMOKE rise vertically from them through the "
    "wedge of morning sunlight. Each hand has exactly five fingers. " + HANDLOCK +
    "No fire, no flame, no glowing ember, no candle alight - only the thin pale smoke. " +
    (EDGES % ("the straight near edge of the altar table across the BOTTOM frame border",
              "the vertical corner line of the lime-washed wall at the side of the frame")) +
    layers("the dark near edge and corner of the altar table crossing the BOTTOM RIGHT of the frame in shade, with "
           "the dark lip of a second bowl.",
           "the lime-washed white wall and the plain light-wood picture frame standing at an angle, SO FAR OUT OF "
           "FOCUS that it reads only as a pale blurred rectangle with no face and no portrait recognisable in it.",
           "the straight far edge of the altar table top", UP, "the upturned white rice bowl on the tray",
           bal('LEFT', "the dark shaded altar corner and the porcelain incense bowl at the right"),
           "OBJECT CLOSE-UP, locked-off static camera looking slightly DOWN AT ABOUT 50 DEGREES onto the altar "
           "top.") +
    TAIL)

# ---------------- K07 ----------------
P['K07'] = (
    HEAD + S_ROOM + L_MORN +
    "SUBJECT: " + HOA +
    "She stands in the RIGHT HALF of the frame, FACE FULLY VISIBLE AND CLEARLY LIT and turned towards the camera, "
    "head TILTED SLIGHTLY TO ONE SIDE, mouth open mid-sentence, CARRYING A TALL STACK OF PLAIN WHITE PORCELAIN "
    "BOWLS in both hands at waist height. A LARGE GLARING WHITE PATCH of mid-morning sun lies on the lime-washed "
    "wall behind her. SECOND PERSON, DELIBERATELY FACELESS: in the near foreground at the LEFT EDGE of the frame, "
    "TURNED FULLY AWAY FROM THE CAMERA, only the BACK AND ONE SHOULDER of a thin man in a creased white "
    "short-sleeve shirt and the BACK OF HIS HEAD - NO face, NO eye, NO profile, NO feature. EXACTLY ONE HUMAN FACE "
    "is visible in the entire picture. Through the open doorway a ROW OF RED PLASTIC CHAIRS set out along the wall "
    "and a LINE OF SANDALS left in pairs at the step edge are visible - and THERE IS NOT ONE PERSON sitting in them "
    "and NOT ONE extra person anywhere. " +
    (EDGES % ("the bright vertical edge of the open doorway at the left",
              "the long horizontal front edge of the honey-wood table across the frame")) +
    layers("the dark turned-away shoulder and back of the second man at the LEFT frame edge together with the near "
           "edge of the honey-wood table.",
           "through the open doorway, the row of empty red plastic chairs and the line of sandals on the sunlit "
           "step - bleached pale, washed out by the glare and slightly soft, with NOT ONE PERSON among them.",
           "the front edge of the honey-wood table", DOWN, "Hoa's eyes",
           bal('RIGHT', "the dark turned-away shoulder of the second man at the left edge"),
           "MEDIUM SHOT showing Hoa from head to hip, locked-off static camera at EYE LEVEL. Her eyes sit about one "
           "third down the tall frame.") +
    TAIL)

# ---------------- K08 ----------------
P['K08'] = (
    HEAD + S_YARD + L_MORN +
    "SUBJECT: " + BACO +
    "She stands FULL LENGTH, head to sandals, OUT IN THE MIDDLE OF THE SUNLIT BRICK YARD, her FACE FULLY VISIBLE "
    "AND CLEARLY LIT and turned towards the camera, mouth open mid-sentence showing a few teeth, and she is HOLDING "
    "THE STRAW-YELLOW PALM-LEAF FAN OUT AT ARM'S LENGTH, FLAT AND LEVEL, INDICATING A RED PLASTIC CHAIR over on the "
    "verandah step with " + SO_NAU + " lying closed on its seat. The fan is held out towards an OBJECT ONLY and "
    "never towards any person's face. The fan is the ONE blazing warm accent of the frame. SECOND PERSON, "
    "DELIBERATELY FACELESS: at the LEFT EDGE of the frame, TURNED THREE-QUARTERS AWAY, a stout woman in a faded "
    "clay-brown blouse seen from behind - only her back, one shoulder and her low bun, NO face, NO eye, NO profile. "
    "EXACTLY ONE HUMAN FACE is visible in the entire picture, NOT ONE extra person anywhere, and the row of red "
    "plastic chairs is EMPTY. " +
    (EDGES % ("the square vertical verandah post at the right", "the horizontal edge of the raised concrete step")) +
    layers("the near square VERANDAH POST and the dark shaded lip of the concrete step crossing the LOWER RIGHT of "
           "the frame.",
           "a big brown glazed water jar, a low chicken coop, a bare concrete electricity pole with a sagging wire "
           "and the brown-tiled roof of a neighbour's house behind the boundary wall - all clearly BRIGHTER, paler "
           "and more washed out than the woman, slightly soft, with NOT ONE PERSON among them.",
           "the top line of the low whitewashed boundary wall", UP, "the great-aunt's eyes",
           bal('LEFT', "the dark verandah post and shaded step at the right"),
           "WIDE SHOT, the whole figure from head to sandals, locked-off static camera at EYE LEVEL. Her eyes sit "
           "about one third down the tall frame.") +
    TAIL)

# ---------------- K09 ----------------
P['K09'] = (
    HEAD + NOFACE + S_CHUM + surf(L_MORN, "FROM THE LEFT at a medium-high angle so the glazed brown lid throws one "
                                          "clean highlight and the paper edges cast short crisp shadows to the "
                                          "right.") +
    "SUBJECT: TWO NOTEBOOKS LYING SIDE BY SIDE AND BOTH OPEN FACE-UP on the glazed lid - on the left " + SO_BAC +
    ", on the right " + SO_NAU + ". Their open pages lie level with each other so the ruled columns on the two "
    "sheets LINE UP ROW FOR ROW, which is the whole point of the picture. " + NOPAPERTEXT +
    "ONE OLD WOMAN'S HAND ONLY enters the frame from the UPPER LEFT, with a pale brown small-floral sleeve at the "
    "wrist, one fingertip resting on a single ruled row of the silver-grey notebook. Exactly ONE hand in frame, "
    "with exactly five fingers, and it is NOT touching any other hand - there is no second hand anywhere in this "
    "picture. " + HANDLOCK +
    (EDGES % ("the curved shoulder and handle of the water jar across the BOTTOM frame border",
              "the dark curved brim of a conical palm-leaf hat hanging into the side of the frame")) +
    layers("the dark curved BRIM OF A CONICAL PALM-LEAF HAT hanging into the UPPER RIGHT corner of the frame, in "
           "shade, together with the shoulder and handle of the jar.",
           "the pale brick paving and the foot of the lime-washed wall well beyond the jar, out of focus and "
           "bleached bright by the morning glare.",
           "the far curved rim of the jar lid", UP, "the two columns of ruled lines lying level with one another",
           bal('LEFT', "the dark hat brim and jar handle at the right"),
           "TIGHT OBJECT CLOSE-UP, locked-off static camera looking DOWN AT ABOUT 65 DEGREES onto the jar lid.") +
    TAIL)

# ---------------- K10 ----------------
P['K10'] = (
    HEAD + S_LANE + L_MORN +
    "SUBJECT: " + TAM +
    "He stands FULL LENGTH, head to sandals, OUTSIDE THE GATE OUT ON THE EARTH LANE, seen from inside the yard "
    "through the half-open gate, his FACE FULLY VISIBLE AND CLEARLY LIT and turned towards the camera, mouth "
    "slightly open mid-sentence, ONE HAND RESTING FLAT ON THE EDGE OF THE WOODEN GATE LEAF. SECOND PERSON, "
    "DELIBERATELY FACELESS: inside the yard at the RIGHT EDGE of the frame, TURNED THREE-QUARTERS AWAY FROM THE "
    "CAMERA, a thin man in a creased white short-sleeve shirt seen from behind - only his back, one shoulder and "
    "the back of his head, NO face, NO eye, NO profile. The gate stands between them and NEITHER MAN IS TOUCHING "
    "THE OTHER. EXACTLY ONE HUMAN FACE is visible in the entire picture and NOT ONE extra person anywhere in the "
    "lane. " +
    (EDGES % ("the vertical plank edge of the near gate leaf", "the square brick foot of the gate pillar")) +
    layers("the thick near edge of the WOODEN GATE LEAF running down the frame in shade, with a row of FAINT OLD "
           "CHALK STROKES just readable on its shaded inner face.",
           "the straw stack, a bicycle leaning against a low wall, a vegetable bed, a bare concrete electricity "
           "pole with a sagging wire and a neighbour's brown-tiled roof further down the lane - all clearly "
           "BRIGHTER, paler and hazier than the old man, with NOT ONE PERSON among them.",
           "the line where the earth lane meets the low wall", DOWN, "old Tam's eyes",
           bal('LEFT', "the dark near gate leaf filling the right of the frame"),
           "WIDE SHOT, the whole figure from head to sandals, locked-off static camera at EYE LEVEL. His eyes sit "
           "about one third down the tall frame.") +
    TAIL)

# ---------------- K11 ----------------
P['K11'] = (
    HEAD + NOFACE + S_PLINTH + surf(L_MORN, "FROM THE UPPER LEFT at a slant across the rough brick, so every "
                                            "mortar joint and every fold of the paper throws a short crisp shadow "
                                            "to the right.") +
    "SUBJECT: ONE SMALL SHEET OF PAPER that has been FOLDED INTO FOUR for a long time and is SOFT AND FRAYED ALONG "
    "ITS EDGES, now lying on the rough red brick with JUST ONE OF ITS FOLDS OPENED OUT, showing a few old "
    "hand-ruled lines in ink that has faded to grey-brown. The cross of the fold creases and the yellowed grain of "
    "the paper are the only things to see. ONE CORNER OF THE SHEET IS LIFTING SLIGHTLY IN THE BREEZE. " +
    NOPAPERTEXT +
    "ONE OLD SUN-BROWNED MAN'S HAND ONLY enters the frame from the LOWER LEFT, with a faded clay-brown sleeve at "
    "the wrist, fingertips just leaving the edge of the paper. Exactly ONE hand in frame, with exactly five "
    "fingers, and it is NOT touching any other hand - there is no second hand anywhere in this picture. " +
    HANDLOCK +
    (EDGES % ("the straight top edge of the brick plinth across the frame",
              "the vertical plank edge of the gate leaf down the side of the frame")) +
    layers("the dark shaded near edge and chipped corner of the BRICK PLINTH crossing the BOTTOM LEFT of the frame.",
           "the weathered planks of the half-open wooden gate and a slice of the bright earth lane beyond, well out "
           "of focus and bleached pale by the glare, with NOT ONE PERSON in it.",
           "the straight top edge of the brick plinth", DOWN, "the opened fold of the small frayed sheet of paper",
           bal('RIGHT', "the dark shaded plinth corner and gate plank at the left"),
           "TIGHT OBJECT CLOSE-UP, locked-off static camera looking DOWN AT ABOUT 60 DEGREES onto the brick "
           "plinth.") +
    TAIL)

# ---------------- K12 ----------------
P['K12'] = (
    HEAD + S_ROOM + L_NEAR +
    "SUBJECT: " + KHANG +
    "He is seen from the WAIST UP, HIS FACE FILLING ABOUT A QUARTER OF THE FRAME, the camera at EYE LEVEL, FACE "
    "FULLY VISIBLE AND CLEARLY LIT and turned towards the camera, eyes down on the page, mouth open mid-sentence, "
    "holding " + SO_NAU + " OPEN IN BOTH HANDS with one finger keeping the page. Behind his shoulder the plain "
    "light-wood PICTURE FRAME on the altar stands at an angle, SO FAR OUT OF FOCUS THAT IT READS ONLY AS A PALE "
    "BLURRED RECTANGLE with no face, no portrait and no photograph of a person recognisable in it. " +
    NOPAPERTEXT +
    "SECOND PERSON, DELIBERATELY FACELESS: at the very edge of the frame in the near foreground, only a dark MASS "
    "OF ONE SHOULDER AND UPPER SLEEVE of a DARK INDIGO-BLACK long tunic, with the ROUNDED TOP OF A POLISHED BAMBOO "
    "CANE just entering the frame beside it - NO head, NO face, NO eye, NO profile of this second person is in the "
    "frame at all. EXACTLY ONE HUMAN FACE is visible in the entire picture. NO other people anywhere. " +
    (EDGES % ("the long horizontal front edge of the altar table across the back of the frame",
              "the bright vertical edge of the open doorway at the left")) +
    layers("the dark out-of-focus shoulder mass of the indigo-black tunic with the rounded cane top at the RIGHT "
           "frame edge.",
           "the altar table and the pale blurred out-of-focus picture frame behind his shoulder, and at the far "
           "left a glaring white slice of the late-morning yard through the doorway, washed out.",
           "the front edge of the altar table behind him", DOWN, "Khang's eyes",
           bal('LEFT', "the dark tunic shoulder and cane top at the right edge"),
           "MEDIUM-CLOSE SHOT, locked-off static camera at EYE LEVEL. His eyes sit about one third down the tall "
           "frame and he occupies the UPPER HALF of it.") +
    TAIL)

# ---------------- K13 ----------------
P['K13'] = (
    HEAD + NOFACE + S_TABLE + surf(L_NEAR, "FROM HIGH ON THE LEFT, almost down the page, so the saw-tooth spine and "
                                           "every raised paper edge throws a short hard shadow to the right.") +
    "SUBJECT: " + SO_NAU + ", lying OPEN SPINE-UP on the table so the stitched SAW-TOOTHED PAPER SPINE runs across "
    "the middle of the picture. Fitted back into that spine are " + BA_TO + ". ONE SHEET IS HELD LIFTED a little "
    "way off the page, showing that the HANDWRITING ON ITS BACK IS IN A COMPLETELY DIFFERENT, SHAKIER, OLDER HAND "
    "than the dense ruled column beside it - two clearly different inks and two clearly different sets of "
    "pen-strokes, nothing more. " + NOPAPERTEXT +
    "Nothing is torn, nothing is being pulled out, nothing is damaged, no fire, no flame. ONE PALE MAN'S HAND ONLY "
    "enters from the UPPER RIGHT, with the cuff of a creased ink-blue dark navy shirt at the wrist, two fingertips "
    "holding the lifted sheet. Exactly ONE hand in frame, with exactly five fingers, and it is NOT touching any "
    "other hand. " + HANDLOCK +
    (EDGES % ("the straight near edge of the table across the BOTTOM frame border",
              "the vertical turned leg of the table down the side of the frame")) +
    layers("the dark near edge and rounded corner of the honey-wood table crossing the BOTTOM RIGHT of the frame in "
           "shade.",
           "the pale lime-washed wall and the hard white panel of late-morning doorway light lying on the cement "
           "floor tiles far behind the table, out of focus and glaring pale.",
           "the saw-toothed spine of the open notebook", UP, "the lifted ivory sheet and the spine it fits into",
           bal('LEFT', "the dark shaded table corner at the right"),
           "TIGHT OBJECT CLOSE-UP, locked-off static camera looking DOWN AT ABOUT 60 DEGREES onto the table top.") +
    TAIL)

# ---------------- K14 ----------------
P['K14'] = (
    HEAD + S_YARD + L_NOON +
    "SUBJECT: " + KHANG +
    "He stands FULL LENGTH, head to shoes, OUT IN THE MIDDLE OF THE BRICK YARD IN FULL VERTICAL NOON SUN with a "
    "small tight shadow pooled right under his feet, his FACE IN CLEAR THREE-QUARTER PROFILE, HOLDING " + SO_NAU +
    " OPEN IN BOTH HANDS AT CHEST HEIGHT so both dense written pages face outward. " + NOPAPERTEXT +
    "SECOND PERSON, DELIBERATELY FACELESS: at the RIGHT EDGE of the frame, UP ON THE RAISED CONCRETE STEP AND "
    "WHOLLY INSIDE THE COOL DEEP BAND OF VERANDAH SHADE, clearly darker and cooler than the blazing yard, a thin "
    "man in a creased white short-sleeve shirt TURNED THREE-QUARTERS AWAY FROM THE CAMERA - only his back, one "
    "shoulder and the back of his head, NO face, NO eye, NO profile. The two men stand A WHOLE YARD APART and are "
    "NOT TOUCHING. EXACTLY ONE HUMAN FACE is visible in the entire picture. IN THE BACK-LEFT, the two-leaf WOODEN "
    "GATE stands with its inside face turned towards the camera, and TWO SEPARATE ROWS OF WHITE CHALK STROKES are "
    "clearly visible on its planks: an UPPER row of EXACTLY FIFTEEN dulled dusty strokes drawn as THREE CLEAR SETS OF FIVE with a wider gap after the fifth and after the tenth - five, five and five, FIFTEEN IN ALL, never fourteen, never sixteen - filling the whole width of the plank face, and a LOWER row of EXACTLY TWELVE bright white strokes drawn as TWO CLEAR SETS OF SIX with a wider gap after the sixth - six and six, TWELVE IN ALL - reaching only about a third of the way "
    "across with bare wood after it. Every stroke is ONE PLAIN STRAIGHT UPRIGHT LINE, evenly spaced, countable one "
    "by one - NO bundles, NO groups of four, NO diagonal slash, NO crossing or slanted lines, no letters, no "
    "numbers. The ROW OF RED PLASTIC CHAIRS along the wall is COMPLETELY EMPTY and there is NOT ONE extra person "
    "anywhere in the yard or the lane. " +
    (EDGES % ("the square vertical verandah post at the right", "the horizontal edge of the raised concrete step")) +
    layers("the near square VERANDAH POST and the deep shade band along the step crossing the LOWER RIGHT of the "
           "frame.",
           "the wooden gate with its two rows of chalk strokes, the low whitewashed boundary wall, a washing line "
           "and the brown-tiled roof of a neighbour's house - all bleached pale and shimmering with heat haze, with "
           "NOT ONE PERSON among them.",
           "the top line of the low whitewashed boundary wall", UP, "Khang's eyes and the open notebook",
           bal('LEFT', "the dark verandah post and the shaded step with the faceless man at the right"),
           "WIDE SHOT, the whole figure from head to shoes, locked-off static camera at EYE LEVEL. His eyes sit "
           "about one third down the tall frame.") +
    TAIL)

# ---------------- K15 ----------------
P['K15'] = (
    HEAD + S_YARD + L_NOON +
    "SUBJECT: " + TRUONGHO +
    "He stands in the RIGHT HALF of the frame, seen from head to knee, his FACE FULLY VISIBLE AND CLEARLY LIT and "
    "turned towards the camera, mouth open mid-sentence, and he is HOLDING THE POLISHED BAMBOO CANE UP HORIZONTALLY "
    "AT HIP HEIGHT ACROSS HIS OWN BODY, LIKE A CLOSED BARRIER IN FRONT OF HIMSELF - the cane lies FLAT AND LEVEL "
    "ACROSS HIS OWN WAIST and is NEVER aimed at any person, never raised above the waist, never pointed at anybody, "
    "and comes nowhere near anyone. SECOND PERSON: " + KHANG +
    "He is at the LEFT EDGE of the frame, TURNED SO FAR AWAY THAT ONLY A SLIVER OF THE SIDE OF HIS FACE IS SEEN - "
    "no eye, no front of the face, just the edge of a cheek and jaw - still holding " + SO_NAU + " open in his "
    "hands. THE TWO MEN ARE A WHOLE WIDE YARD APART with bare sunlit brick paving between them; NEITHER IS MOVING "
    "TOWARDS THE OTHER, there is no contact of any kind, nobody is blocking anybody's way. Only ONE full face is "
    "visible in the picture and NOT ONE extra person anywhere. " + NOPAPERTEXT +
    (EDGES % ("the horizontal edge of the raised concrete step", "the square vertical verandah post at the right")) +
    layers("the near square VERANDAH POST running down the RIGHT edge of the frame in deep shade.",
           "the two-leaf wooden gate standing half open, the whitewashed boundary wall, a water jar and the "
           "brown-tiled neighbour roof - all bleached pale, hazy and shimmering with noon heat, with NOT ONE PERSON "
           "among them.",
           "the horizontal edge of the raised concrete step", DOWN, "the clan elder's eyes",
           bal('RIGHT', "Khang's dark ink-blue figure at the far left of the frame"),
           "MEDIUM SHOT showing both men from head to knee, locked-off static camera at EYE LEVEL. The elder's eyes "
           "sit about one third down the tall frame.") +
    TAIL)

# ---------------- K16 ----------------
P['K16'] = (
    HEAD + NOFACE +
    "SET - the open pages of a notebook held in a man's two hands out in the sunlit brick yard of the village "
    "house, the pale brick paving and a lime-washed wall far below and behind, both thrown well out of focus. " +
    surf(L_NOON, "STRAIGHT DOWN FROM ABOVE AND SLIGHTLY FROM THE LEFT onto the open pages, so the paper is bright "
                 "and the gutter of the book holds one soft shadow.") +
    "SUBJECT: " + SO_NAU + ", HELD OPEN ON TWO HANDS OF THE SAME MAN, and the frame is cropped so that ONLY THE "
    "HANDS FROM THE WRISTS DOWNWARD ARE IN IT - no arm, no body, no shoulder, no head, no face, nothing above the "
    "wrists. On the open page there is ONE TALL DENSE COLUMN OF HAND-RULED LINES, and here is the one thing that "
    "matters: EVERY LINE IN THE COLUMN RUNS ALMOST THE FULL WIDTH OF THE PAGE EXCEPT FOR ONE SINGLE LINE, WHICH IS "
    "VISIBLY MUCH SHORTER THAN ALL THE OTHERS AND STOPS WELL SHORT, LEAVING AN OBVIOUS EMPTY GAP OF BARE PAPER "
    "AFTER IT. That one short line sits in the middle of the column and is immediately obvious at a glance. THE "
    "INDEX FINGER OF THE RIGHT HAND IS RESTING ON THAT SHORT LINE, halfway along it. The page is lifting very "
    "slightly at its outer corner. " + NOPAPERTEXT +
    "Both hands belong to the SAME man - pale hands with creased ink-blue dark navy shirt cuffs at both wrists - "
    "they are holding one book together and are NOT touching each other, and there is NO second person's hand in "
    "the picture. Each hand has exactly five fingers. " + HANDLOCK +
    (EDGES % ("the dark creased shirt cuff crossing the BOTTOM frame border",
              "the outer edge of the open page running up the side of the frame")) +
    layers("the dark creased ink-blue shirt CUFF and the shaded heel of the near hand crossing the BOTTOM of the "
           "frame.",
           "far below and behind the book, the pale brick paving of the yard and the foot of a lime-washed wall, "
           "strongly out of focus, bleached almost white by the noon glare and shimmering with heat.",
           "the gutter line running across the open book", UP, "the one visibly short ruled line with a fingertip "
           "resting on it", bal('RIGHT', "the dark shirt cuff and shaded hand at the bottom left"),
           "TIGHT OBJECT CLOSE-UP cropped at the wrists, locked-off static camera looking DOWN AT ABOUT 70 DEGREES "
           "onto the open pages.") +
    TAIL)

# ---------------- K17 ----------------
P['K17'] = (
    HEAD + S_YARD + L_NOON +
    "SUBJECT: " + TRUONGHO +
    "He stands FULL LENGTH, head to sandals, OUT IN THE MIDDLE OF THE BRICK YARD IN FULL NOON SUN with a small "
    "tight shadow under his sandals, his FACE FULLY VISIBLE AND CLEARLY LIT and turned towards the camera, mouth "
    "closed, eyes level. IMPORTANT CHANGE OF POSTURE: HIS HEAD IS NOW BARE IN THE SUN - the conical palm-leaf hat "
    "has been TAKEN OFF AND IS HELD DOWN AT THIGH HEIGHT IN HIS LEFT HAND - and his long stiff back has VISIBLY "
    "SETTLED AND SAGGED, shoulders lowered, LEANING ON THE POLISHED BAMBOO CANE WITH BOTH HANDS stacked on its top, "
    "the cane planted straight down on the bricks. He is not angry and not shouting. SECOND PERSON, DELIBERATELY "
    "FACELESS: at the RIGHT EDGE of the frame, standing well back, a man in an ink-blue dark navy shirt TURNED "
    "THREE-QUARTERS AWAY FROM THE CAMERA - only his back, one angular shoulder and the back of his head, NO face, "
    "NO eye, NO profile. The two men stand A WHOLE YARD APART and are NOT TOUCHING. EXACTLY ONE HUMAN FACE is "
    "visible in the entire picture and NOT ONE extra person anywhere, nobody beyond the gate. " +
    (EDGES % ("the horizontal edge of the raised concrete step", "the square vertical verandah post")) +
    layers("a dark sprig of CHINABERRY BRANCH AND LEAVES hanging down into the TOP EDGE of the frame, in shade and "
           "slightly out of focus.",
           "the wooden gate standing half open, the low whitewashed boundary wall and the brown-tiled roof of a "
           "neighbour's house behind it - all clearly BRIGHTER, paler and hazier than the old man, shimmering with "
           "heat, with NOT ONE PERSON among them and nobody in the lane.",
           "the top line of the low whitewashed boundary wall", UP, "the clan elder's bare white head and eyes",
           bal('LEFT', "the dark chinaberry branch at the top and the shaded verandah at the right"),
           "WIDE SHOT, the whole figure from head to sandals, locked-off static camera at EYE LEVEL. His eyes sit "
           "about one third down the tall frame.") +
    TAIL)

# ---------------- K18 ----------------
P['K18'] = (
    HEAD + S_VERANDAH + L_NOONSHADE +
    "SUBJECT: " + THANG +
    "He is seen from the WAIST UP, HIS FACE FILLING ABOUT A QUARTER OF THE FRAME, the camera at EYE LEVEL, FACE "
    "FULLY VISIBLE and turned towards the camera, mouth open mid-sentence, standing UP ON THE RAISED CONCRETE STEP "
    "WHOLLY INSIDE THE DEEP COOL BAND OF VERANDAH SHADE so that he is clearly DARKER AND COOLER than everything "
    "beyond him, lit only by soft blue-grey bounced light, with HIS LARGE ROUND WET EYES CARRYING A CLEAR BRIGHT "
    "CATCHLIGHT even in the shade. Behind him the open brick yard BURNS WHITE with vertical noon sun. SECOND "
    "PERSON, DELIBERATELY FACELESS: at the very edge of the frame in the near foreground, only a dark MASS OF ONE "
    "SHOULDER AND UPPER SLEEVE of a DARK INDIGO-BLACK long tunic - NO head, NO face, NO eye, NO profile of this "
    "second person is in the frame at all. EXACTLY ONE HUMAN FACE is visible in the entire picture. The row of red "
    "plastic chairs along the step is EMPTY and there is NOT ONE extra person anywhere. " +
    (EDGES % ("the square vertical verandah post", "the horizontal edge of the raised concrete step")) +
    layers("the dark out-of-focus shoulder mass of the indigo-black tunic at the LEFT frame edge together with the "
           "near square verandah post.",
           "the blazing white brick yard beyond the shade band, the whitewashed boundary wall and the gate - all "
           "burnt out, bleached and shimmering, far BRIGHTER than the subject, with NOT ONE PERSON in them.",
           "the hard edge where the verandah shade band meets the blazing sunlit brick", DOWN, "Thang's eyes",
           bal('RIGHT', "the dark tunic shoulder and verandah post at the left edge"),
           "MEDIUM-CLOSE SHOT, locked-off static camera at EYE LEVEL. His eyes sit about one third down the tall "
           "frame and he occupies the UPPER HALF of it.") +
    TAIL)

# ---------------- K19 ----------------
P['K19'] = (
    HEAD + NOFACE + S_CHAIR + L_NOONSHADE +
    "LIGHT ON THE SURFACE: the chair stands INSIDE the deep verandah shade, lit by soft cool bounced light from the "
    "LEFT, while a HARD BRIGHT STRIP OF NOON SUN falls across the bricks just beyond its front legs - the seat "
    "itself is in shade and clearly darker than that strip. " +
    "SUBJECT: on the glossy RED PLASTIC SEAT lie two things and nothing else - a CONICAL PALM-LEAF HAT placed "
    "UPSIDE DOWN, dome down and brim up, and beside it ONE SEALED ENVELOPE OF CLEAN NEW IVORY-WHITE PAPER, "
    "perfectly flat and FIRMLY GLUED SHUT. THE RED OF THE CHAIR AGAINST THE IVORY WHITE OF THE ENVELOPE IS THE "
    "SUBJECT OF THE PICTURE. ABSOLUTE RULE: the envelope is sealed and EMPTY-LOOKING, NOTHING is sticking out of "
    "it, there is NO BANKNOTE, no money, no coins, no card, no printed face of a person and NOT ONE READABLE MARK "
    "on it. ONE OLD SUN-BROWNED MAN'S HAND ONLY enters the frame from the UPPER LEFT, with an IVORY-WHITE sleeve "
    "and a dark indigo-black tunic cuff at the wrist, fingertips just leaving the smoothed edge of the envelope. "
    "Exactly ONE hand in frame, with exactly five fingers, and it is NOT touching any other hand - there is no "
    "second hand anywhere in this picture. " + HANDLOCK +
    (EDGES % ("the moulded front edge of the chair seat across the BOTTOM frame border",
              "the tubular leg of the chair down the side of the frame")) +
    layers("the dark shaded moulded FRONT EDGE AND LEG OF THE RED PLASTIC CHAIR crossing the BOTTOM RIGHT of the "
           "frame.",
           "the lime-washed white wall, the verandah post and the hard blinding strip of noon sun on the brick yard "
           "well beyond the chair, strongly out of focus and burnt out pale, with NOT ONE PERSON in it.",
           "the straight back edge of the chair seat", UP, "the ivory-white sealed envelope on the red seat",
           bal('LEFT', "the dark shaded chair edge and upturned hat at the right"),
           "TIGHT OBJECT CLOSE-UP, locked-off static camera looking DOWN AT ABOUT 60 DEGREES onto the chair seat.") +
    TAIL)

# ---------------- K20 ----------------
P['K20'] = (
    HEAD + S_YARD + L_NOON +
    "SUBJECT: " + KHANG +
    "He is seen from the WAIST UP, HIS FACE FILLING ABOUT A QUARTER OF THE FRAME, the camera at EYE LEVEL, FACE "
    "FULLY VISIBLE AND CLEARLY LIT and turned towards the camera, EYES CAST DOWN ONTO THE PAGE AND NOT RAISED, "
    "mouth open mid-sentence, holding " + SO_NAU + " OPEN ON BOTH HANDS and LOWERED FROM HIS CHEST TO ABOUT WAIST "
    "HEIGHT. His colour stays ABSOLUTELY COLD - ink-blue and charcoal grey only, NOT ONE WARM COLOUR on him. "
    "Behind him is a BLAZING WHITE PANEL OF LIME-WASHED WALL in the noon sun and the square verandah post. " +
    NOPAPERTEXT +
    "SECOND PERSON, DELIBERATELY FACELESS: at the very edge of the frame in the near foreground, only a dark "
    "out-of-focus MASS OF ONE SHOULDER in a creased white short-sleeve shirt - NO head, NO face, NO eye, NO "
    "profile. EXACTLY ONE HUMAN FACE is visible in the entire picture and NOT ONE extra person anywhere. " +
    (EDGES % ("the square vertical verandah post", "the horizontal line where the wall meets the raised step")) +
    layers("the dark out-of-focus SHOULDER MASS in a creased white shirt at the RIGHT frame edge, together with the "
           "near shaded verandah post.",
           "the blazing white lime-washed wall, the brown-tiled verandah roof above it and a corner of the gate - "
           "burnt out pale, washed of colour and shimmering with heat.",
           "the horizontal line where the lime-washed wall meets the raised concrete step", DOWN, "Khang's eyes",
           bal('LEFT', "the dark white-shirted shoulder mass at the right edge"),
           "MEDIUM-CLOSE SHOT, locked-off static camera at EYE LEVEL. His eyes sit about one third down the tall "
           "frame and he occupies the UPPER HALF of it.") +
    TAIL)

# ---------------- K21 ----------------
P['K21'] = (
    HEAD + NOFACE + S_TABLE + L_INSHADE_ROOM +
    "LIGHT ON THE SURFACE: cool soft bounced daylight crosses the table top FROM THE LEFT at a low angle, so the "
    "wood grain and the raised pages each throw a long soft shadow to the right, and the table top is clearly "
    "COOLER AND DARKER than the glaring white panel of yard light beyond it. " +
    "SUBJECT: " + SO_NAU + ", LYING OPEN AND QUITE ALONE at the near edge of the table top, nothing else beside it, "
    "the broad empty expanse of pale honey wood taking up the rest of the frame. ONE PALE MAN'S HAND ONLY enters "
    "the frame from the UPPER RIGHT, with the cuff of a creased ink-blue dark navy shirt at the wrist, the fingers "
    "OPEN AND ALREADY LIFTED CLEAR OF THE BOOK, drawing back out of frame, no longer holding it. THERE IS EXACTLY "
    "ONE HAND IN THIS PICTURE - no second hand, no other person's hand, nothing is being passed from anyone to "
    "anyone, no two hands touch. That single hand has exactly five fingers. " + HANDLOCK + NOPAPERTEXT +
    (EDGES % ("the straight near edge of the table across the BOTTOM frame border",
              "the vertical turned leg of the table down the side of the frame")) +
    layers("the dark near edge and rounded corner of the honey-wood table crossing the BOTTOM LEFT of the frame in "
           "shade.",
           "the pale lime-washed wall, a low wooden stool and a hard blinding panel of noon doorway light lying on "
           "the cement floor tiles far behind the table, well out of focus and burnt out pale, with NOT ONE PERSON "
           "in it.",
           "the far edge of the table top", UP, "the open notebook lying alone on the bare wood",
           bal('LEFT', "the dark shaded table corner at the right and the withdrawing hand at the top"),
           "TIGHT OBJECT CLOSE-UP, locked-off static camera looking DOWN AT ABOUT 60 DEGREES onto the table top.") +
    TAIL)

# ---------------- K22 ----------------
P['K22'] = (
    HEAD + S_YARD + L_NOON +
    "SUBJECT: " + DUNG +
    "He stands FULL LENGTH, head to sandals, OUT IN THE BRICK YARD IN FULL VERTICAL NOON SUN with a small tight "
    "shadow pooled under his sandals, his FACE FULLY VISIBLE AND CLEARLY LIT and turned towards the camera, mouth "
    "calm and closed, the flat black leather document case under his LEFT armpit and a SMALL GREY-COVERED POCKET "
    "NOTEBOOK HELD CLOSED IN HIS RIGHT HAND. SECOND PERSON, DELIBERATELY FACELESS: at the LEFT EDGE of the frame, "
    "a thin man in a creased white short-sleeve shirt TURNED THREE-QUARTERS AWAY FROM THE CAMERA - only his back, "
    "one shoulder and the back of his head, NO face, NO eye, NO profile. The two men stand apart and are NOT "
    "TOUCHING. EXACTLY ONE HUMAN FACE is visible in the entire picture. IN THE BACKGROUND the two-leaf WOODEN GATE "
    "stands half open with its inside face towards the camera, showing TWO SEPARATE ROWS OF WHITE CHALK STROKES: an "
    "UPPER row of EXACTLY FIFTEEN dulled dusty strokes drawn as THREE CLEAR SETS OF FIVE with a wider gap after the fifth and after the tenth - five, five and five, FIFTEEN IN ALL, never fourteen, never sixteen - filling the whole width of the plank face, and a LOWER row "
    "of EXACTLY TWELVE bright white strokes drawn as TWO CLEAR SETS OF SIX with a wider gap after the sixth - six and six, TWELVE IN ALL - reaching only about a third of the way across with bare wood after it. "
    "Every stroke is ONE PLAIN STRAIGHT UPRIGHT LINE, evenly spaced and countable one by one - NO bundles, NO "
    "groups of four, NO diagonal slash, NO crossing or slanted lines, no letters, no numbers. Beyond the gate there "
    "is only a band of white noon sunlight on the lane and NOT ONE PERSON in it. " +
    (EDGES % ("the vertical plank edge of the open gate leaf", "the horizontal edge of the raised concrete step")) +
    layers("the dark shaded lip of the RAISED CONCRETE STEP with a pair of sandals left on it, crossing the BOTTOM "
           "RIGHT of the frame.",
           "the wooden gate with its two rows of chalk strokes, the low whitewashed boundary wall and the "
           "brown-tiled roof of a neighbour's house behind it - all bleached pale and shimmering with heat haze, "
           "with NOT ONE PERSON among them.",
           "the horizontal edge of the raised concrete step", DOWN, "Ong Dung's eyes and gold-framed glasses",
           bal('RIGHT', "the dark turned-away white-shirted man at the left edge"),
           "WIDE SHOT, the whole figure from head to sandals, locked-off static camera at EYE LEVEL. His eyes sit "
           "about one third down the tall frame.") +
    TAIL)

# ---------------- K23 ----------------
P['K23'] = (
    HEAD + NOFACE + S_ALTAR + surf(L_GOLD, "ACROSS THE ALTAR TOP FROM THE LEFT almost horizontally, laying one warm "
                                           "orange-cream bar of light along the wood and stretching long soft "
                                           "shadows away to the right, with the thin incense smoke lit up as a "
                                           "visible pale beam where it crosses the light.") +
    "SUBJECT: the DEATH-ANNIVERSARY OFFERING TRAY, now plainly GONE COLD - the upturned bowl of white rice, the "
    "dish of golden sticky rice, the boiled egg and the cup of water all untouched and still, no steam. THREE "
    "SLENDER INCENSE STICKS stand in the white-and-blue porcelain bowl, BURNT DOWN ABOUT HALFWAY with long soft "
    "grey ash curving on them and three thin ribbons of pale smoke rising - no flame, no glow, no fire, no ember "
    "visible. BESIDE THE INCENSE BOWL, " + SO_NAU + " NOW LIES CLOSED AND SHUT FLAT, its brown-earth cover facing "
    "up, SQUARED UP SO ITS EDGE RUNS EXACTLY PARALLEL WITH THE FRONT EDGE OF THE ALTAR TABLE. ONE THIN SUN-TANNED "
    "MAN'S HAND ONLY enters the frame from the LOWER RIGHT, with a creased white shirt cuff at the wrist, "
    "fingertips just leaving the corner of the closed notebook. Exactly ONE hand in frame, with exactly five "
    "fingers, and no second hand anywhere. " + HANDLOCK + NOPAPERTEXT +
    (EDGES % ("the straight near edge of the altar table across the BOTTOM frame border",
              "the vertical corner line of the lime-washed wall at the side of the frame")) +
    layers("the dark near edge and corner of the altar table crossing the BOTTOM RIGHT of the frame in shade.",
           "the lime-washed wall now turned WARM ORANGE-CREAM by the late light, and the plain light-wood picture "
           "frame standing at an angle, SO FAR OUT OF FOCUS that it reads only as a pale blurred rectangle with no "
           "face and no portrait recognisable in it.",
           "the straight far edge of the altar table top", UP, "the closed brown-earth notebook beside the "
           "porcelain incense bowl", bal('LEFT', "the dark shaded altar corner at the right"),
           "OBJECT CLOSE-UP, locked-off static camera looking slightly DOWN AT ABOUT 50 DEGREES onto the altar "
           "top.") +
    TAIL)

# ---------------- K24 ----------------
P['K24'] = (
    HEAD + NOFACE + S_GATE +
    "SUBJECT - TWO SEPARATE ROWS OF WHITE CHALK STROKES on the planks, one above the other with a clear HAND-SPAN "
    "OF BARE WOOD between them, BOTH ROWS STILL COMPLETE AND UNTOUCHED. THE UPPER ROW: EXACTLY FIFTEEN strokes, and to make the count unmistakable they are drawn as THREE CLEAR SETS OF FIVE with a slightly WIDER GAP after the fifth stroke and after the tenth stroke - five, then a gap, then five, then a gap, then five, FIFTEEN IN ALL, never fourteen, never sixteen - all DULLED AND DUSTY AND GREYED, the row FILLING THE WHOLE WIDTH of the plank face with no bare "
    "space left at either end. THE LOWER ROW: EXACTLY TWELVE strokes, drawn as TWO CLEAR SETS OF SIX with a slightly WIDER GAP after the sixth stroke - six, then a gap, then six, TWELVE IN ALL, never eleven, never thirteen - all BRIGHT FRESH WHITE, reaching only about a third of the way "
    "across the planks with plenty of BARE WOOD left after it. HOW EVERY CHALK MARK MUST BE DRAWN: each mark is ONE "
    "PLAIN STRAIGHT VERTICAL WHITE LINE about a hand span long, hand-drawn, slightly uneven in thickness, all of "
    "them PARALLEL and standing side by side in ONE EVEN HORIZONTAL ROW, evenly spaced with a clear gap between "
    "each one so they can be counted one by one on a small phone screen. ABSOLUTELY NOT tally marks: NO bundles, NO "
    "groups of four, NO diagonal stroke slashed across a group, NO crossing lines, NO slanted lines, NO joined "
    "lines, NO letters, NO numbers - every mark is a separate upright line on its own, and NOTHING else is written "
    "anywhere on the wood. ONE THIN SUN-TANNED MAN'S HAND ONLY enters the frame from the LOWER RIGHT, holding a "
    "SMALL SQUARE OF PLAIN WHITE CLOTH, and it has JUST BEEN LAID FLAT AGAINST THE PLANKS AT THE LEFT-HAND START "
    "OF THE UPPER ROW - NOTHING HAS BEEN WIPED AWAY YET, both rows are still entirely there. The cuff of a creased "
    "white short-sleeve shirt shows at the wrist. Exactly ONE hand in frame, with exactly five fingers. " +
    HANDLOCK +
    "Nothing is torn, nothing is burnt, no fire, no flame, no water, no paper. THE GATE STANDS WIDER OPEN THAN "
    "BEFORE, showing more of the sunlit earth lane outside - and there is NOT ONE PERSON out there. " +
    (EDGES % ("the black iron hinge strap running across the frame",
              "the vertical outer edge of the gate leaf down the side of the frame")) +
    L_GOLD +
    layers("the black iron hinge strap and the thick near edge of the gate leaf crossing the LOWER RIGHT corner of "
           "the frame in deep warm shade.",
           "through the wide gap between the gate leaves, the earth lane in late golden light with a neighbour's "
           "brown-tiled roof and the top of a bamboo clump beyond - all pale amber, washed out and slightly soft, "
           "and NOT ONE PERSON in it.",
           "the UPPER row of fifteen dusty chalk strokes", UP,
           "the folded white cloth laid at the start of the upper row",
           bal('LEFT', "the dark iron hinge strap and the shadowed gate edge at the right"),
           "TIGHT OBJECT CLOSE-UP, locked-off static camera at EYE LEVEL, square on to the planks.") +
    TAIL)

# ---------------- ANH HO SO BAC TRUONG HO ----------------
P['HoSo_BacTruongHo'] = (
    HEAD +
    "CHARACTER REFERENCE SHEET for an animated film - ONE SINGLE FULL-LENGTH STANDING FIGURE, head to sandals, "
    "centred in a tall vertical frame against a PLAIN FLAT PALE CREAM STUDIO BACKDROP with no set, no furniture, no "
    "props other than the ones he carries, and NOT ONE OTHER PERSON anywhere. SUBJECT: " + TRUONGHO +
    "He stands FACING THE CAMERA SQUARE ON in a neutral reference pose, FACE FULLY VISIBLE, EVENLY AND BRIGHTLY LIT "
    "with no deep shadow on it, eyes level and calm, mouth closed, no smile, back straight, weight leaning onto the "
    "polished bamboo cane planted on the floor beside his RIGHT foot, the conical palm-leaf hat hanging from his "
    "LEFT hand down beside his thigh. BOTH THE CANE AND THE HAT MUST BE CLEARLY VISIBLE AND FULLY IN FRAME - they "
    "are his identifying props. His whole figure from the white cropped hair to the brown plastic sandals is inside "
    "the frame with clear space above and below. " + HANDLOCK +
    "LIGHTING: soft even bright studio light, key from the UPPER LEFT with a gentle fill, a soft shadow under the "
    "sandals, no dramatic contrast, nothing hidden. The whole picture is BRIGHT and clearly readable, average "
    "brightness about 138 out of 255. " + RENDER)


def main():
    for k in sorted(P):
        with io.open(os.path.join(OUT, k + '.txt'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(P[k])
        print('%-20s %5d chars' % (k, len(P[k])))


if __name__ == '__main__':
    main()
