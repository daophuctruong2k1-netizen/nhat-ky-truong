# -*- coding: utf-8 -*-
"""Sinh 24 lenh video cho SO TANG Tap 4. Khuon chep nguyen tu Tap 3 (T3-C01.txt)."""
import io, os

BASE = os.path.dirname(os.path.abspath(__file__))
T3 = io.open(os.path.join(BASE, 'prompt', 'video', 'tap3', 'T3-C01.txt'), encoding='utf-8').read()
HEAD = T3[:T3.index('SET AND FRAMING:')]
TAIL = T3[T3.index('ABSOLUTELY NO TEXT'):]
OUT = os.path.join(BASE, 'prompt', 'video', 'tap4')
os.makedirs(OUT, exist_ok=True)

# ---------------- nguoi ----------------
THANG = ("THANG, the youngest brother (34, rounded soft cartoon build, round sloping shoulders drawn inward, "
 "head carried slightly forward, large round eyes with a clear catchlight, short unkempt black hair, crumpled "
 "white short-sleeve shirt, a plain dark cloth band pinned round his LEFT upper sleeve, faded pale clay-brown "
 "trousers, brown plastic sandals)")
KHANG = ("KHANG, the eldest brother (45, triangular build with hard pointed shoulders, inverted-triangle face with "
 "a wide forehead and a narrow pointed chin, thin high-arched eyebrows, narrow half-lidded eyes, thin tight lips, "
 "black hair combed flat with a hard straight side part, pale indoor skin clearly paler than Thang, an INK-BLUE "
 "DARK NAVY long-sleeve shirt with a sharp pointed collar now DEEPLY CREASED AND RUMPLED with the collar slightly "
 "bent and the shirt tail pulling loose at one side, charcoal-grey trousers with the crease gone, dark leather "
 "shoes, a plain dark cloth band pinned flat on the LEFT upper sleeve, absolutely no warm colour anywhere on him)")
HOA = ("HOA, the middle sister (38, rounded soft build, round kind face with a soft jaw, tired eyes with a clear "
 "catchlight, hair pulled back in a low bun, faded clay-brown long-sleeve blouse, a plain WHITE CLOTH STRIP tied "
 "around her head, plain dark trousers, brown plastic sandals, a small handkerchief crumpled in one hand)")
AUNT = ("THE OLD AUNT (a Vietnamese woman about 62, short and round with round sloping shoulders, round full face "
 "with deep smile lines, round open eyes with a catchlight, short grey-black hair, a pale brown small-floral "
 "pyjama-style house set, a short plain WHITE CLOTH tied over her hair, brown plastic sandals, holding a "
 "straw-yellow woven bamboo hand fan with a red cloth edge in her RIGHT hand)")
DUNG = ("ONG DUNG, the market lender from the district town (50, BLOCKY RECTANGULAR build with perfectly LEVEL "
 "square shoulders, thick even torso, slight round belly, short neck and a low centre of gravity, square broad "
 "face with a wide heavy jaw, thin straight horizontal eyebrows, small narrow crinkled eyes, short neat "
 "salt-and-pepper hair, sun-tanned outdoor skin, THIN GOLD METAL READING GLASSES low on the bridge of his nose, "
 "a PALE BLUE CHECKED short-sleeve shirt worn loose outside light warm-grey trousers, brown leather sandals, a "
 "FLAT BLACK LEATHER DOCUMENT CASE tucked under his LEFT armpit, and no cloth band of any kind because he is not "
 "one of the family)")

VT = "(a Vietnamese man's voice, 34, hoarse from lack of sleep, quiet, never raised, a little short of breath at the end of the sentence)"
VK = "(a Vietnamese man's voice, 45, even and level, every word clearly pronounced, completely calm, never raised)"
VH = "(a Vietnamese woman's voice, 38, soft, slightly trembling, trailing off at the end of the sentence)"
VA = "(a Vietnamese woman's voice, 62, loud, open and unguarded, speaking quickly with no ill will at all)"
VD = "(a Vietnamese man's voice, 50, slow and measured, every word distinctly pronounced, completely calm, never raised, not one threatening note)"
VW = "(a Vietnamese woman's voice of about 30, young, small and slightly breathless, speaking quickly, heard thinly through an old phone loudspeaker with a faint crackle)"

# ---------------- boi canh ----------------
S_GATE = ("The INSIDE face of the two-leaf wooden gate of the village house seen from within the yard, old "
 "warm-brown timber grain filling almost the whole vertical frame, a black iron hinge plate on the left leaf, and "
 "a narrow strip of bright sunlit village lane showing through the gap between the leaves. ")
S_YARD = ("The front yard of a single-storey Vietnamese village house: pale red-orange brick paving across the "
 "whole yard, a lime-washed white house wall at the back-RIGHT with an open dark-wood front door, a raised "
 "concrete step about 40 cm high along the front of the house with two plain square verandah posts under a "
 "brown-tiled verandah roof, a low whitewashed boundary wall at the back-LEFT with a two-leaf wooden gate, two "
 "plain white cloth strip tied to one verandah post, pale blue sky at the top of the vertical frame. ")
S_VER = ("The edge of the raised concrete verandah step of the same village house, lime-washed white wall behind, "
 "a plain square verandah post with a plain white cloth strip tied round it, pale red-orange brick paving of the "
 "sunlit yard below the step. ")
S_ROOM = ("The main room of the same village house: lime-washed white walls, pale patterned cement floor tiles, an "
 "altar table against the back wall at the CENTRE-RIGHT of the background holding a plain framed portrait of ONE "
 "elderly man in a simple light-wood frame, a white-and-blue porcelain incense bowl, two red candles, a plate of "
 "fruit, a small vase of yellow chrysanthemums and a plain white cloth along its front edge; about a metre in "
 "front of it stands a plain LIGHT-WOOD rectangular table with four stools; one tall open doorway at the LEFT "
 "EDGE of frame leads out to the sunlit yard and floods the left side of the room with daylight. No dark heavy "
 "furniture, no brass, no carving. ")
S_AUNT = ("The narrow brick verandah of the old aunt's own house: a plain whitewashed wall behind, a plain square "
 "verandah post touching the edge of frame, red plastic chairs on worn red floor bricks, a few pots of green "
 "leaves, bright morning daylight from the UPPER LEFT. ")
S_LANE = ("A narrow brick-paved village lane at the head of the hamlet, a plain brick boundary wall running along "
 "each side and touching both edges of the vertical frame, the flat top of the left-hand wall clearly visible, "
 "pale blue sky across the upper half of the frame, bright morning daylight from the UPPER LEFT. ")
S_TABLE = ("The top of the plain LIGHT-WOOD table in the main room of the village house, pale clean timber filling "
 "almost the whole vertical frame, the far edge of the table and one square table leg visible, pale patterned "
 "cement floor tiles beyond, bright daylight falling from the UPPER LEFT out of the open doorway. ")

LIGHT = {
 'tinhmo': "Very early morning, soft clean low daylight coming from the UPPER LEFT, shadows long and soft and angled to the right. ",
 'som': "Early morning, bright clean low sunlight from the UPPER LEFT and short shadows angled to the right. ",
 'sang': "Mid-morning, bright clean sunlight from the UPPER LEFT, shadows angled to the right. ",
 'gantrua': "Late morning, bright clean high sunlight from the UPPER LEFT, shadows SHORT and angled to the right. ",
 'trua': "Midday, bright clean overhead sunlight from the UPPER LEFT, shadows VERY SHORT and angled to the right. ",
}

NOFACE = ("FACE COUNT LOCK: NOT ONE human face appears anywhere in the frame at any moment of the clip - only "
 "hands and objects are seen. No head, no face, no shoulder and no standing body enters the frame at any time, "
 "and nobody turns towards the camera. ")
NOFACE_LIP = ("LIP RULE BY THE CLOCK, strict: no face and no mouth is visible in frame at any moment, so NO lip "
 "movement can ever be seen; all four lines are spoken by OFF-SCREEN voices coming from outside the frame, heard "
 "as voice audio only. Only the character who is speaking moves their lips; everyone else keeps their mouth "
 "completely closed and still. From 0.0s to 10.0s no person enters frame, no head and no face appears, nobody "
 "leans into shot. ")
NOTEXT_PROP = ("Every piece of paper, notebook or receipt in frame shows ONLY ruled lines, folds, paper grain, "
 "colour and unreadable wavy pen marks - no Vietnamese words, no numbers, no stamps, no emblems, no printed "
 "faces. ")
NOMOVE = "Nobody walks across the frame, nobody leaves frame, no new person appears, nobody touches anybody, nobody points at anybody. "
CHALK_LOCK = ("The number of chalk strokes must stay exactly the same from the first frame to the last; do not add "
 "or remove any stroke, and they must stay countable at a glance on a small phone screen. ")


def oneface(name, other, how):
    return ("FACE COUNT LOCK: only ONE human face is visible in the entire frame - " + name + "'s face; " + other +
            " is " + how + " and his or her face is never fully visible at any moment, and that head must NOT turn "
            "towards the camera. ")


def lip_one(name, speaks, silent, other, other_lines):
    return ("LIP RULE BY THE CLOCK, strict: " + name + "'s lips move and visibly open and close ONLY during " +
            speaks + "; during " + silent + " " + name + " keeps upper and lower lip TOUCHING in every single "
            "frame, no teeth, no jaw movement. Only the character who is speaking moves their lips; everyone else "
            "keeps their mouth completely closed and still. " + other + " speaks " + other_lines + " turned away "
            "from the camera, so that mouth is never seen at all. After 9.3s every mouth in frame is closed and "
            "stays closed. ")


THANG_S = ("THANG, the youngest brother (34, rounded soft build, round sloping shoulders drawn inward, head "
 "carried slightly forward, large round eyes with a clear catchlight, short unkempt black hair, crumpled white "
 "short-sleeve shirt, a plain dark cloth band round his LEFT upper sleeve, faded clay-brown trousers, brown "
 "plastic sandals)")
KHANG_S = ("KHANG, the eldest brother (45, triangular build with hard pointed shoulders, inverted-triangle face "
 "with a narrow pointed chin, thin high-arched eyebrows, narrow half-lidded eyes, thin tight lips, black hair "
 "combed flat with a hard side part, pale indoor skin, an INK-BLUE DARK NAVY long-sleeve shirt with a sharp "
 "pointed collar, now DEEPLY CREASED AND RUMPLED with the shirt tail pulling loose, charcoal-grey trousers with "
 "the crease gone, dark leather shoes, a plain dark cloth band on the LEFT upper sleeve, no warm colour anywhere "
 "on him)")
DUNG_S = ("ONG DUNG, the market lender from the district town (50, BLOCKY RECTANGULAR build with perfectly LEVEL "
 "square shoulders, thick even torso, slight round belly, short neck, square broad face with a wide heavy jaw, "
 "small narrow crinkled eyes, short neat salt-and-pepper hair, sun-tanned skin, THIN GOLD METAL READING GLASSES "
 "low on his nose, a PALE BLUE CHECKED short-sleeve shirt worn loose outside light warm-grey trousers, brown "
 "leather sandals, a FLAT BLACK LEATHER DOCUMENT CASE under his LEFT armpit, and no cloth band because he is not "
 "one of the family)")
PAD_OBJ = ("The whole frame stays bright and clean, with a large pale area of wall, concrete, timber or paper "
 "filling at least a fifth of the picture and the ground staying pale; nothing in frame is darkened for mood at "
 "any moment. No bed, no trolley, no white coat, no uniform, no crowd, no vehicle, no animal and no readable sign "
 "or lettering appears anywhere in the frame at any time; the background stays an empty plain surface. ")


DUNG_XS = ("ONG DUNG, the market lender (50, BLOCKY RECTANGULAR build with perfectly LEVEL square shoulders, "
 "thick even torso, slight round belly, short neck, square broad face with a wide heavy jaw, small narrow "
 "crinkled eyes, short salt-and-pepper hair, sun-tanned skin, THIN GOLD-RIMMED READING GLASSES low on his nose, a "
 "PALE BLUE CHECKED shirt worn loose outside light warm-grey trousers, brown leather sandals, a FLAT BLACK "
 "LEATHER CASE under his LEFT armpit)")
KHANG_XS = ("KHANG, the eldest brother (45, triangular build with hard pointed shoulders, inverted-triangle face "
 "with a narrow pointed chin, narrow half-lidded eyes, thin tight lips, black hair combed flat with a hard side "
 "part, pale indoor skin, a DEEPLY CREASED INK-BLUE DARK NAVY long-sleeve shirt with a sharp pointed collar, "
 "charcoal-grey trousers, dark leather shoes, a plain dark cloth band on the LEFT upper sleeve, no warm colour "
 "anywhere on him)")

SC = {}

SC[1] = dict(words=28, voices=2, set=S_GATE + LIGHT['tinhmo'] +
 "TIGHT OBJECT SHOT of the gate timber, no person standing in frame, the gate pushed to. Hand-drawn upright WHITE "
 "CHALK STROKES about a hand-span long stand in ONE single horizontal row across the brown timber, the row "
 "running right to the end of the usable timber with no empty space left after it. At 0.0s there are exactly "
 "FOURTEEN chalk strokes already dusty and faintly smudged, and one thin bare hand is drawing the FIFTEENTH "
 "stroke into the last free gap at the end of the row, loose chalk dust falling. COUNT LOCK: by about 3.0s the "
 "row holds EXACTLY FIFTEEN strokes, not fourteen, not sixteen. Apart from that single stroke being finished, " +
 CHALK_LOCK + "Only a thin bare hand and wrist is ever seen. The black iron hinge plate touches the left edge of "
 "frame and the edge of the gate leaf touches the right edge; these are the fixed reference edges. ",
 lock=NOFACE, lip=NOFACE_LIP,
 changes="Two visible changes: at about 2.5s the hand finishes the fifteenth stroke and WITHDRAWS COMPLETELY OUT "
 "OF FRAME, leaving the whole row of fifteen strokes standing still; at about 7.0s the gate leaf stirs about a "
 "centimetre in a light draught and settles back to exactly the same position. Nothing else moves. ",
 lines=[("THANG, off-screen", 0.5, u"Vạch thứ mười lăm, hết chỗ rồi chị.", VT),
        ("HOA, off-screen", 2.8, u"Trưa nay người ta đến lấy nhà.", VH),
        ("THANG, off-screen", 4.9, u"Anh cả em đâu rồi chị?", VT),
        ("HOA, off-screen", 7.1, u"Ngồi trong gian thờ từ đêm qua.", VH)])

SC[2] = dict(words=27, voices=2, set=S_ROOM + LIGHT['som'] +
 "WIDE WHOLE-BODY SHOT, the camera is far back: both cartoon figures are seen head to toe, each only about half "
 "the frame height, standing in the upper half of the vertical frame. " + KHANG_S + " sits on a LOW WOODEN STOOL in "
 "the RIGHT half of frame FACING THE ALTAR, his head turned THREE-QUARTERS so his face is clearly visible, both "
 "hands propped on his knees, his back slightly bowed. " + THANG + " is in the FOREGROUND at the LEFT EDGE, "
 "stopped on the doorway threshold, seen from BEHIND at three-quarters: only the back of his head, his shoulders "
 "and his back are seen, his face is never shown. The bright doorframe touches the left edge of frame and the "
 "edge of the altar table touches the right edge; these are the fixed reference edges. The framed portrait on the "
 "altar is a painted picture, not a live face, and it never moves. ",
 lock=oneface("KHANG", "THANG", "seen from behind at three-quarters"),
 lip=lip_one("KHANG", "LINE 2 and LINE 4", "LINE 1 and LINE 3", "THANG", "LINE 1 and LINE 3 with his back to camera,"),
 changes="Two visible changes: at about 4.0s KHANG STANDS UP off the low stool and stays standing on exactly the "
 "same spot; at about 7.5s he lowers his chin a few centimetres and raises it again. " + NOMOVE,
 lines=[("THANG", 0.5, u"Anh ngồi đây từ đêm làm gì?", VT),
        ("KHANG", 2.8, u"Tôi đợi trời sáng, chú ạ.", VK),
        ("THANG", 4.9, u"Trưa nay họ mang giấy tờ đến.", VT),
        ("KHANG", 7.1, u"Tôi biết. Tôi hẹn họ giờ ấy.", VK)])

SC[3] = dict(words=30, voices=2, set=S_TABLE + LIGHT['som'] +
 "TIGHT OBJECT SHOT down onto the table top, no standing person in frame. Lying open on the timber is an A5 "
 "notebook with a CLAY-BROWN cover, face up on its spine, a torn SAW-TOOTHED paper stub clearly visible along the "
 "inside of the spine; beside it lie THREE IVORY-COLOURED SHEETS of paper opened out flat, each with a "
 "SAW-TOOTHED left edge. A man's hand comes in from the top of frame and sets down a BUNCH OF MOTORBIKE KEYS on a "
 "worn brown leather fob together with one thin sheet of paper folded in half, then WITHDRAWS COMPLETELY OUT OF "
 "FRAME. A thinner hand rests at the near edge of the table a CLEAR DISTANCE AWAY - the two hands are never in "
 "frame at the same moment and never touch. " + NOTEXT_PROP + "The far edge of the table crosses the frame and "
 "one square table leg touches the right edge; these are the fixed reference edges. ",
 lock=NOFACE, lip=NOFACE_LIP,
 changes="Two visible changes: at about 3.0s the man's hand sets the keys down and withdraws completely out of "
 "frame; at about 7.0s the thinner hand at the near edge closes slowly into a loose fist on the timber. Nothing "
 "else moves, nobody enters frame. ",
 lines=[("KHANG, off-screen", 0.5, u"Bốn mươi cọc xe, tôi đưa họ rồi.", VK),
        ("THANG, off-screen", 2.8, u"Còn hai trăm sáu mươi nữa anh ạ.", VT),
        ("KHANG, off-screen", 4.9, u"Tôi không có nữa. Hết thật rồi.", VK),
        ("THANG, off-screen", 7.1, u"Thế một trăm tám kia đâu anh?", VT)])

SC[4] = dict(words=28, voices=1, set=S_ROOM + LIGHT['som'] +
 "MEDIUM SHOT OF ONE FACE, camera at EYE LEVEL, no close-up: the upper half of " + KHANG + " fills the right side "
 "of frame, his head about one quarter of the frame height, standing at an angle in front of the altar table so "
 "the framed portrait sits behind his shoulder in the soft background. " + THANG + " is only a patch of shoulder "
 "in the FOREGROUND at the very edge of frame, seen from behind, SILENT for the whole clip, his face never shown "
 "at any moment. The edge of the altar table touches the right edge of frame and the bright doorframe touches the "
 "left edge; these are the fixed reference edges. The framed portrait is a painted picture, not a live face, and "
 "it never moves. ",
 lock=oneface("KHANG", "THANG", "seen from behind as a shoulder at the edge of frame"),
 lip="LIP RULE BY THE CLOCK, strict: KHANG is the ONLY voice in this clip and the only visible face, so only "
 "KHANG's lips move and visibly open and close, during all four lines; THANG does not speak one word and his "
 "mouth is never seen at all - his head must NOT turn towards the camera at any moment. After 9.3s every mouth in "
 "frame is closed and stays closed. ",
 changes="Two visible changes: at about 3.5s KHANG drops his eyes to the table top in front of him; at about 6.5s "
 "he lifts his face again to exactly the same angle as at 0.0s. " + NOMOVE,
 lines=[("KHANG", 0.5, u"Chú hỏi câu ấy suốt từ hôm qua.", VK),
        ("KHANG", 2.8, u"Tôi hẹn chú sau đám giỗ bố.", VK),
        ("KHANG", 4.9, u"Nhưng trưa nay thì hết hẹn rồi.", VK),
        ("KHANG", 7.1, u"Trưa nay chú sẽ biết hết.", VK)])

SC[5] = dict(words=28, voices=2, set=S_YARD + LIGHT['som'] +
 "WIDE WHOLE-BODY SHOT, the camera is far back: both cartoon figures are seen head to toe, each only about half "
 "the frame height, in the upper half of the vertical frame. " + DUNG_XS + " stands OUTSIDE the two-leaf wooden gate "
 "which is pushed half open, his whole body visible and his face clearly visible, an old motorbike parked on its "
 "stand behind him in the lane. " + THANG_S + " stands inside the brick yard, seen from BEHIND at three-quarters: "
 "only the back of his head, his shoulders and his back are seen, his face is never shown. In the background at "
 "the back-LEFT the inside face of the open gate leaf shows a single horizontal row of EXACTLY FIFTEEN hand-drawn "
 "white chalk strokes, dusty and clearly countable. COUNT LOCK: exactly FIFTEEN chalk strokes, not fourteen, not "
 "sixteen. " + CHALK_LOCK + "The gate leaf touches the left edge of frame and the front edge of the raised step "
 "crosses the frame; the fixed reference edges. ",
 lock=oneface("ONG DUNG", "THANG", "seen from behind at three-quarters"),
 lip=lip_one("ONG DUNG", "LINE 1, LINE 3 and LINE 4", "LINE 2", "THANG", "LINE 2 with his back to camera,"),
 changes="Two visible changes: at about 3.0s ONG DUNG LOWERS THE FLAT BLACK CASE from under his armpit down into "
 "his hand; at about 7.0s he shifts his weight once onto the other foot without leaving his spot. " + NOMOVE,
 lines=[("ONG DUNG", 0.5, u"Tôi đến sớm nửa buổi, chú thông cảm.", VD),
        ("THANG", 2.8, u"Bác vào trong sân đi ạ.", VT),
        ("ONG DUNG", 4.9, u"Tôi đứng đây cho làng xóm nhìn.", VD),
        ("ONG DUNG", 7.1, u"Tôi lấy nhà, chứ không lấy tiếng.", VD)])

SC[6] = dict(words=27, voices=2, set=
 "The saddle of an old parked motorbike just outside the wooden gate of the village house, worn dark vinyl seat "
 "and part of the handlebar filling the vertical frame, pale sunlit brick lane below. " + LIGHT['som'] +
 "TIGHT OBJECT SHOT, no standing person in frame. Laid open flat on the saddle is a FLAT BLACK LEATHER DOCUMENT "
 "CASE holding a bundle of RED-AND-PINK card-covered papers folded in half; beside it lies an open A6 pocket "
 "notebook with a STIFF ASH-GREY COVER and FOUR WORN ROUNDED CORNERS and a BLACK ELASTIC BAND looped across the "
 "cover, its ruled inside pages carrying blue ballpoint marks arranged in columns of dates. A weathered older "
 "hand rests one fingertip on one ruled line, holds it a beat, then SLIDES DOWN to a LOWER LINE. " + NOTEXT_PROP +
 "Only ruled lines, blue pen marks and paper colour are seen; nothing can be read. The edge of the saddle crosses "
 "the frame and the handlebar touches the top-right edge; these are the fixed reference edges. ",
 lock=NOFACE, lip=NOFACE_LIP,
 changes="Two visible changes: at about 3.0s the fingertip stops on one ruled line and stays still; at about 6.5s "
 "the same fingertip SLIDES DOWN to a lower ruled line and stops there. Nothing else moves, nobody enters frame. ",
 lines=[("ONG DUNG, off-screen", 0.5, u"Ba trăm tôi đưa làm hai lần.", VD),
        ("THANG, off-screen", 2.8, u"Hai lần là thế nào bác?", VT),
        ("ONG DUNG, off-screen", 4.9, u"Lần đầu một trăm hai, tháng chạp.", VD),
        ("ONG DUNG, off-screen", 7.1, u"Lần sau một trăm tám, tháng tư.", VD)])

SC[7] = dict(words=27, voices=2, set=S_YARD + LIGHT['som'] +
 "MEDIUM SHOT, the camera is well back and both figures are seen from the knees up, standing in the upper half of "
 "the vertical frame. " + DUNG_XS + " stands in the RIGHT half of frame, his face clearly visible, one hand holding "
 "the closed ASH-GREY A6 pocket notebook with its BLACK ELASTIC BAND. " + THANG + " stands at the LEFT edge of "
 "frame turned THREE-QUARTERS AWAY so only a sliver of his cheek is seen and his face is never fully visible, his "
 "eyes lowered towards the notebook. " + NOTEXT_PROP + "A plain square verandah post touches the right edge of "
 "frame and the front edge of the raised step crosses the frame; these are the fixed reference edges. ",
 lock=oneface("ONG DUNG", "THANG", "turned three-quarters away from the camera"),
 lip=lip_one("ONG DUNG", "LINE 2 and LINE 4", "LINE 1 and LINE 3", "THANG", "LINE 1 and LINE 3 turned away from camera,"),
 changes="Two visible changes: at about 3.5s ONG DUNG LOOPS THE BLACK ELASTIC BAND back around the closed "
 "notebook; at about 7.0s he tucks the notebook against the flat case under his left arm. " + NOMOVE,
 lines=[("THANG", 0.5, u"Tháng tư thì bố em đã mất.", VT),
        ("ONG DUNG", 2.8, u"Anh cả chú ký nhận, tôi đưa.", VD),
        ("THANG", 4.9, u"Anh ấy lấy để làm gì ạ?", VT),
        ("ONG DUNG", 7.1, u"Tôi cho vay, tôi không hỏi.", VD)],
 duphong=u"Neu LINE 1 bi tu choi thi doi thanh “Tháng tư thì bố em không còn nữa.” "
 u"(giu nguyen 7 tu, giu nguyen moc 0.5s, giu nguyen giong, giu nguyen moi dong con lai cua file).")

SC[8] = dict(words=29, voices=2, set=S_AUNT +
 "MEDIUM SHOT, the camera is well back: the figures are seen from the knees up in the upper half of the vertical "
 "frame. " + AUNT + " sits on a red plastic chair in the RIGHT half of frame, her face clearly visible, the "
 "straw-yellow fan moving slowly in her right hand. " + THANG + " stands at the LEFT edge of frame turned "
 "THREE-QUARTERS AWAY so only a sliver of his cheek is seen and his face is never fully visible. The plain square "
 "verandah post touches the right edge of frame and the edge of the whitewashed wall touches the left edge; these "
 "are the fixed reference edges. The background stays a plain lime-washed wall with no readable lettering of any "
 "kind on it. ",
 lock=oneface("THE OLD AUNT", "THANG", "turned three-quarters away from the camera"),
 lip=lip_one("THE OLD AUNT", "LINE 2 and LINE 3", "LINE 1 and LINE 4", "THANG", "LINE 1 and LINE 4 turned away from camera,"),
 changes="Two visible changes: at about 4.0s THE OLD AUNT STOPS FANNING in the middle of a stroke and LOWERS THE "
 "FAN FLAT ONTO HER LAP; at about 7.5s she tilts her head a few centimetres to one side. " + NOMOVE,
 lines=[("THANG", 0.5, u"Tháng tư năm ngoái nhà có việc gì?", VT),
        ("THE OLD AUNT", 2.8, u"Tháng tư à? Nhà bà đi vắng.", VA),
        ("THE OLD AUNT", 4.9, u"Nghe nói cháu nội ông Tư ốm.", VA),
        ("THANG", 7.1, u"Cháu nội ông Tư là con em.", VT)],
 duphong=u"Neu LINE 3 bi tu choi thi doi thanh “Nghe nói cháu nội ông Tư phải lên tỉnh.” "
 u"(giu nguyen 7 tu, giu nguyen moc 4.9s, giu nguyen giong, giu nguyen moi dong con lai cua file).")

SC[9] = dict(words=27, voices=2, set=S_VER + LIGHT['sang'] +
 "TIGHT OBJECT SHOT down onto the edge of the step, NO head and NO face in frame at any moment. One thin bare "
 "hand holds an old mobile phone flat against the side of an ear that is OUTSIDE the frame: only the hand, the "
 "wrist, the phone and a patch of crumpled white shirt sleeve with a plain dark cloth band round it are seen - "
 "the head, the ear itself and the face are all ABOVE the top edge of frame and never appear. The phone screen is "
 "only a soft dim glow with no lettering, no numbers and no buttons readable on it. The front edge of the "
 "concrete step crosses the frame and the foot of the verandah post touches the right edge; these are the fixed "
 "reference edges. The background stays plain brick paving and plain whitewashed wall with nothing readable on "
 "it. ",
 lock=NOFACE,
 lip="LIP RULE BY THE CLOCK, strict: no face and no mouth is visible in frame at any moment, so NO lip movement "
 "can ever be seen; from 1.5s to 9.0s every line is heard as voice audio only, with no mouth anywhere in frame. "
 "Only the character who is speaking moves their lips; everyone else keeps their mouth completely closed and "
 "still. From 0.0s to 10.0s no head, no face and no standing body enters the frame, nobody leans into shot. ",
 changes="Two visible changes: at about 3.0s the thumb TIGHTENS around the body of the phone; at about 7.0s the "
 "wrist tilts a few degrees and settles back. Nothing else moves, nobody enters frame. ",
 lines=[("THANG, off-screen", 0.5, u"Tháng tư năm ngoái con mình nằm đâu?", VT),
        ("THE WIFE, heard through the phone", 2.8, u"Trên tỉnh. Anh quên rồi à?", VW),
        ("THANG, off-screen", 4.9, u"Tiền hôm ấy ai đưa em?", VT),
        ("THE WIFE, heard through the phone", 7.1, u"Bác cả gửi về. Anh biết mà.", VW)])

SC[10] = dict(words=30, voices=2, set=S_VER + LIGHT['sang'] +
 "MEDIUM SHOT OF ONE FACE, camera at EYE LEVEL, no close-up: the upper half of " + THANG + " fills the centre of "
 "frame, his head about one quarter of the frame height, SITTING on the edge of the concrete step with the old "
 "phone lowered onto his thigh and still switched on, his large round eyes glossy and wet with a clear catchlight "
 "in each eye and no drop ever running down his cheek. Behind him are the plain whitewashed wall and the plain "
 "square verandah post with the white cloth strip. He is the ONLY person anywhere in frame. The foot of the "
 "verandah post touches the right edge of frame and the front edge of the step crosses the frame; these are the "
 "fixed reference edges. The phone screen stays a soft dim glow with nothing readable on it. ",
 lock="FACE COUNT LOCK: exactly ONE human face is visible in the entire frame - THANG's; no second person, no "
 "second body, no face in the background, not even blurred or partial, and nobody enters frame at any moment. ",
 lip="LIP RULE BY THE CLOCK, strict: THANG's lips move and visibly open and close ONLY during LINE 1 and LINE 3; "
 "during LINE 2 and LINE 4 THANG keeps upper and lower lip TOUCHING in every single frame, no teeth, no jaw "
 "movement, because those two lines come out of the phone loudspeaker and are spoken by a woman who is NEVER in "
 "frame. Only the character who is speaking moves their lips; everyone else keeps their mouth completely closed "
 "and still. After 9.3s every mouth in frame is closed and stays closed. ",
 changes="Two visible changes: at about 4.0s THANG LOWERS HIS HEAD further down and holds it there; at about 7.5s "
 "his shoulders drop once. He stays seated on exactly the same spot. " + NOMOVE,
 lines=[("THANG", 0.5, u"Bác cả gửi về bao nhiêu hả em?", VT),
        ("THE WIFE, heard through the phone", 2.8, u"Một trăm tám mươi. Em ghi lại rồi.", VW),
        ("THANG", 4.9, u"Sao em không nói cho anh biết?", VT),
        ("THE WIFE, heard through the phone", 7.1, u"Bác dặn em đừng nói. Em sợ.", VW)])

SC[11] = dict(words=29, voices=2, set=S_TABLE + LIGHT['sang'] +
 "TIGHT OBJECT SHOT down onto the table top, no standing person in frame. Lying open on the timber is the A6 "
 "pocket notebook with the STIFF ASH-GREY COVER and the BLACK ELASTIC BAND, open at a LOWER ruled line; beside it "
 "lie THREE IVORY-COLOURED SHEETS of paper opened out flat with SAW-TOOTHED left edges, and a bundle of thin "
 "receipts held together by a plain steel bulldog clip. One thin hand, TREMBLING FAINTLY, sets its index "
 "fingertip down on that lower ruled line, holds one beat, then CLOSES SLOWLY INTO A FIST on the timber. " +
 NOTEXT_PROP + "Only one hand is ever in frame. The far edge of the table crosses the frame and one square table "
 "leg touches the right edge; these are the fixed reference edges. ",
 lock=NOFACE, lip=NOFACE_LIP,
 changes="Two visible changes: at about 3.5s the fingertip comes down on the lower ruled line and stays there; at "
 "about 7.0s the whole hand closes slowly into a fist beside the notebook. Nothing else moves, nobody enters "
 "frame. ",
 lines=[("THANG, off-screen", 0.5, u"Dòng tháng tư này là con em.", VT),
        ("HOA, off-screen", 2.8, u"Chị nghe rồi. Chị đứng ngoài cửa.", VH),
        ("THANG, off-screen", 4.9, u"Mười lăm hôm nay em đi đòi anh.", VT),
        ("HOA, off-screen", 7.1, u"Đòi đúng người đã cứu con chú.", VH)])

SC[12] = dict(words=28, voices=2, set=S_LANE +
 "MEDIUM SHOT, the camera is well back: the figures are seen from the knees up in the upper half of the vertical "
 "frame. " + HOA + " stands turned towards the brick wall on the LEFT, her head turned THREE-QUARTERS so her face "
 "is clearly visible, both hands kneading the small handkerchief at her waist. " + THANG + " stands BEHIND her, "
 "seen only as a back and a pair of shoulders, his face never shown at any moment. The lane is otherwise "
 "completely empty: no crowd, no vehicle, no animal, no readable sign or lettering on either wall. Both brick "
 "walls touch the two side edges of frame; these are the fixed reference edges. ",
 lock=oneface("HOA", "THANG", "seen only as a back and shoulders"),
 lip=lip_one("HOA", "LINE 1, LINE 3 and LINE 4", "LINE 2", "THANG", "LINE 2 with his back to camera,"),
 changes="Two visible changes: at about 4.0s HOA TURNS HER UPPER BODY half round towards her brother behind her, "
 "still on the same spot; at about 7.5s she presses the handkerchief once against her waist. " + NOMOVE,
 lines=[("HOA", 0.5, u"Anh cả không lấy một đồng nào.", VH),
        ("THANG", 2.8, u"Sao anh ấy không nói một câu?", VT),
        ("HOA", 4.9, u"Nói ra thì thành kể công chú.", VH),
        ("HOA", 7.1, u"Mà chú có nhận không, hồi ấy?", VH)])

SC[13] = dict(words=30, voices=2, set=
 "The flat top of a plain brick boundary wall in a narrow village lane, worn brick and a thin skin of pale "
 "plaster filling the vertical frame, the rough face of the wall below and a strip of pale blue sky above. " +
 LIGHT['sang'] +
 "TIGHT OBJECT SHOT, no standing person in frame. Three things lie side by side in one row on the flat top of the "
 "wall: the A6 pocket notebook with the ASH-GREY COVER and BLACK ELASTIC BAND, THREE IVORY-COLOURED SHEETS of "
 "paper, and one PALE PINK slip of paper. One thin hand DRAWS THE PINK SLIP OUT OF THE ROW and lays it to one "
 "side a CLEAR DISTANCE AWAY from the other two, then sets a small chip of broken brick on its corner to stop it "
 "lifting in the breeze. " + NOTEXT_PROP + "Only one hand is ever in frame, and it never grips, bends or damages "
 "anything. The flat top of the wall crosses the frame and the edge of the wall touches the right edge; these are "
 "the fixed reference edges. ",
 lock=NOFACE, lip=NOFACE_LIP,
 changes="Two visible changes: at about 3.5s the hand slides the pink slip out of the row and sets it apart; at "
 "about 7.0s the hand places the small chip of brick on the corner of the pink slip and withdraws completely out "
 "of frame. Nothing else moves, nobody enters frame. ",
 lines=[("THANG, off-screen", 0.5, u"Một trăm tám thì em không nói nữa.", VT),
        ("HOA, off-screen", 2.8, u"Còn tờ hồng kia thì sao chú?", VH),
        ("THANG, off-screen", 4.9, u"Tiền phúng của cả họ, vẫn là nợ.", VT),
        ("HOA, off-screen", 7.1, u"Chú định bắt anh trả thế nào?", VH)])

SC[14] = dict(words=28, voices=2, set=S_YARD + LIGHT['gantrua'] +
 "WIDE WHOLE-BODY SHOT, the camera is far back: both cartoon figures are seen head to toe, each only about half "
 "the frame height, in the upper half of the vertical frame, standing a WHOLE YARD APART. " + KHANG_XS + " stands DOWN IN THE BRICK YARD IN FULL BRIGHT SUNLIGHT, his whole "
 "body visible and his face clearly visible, both hands empty at his sides. " + THANG_S + " stands UP ON THE RAISED "
 "CONCRETE STEP INSIDE THE BAND OF SHADE cast by the verandah roof, seen from BEHIND at three-quarters: only the "
 "back of his head, his shoulders and his back are seen, his face is never shown. In the background at the "
 "back-LEFT the inside face of the pushed-to gate shows one horizontal row of EXACTLY FIFTEEN dusty hand-drawn "
 "white chalk strokes. COUNT LOCK: exactly FIFTEEN chalk strokes, not fourteen, not sixteen. " + CHALK_LOCK +
 "The front edge of the raised step crosses the frame and a verandah post touches the right edge; these are the "
 "fixed reference edges. ",
 lock=oneface("KHANG", "THANG", "seen from behind at three-quarters"),
 lip=lip_one("KHANG", "LINE 1 and LINE 3", "LINE 2 and LINE 4", "THANG", "LINE 2 and LINE 4 with his back to camera,"),
 changes="Two visible changes: at about 4.0s THANG STEPS DOWN ONE SINGLE STEP of the verandah and stops there, "
 "still a whole yard away from Khang; at about 7.5s KHANG lifts his chin a few centimetres. Neither man walks "
 "towards the other. " + NOMOVE,
 lines=[("KHANG", 0.5, u"Chú gọi tôi ra sân làm gì?", VK),
        ("THANG", 2.8, u"Em muốn nói ở chỗ có nắng.", VT),
        ("KHANG", 4.9, u"Chú nói đi. Tôi nghe được.", VK),
        ("THANG", 7.1, u"Em biết một trăm tám đi đâu rồi.", VT)])

SC[15] = dict(words=28, voices=2, set=S_YARD + LIGHT['gantrua'] +
 "MEDIUM SHOT, the camera is well back and the two figures are staggered front and back, seen from the knees up "
 "in the upper half of the vertical frame. " + KHANG + " stands DOWN IN THE BRICK YARD IN FULL SUNLIGHT filling "
 "the RIGHT half of frame, his face clearly visible. " + THANG + " stands further back UP ON THE STEP inside the "
 "band of shade, turned away so only his shoulders and the back of his neck are seen and his face is never shown. "
 "The front edge of the raised step crosses the frame and the edge of the lime-washed white wall touches the "
 "right edge; these are the fixed reference edges. ",
 lock=oneface("KHANG", "THANG", "turned away so only shoulders and the back of the neck are seen"),
 lip=lip_one("KHANG", "LINE 2 and LINE 4", "LINE 1 and LINE 3", "THANG", "LINE 1 and LINE 3 turned away from camera,"),
 changes="Two visible changes: at about 4.0s KHANG TURNS HIS FACE ASIDE and looks down at the brick paving; at "
 "about 7.5s he lifts his face back to the same angle as at 0.0s. Neither man moves towards the other. " + NOMOVE,
 lines=[("THANG", 0.5, u"Nhà con em, anh đứng ra lo.", VT),
        ("KHANG", 2.8, u"Bố bảo tôi gửi. Tôi gửi thôi.", VK),
        ("THANG", 4.9, u"Sao anh để em chửi anh hai năm?", VT),
        ("KHANG", 7.1, u"Chú chửi thì bố vẫn yên.", VK)])

SC[16] = dict(words=28, voices=2, set=
 "The bright flat top of the raised concrete verandah step of the village house, pale grey concrete filling the "
 "vertical frame, the foot of a plain square verandah post at one side and pale red-orange sunlit brick paving "
 "beyond the front edge. " + LIGHT['gantrua'] +
 "TIGHT OBJECT SHOT down onto the concrete, no standing person in frame. One thin hand lays a PALE PINK slip of "
 "paper down on the concrete, smooths it flat with two fingers, then WITHDRAWS COMPLETELY OUT OF FRAME. Only "
 "after that hand is entirely gone does a man's hand come into frame from above, stop a CLEAR DISTANCE AWAY from "
 "the pink slip and NEVER touch it, the fingers slightly curled. THE TWO HANDS ARE NEVER IN FRAME AT THE SAME "
 "MOMENT and they never touch each other. " + NOTEXT_PROP + "The front edge of the step crosses the frame and the "
 "foot of the verandah post touches the right edge; these are the fixed reference edges. ",
 lock=NOFACE, lip=NOFACE_LIP,
 changes="Two visible changes: at about 3.0s the thin hand smooths the pink slip flat and withdraws completely "
 "out of frame; at about 6.5s the man's hand comes in from above, stops short of the paper and stays still "
 "without touching it. Nothing else moves, nobody enters frame. ",
 lines=[("THANG, off-screen", 0.5, u"Nhưng tờ này em không bỏ qua.", VT),
        ("KHANG, off-screen", 2.8, u"Tám sáu triệu ấy tôi tiêu rồi.", VK),
        ("THANG, off-screen", 4.9, u"Tiêu vào việc anh, không phải việc bố.", VT),
        ("KHANG, off-screen", 7.1, u"Đúng. Cái ấy tôi sai thật.", VK)])

SC[17] = dict(words=27, voices=2, set=S_YARD + LIGHT['gantrua'] +
 "MEDIUM SHOT, the camera is well back and the two figures are staggered front and back, seen from the knees up "
 "in the upper half of the vertical frame. " + KHANG + " stands DOWN IN THE BRICK YARD IN FULL SUNLIGHT in the "
 "RIGHT half of frame, his face clearly visible. " + THANG + " stands UP ON THE STEP inside the band of shade "
 "cast by the verandah roof, seen from BEHIND at three-quarters so his face is never shown. The front edge of the "
 "raised step crosses the frame and a plain square verandah post touches the right edge; these are the fixed "
 "reference edges. ",
 lock=oneface("KHANG", "THANG", "seen from behind at three-quarters"),
 lip=lip_one("KHANG", "LINE 2 and LINE 4", "LINE 1 and LINE 3", "THANG", "LINE 1 and LINE 3 with his back to camera,"),
 changes="Two visible changes: at about 4.5s KHANG GIVES ONE CLEAR SINGLE NOD; at about 7.0s he STRAIGHTENS UP to "
 "his full height on exactly the same spot. Neither man moves towards the other. " + NOMOVE,
 lines=[("THANG", 0.5, u"Anh ghi lại từng nhà vào sổ.", VT),
        ("KHANG", 2.8, u"Ghi rồi thì ai đọc hả chú?", VK),
        ("THANG", 4.9, u"Giỗ bố, anh đọc trước cả họ.", VT),
        ("KHANG", 7.1, u"Được. Tôi đứng đấy tôi đọc.", VK)])

SC[18] = dict(words=28, voices=2, set=S_TABLE + LIGHT['gantrua'] +
 "TIGHT OBJECT SHOT down onto the table top, no standing person in frame. The A5 notebook with the CLAY-BROWN "
 "cover lies open face up on its spine, the SAW-TOOTHED paper stub clearly visible along the inside of the spine. "
 "A man's hand lays THREE IVORY-COLOURED SHEETS, already opened out flat, against that spine so that the "
 "SAW-TOOTHED LEFT EDGE of the sheets lines up exactly with the saw-toothed stub left in the spine, smooths them "
 "once with the flat of the fingers, then WITHDRAWS COMPLETELY OUT OF FRAME. Nothing is glued, nothing is "
 "stapled, nothing is bent, nothing is damaged and nothing is pulled apart. " + NOTEXT_PROP + "Only one hand is "
 "ever in frame. The far edge of the table crosses the frame and one square table leg touches the right edge; "
 "these are the fixed reference edges. ",
 lock=NOFACE, lip=NOFACE_LIP,
 changes="Two visible changes: at about 3.5s the three sheets come down against the spine and their saw-toothed "
 "edge lines up with the stub; at about 7.0s the flat of the fingers smooths the sheets once and the hand "
 "withdraws completely out of frame. Nothing else moves, nobody enters frame. ",
 lines=[("KHANG, off-screen", 0.5, u"Ba tờ này về chỗ cũ của nó.", VK),
        ("THANG, off-screen", 2.8, u"Anh giữ cho bố hay cho anh?", VT),
        ("KHANG, off-screen", 4.9, u"Cho bố. Tôi chỉ giữ hộ.", VK),
        ("THANG, off-screen", 7.1, u"Giờ cả làng biết cũng được rồi.", VT)])

SC[19] = dict(words=29, voices=2, set=S_YARD + LIGHT['gantrua'] +
 "WIDE WHOLE-BODY SHOT, the camera is far back: both cartoon figures are seen head to toe, each only about half "
 "the frame height, in the upper half of the vertical frame. " + AUNT + " stands in the middle of the brick yard, "
 "her whole body visible and her face clearly visible, warm and open, the straw-yellow fan pointing DOWN at the "
 "brick paving. " + KHANG + " stands at the RIGHT EDGE of frame, his head turned THREE-QUARTERS so only part of "
 "his face is seen. EXACTLY TWO people are in frame and nobody else: no third body, no crowd, no face in the "
 "background, not even blurred or partial. The front edge of the raised step crosses the frame and a plain square "
 "verandah post touches the right edge; these are the fixed reference edges. ",
 lock="FACE COUNT LOCK: exactly TWO human faces are in the whole frame and no more - THE OLD AUNT's face in clear "
 "view and KHANG's face only in three-quarter view; no third person, no crowd and no face in the background "
 "appears at any moment of the clip. ",
 lip="LIP RULE BY THE CLOCK, strict: ONLY THE OLD AUNT's lips move and visibly open and close, during LINE 1, "
 "LINE 3 and LINE 4; KHANG speaks LINE 2 only, and during LINE 1, LINE 3 and LINE 4 KHANG keeps upper and lower "
 "lip TOUCHING in every single frame, no teeth, no jaw movement; during LINE 2 THE OLD AUNT keeps her upper and "
 "lower lip touching in every single frame. Only the character who is speaking moves their lips; everyone else "
 "keeps their mouth completely closed and still. After 9.3s every mouth in frame is closed and stays closed. ",
 changes="Two visible changes: at about 4.0s THE OLD AUNT RAISES THE FAN up level with her shoulder and lowers it "
 "again; at about 7.0s KHANG takes HALF A STEP BACK and stops. " + NOMOVE,
 lines=[("THE OLD AUNT", 0.5, u"Năm triệu nhà tôi, tôi không lấy.", VA),
        ("KHANG", 2.8, u"Bà nói thế là nghĩa làm sao?", VK),
        ("THE OLD AUNT", 4.9, u"Coi như tôi góp giữ nhà thờ tổ.", VA),
        ("THE OLD AUNT", 7.1, u"Nhà nào tiếc thì để tôi nói.", VA)])

SC[20] = dict(words=28, voices=2, set=S_TABLE + LIGHT['trua'] +
 "TIGHT OBJECT SHOT down onto the table top, no standing person in frame. A STACK OF ABOUT FIFTEEN PLAIN PAPER "
 "ENVELOPES in ivory-white and pale pink lies on the timber, the stack slightly out of square, several envelopes "
 "faintly creased and a few still carrying a fold. An older weathered hand SMOOTHS THE STACK SQUARE along its "
 "edge and then withdraws completely out of frame; only afterwards does a thinner hand come in and set the open "
 "A5 notebook with the CLAY-BROWN cover down beside the stack. THE TWO HANDS ARE NEVER IN FRAME AT THE SAME "
 "MOMENT and they never touch. Only paper colour and block shapes are seen: nothing readable, no printed face on "
 "any paper, no banknote showing anywhere, nothing sticking out of any envelope. " + NOTEXT_PROP + "The far edge "
 "of the table crosses the frame and one square table leg touches the right edge; these are the fixed reference "
 "edges. ",
 lock=NOFACE, lip=NOFACE_LIP,
 changes="Two visible changes: at about 3.0s the older hand smooths the stack of envelopes square and withdraws "
 "completely out of frame; at about 6.5s the thinner hand sets the open notebook down beside the stack. Nothing "
 "else moves, nobody enters frame. ",
 lines=[("HOA, off-screen", 0.5, u"Cả họ gửi lại, không ai lấy.", VH),
        ("THANG, off-screen", 2.8, u"Cộng cả vào được bao nhiêu chị?", VT),
        ("HOA, off-screen", 4.9, u"Tám sáu triệu, đúng bằng sổ ghi.", VH),
        ("THANG, off-screen", 7.1, u"Vẫn thiếu một trăm bảy mươi tư.", VT)])

SC[21] = dict(words=28, voices=2, set=S_YARD + LIGHT['trua'] +
 "WIDE WHOLE-BODY SHOT, the camera is far back: both cartoon figures are seen head to toe, each only about half "
 "the frame height, in the upper half of the vertical frame. " + DUNG_XS + " now stands INSIDE the brick yard, his "
 "whole body visible and his face clearly visible. " + THANG_S + " stands at the LEFT edge of frame turned "
 "THREE-QUARTERS AWAY from the camera so his face is never shown. In the background the two-leaf wooden gate "
 "stands pushed half open with one horizontal row of EXACTLY FIFTEEN dusty hand-drawn white chalk strokes on its "
 "inside face. COUNT LOCK: exactly FIFTEEN chalk strokes, not fourteen, not sixteen. " + CHALK_LOCK + "Beyond the "
 "gate there is only an empty band of sunlit village lane with NOT ONE person in it, and no crowd, no vehicle, no "
 "animal and no readable sign or lettering anywhere. The front edge of the raised step crosses the frame and the "
 "gate leaf touches the left edge; the fixed reference edges. ",
 lock=oneface("ONG DUNG", "THANG", "turned three-quarters away from the camera"),
 lip=lip_one("ONG DUNG", "LINE 2 and LINE 4", "LINE 1 and LINE 3", "THANG", "LINE 1 and LINE 3 turned away from camera,"),
 changes="Two visible changes: at about 4.5s ONG DUNG TAKES OFF THE THIN GOLD-RIMMED READING GLASSES and holds "
 "them in his hand; at about 7.5s he lowers that hand to waist height. " + NOMOVE,
 lines=[("THANG", 0.5, u"Nhà em còn thiếu một trăm bảy tư.", VT),
        ("ONG DUNG", 2.8, u"Tôi biết. Tôi đếm cả buổi sáng.", VD),
        ("THANG", 4.9, u"Bác cho nhà em khất được không?", VT),
        ("ONG DUNG", 7.1, u"Tôi không cho cái nhà khất.", VD)])

SC[22] = dict(words=29, voices=2, set=S_YARD + LIGHT['trua'] +
 "MEDIUM SHOT, the camera is well back: the figures are seen from the knees up in the upper half of the vertical "
 "frame. " + DUNG_XS + " stands in the RIGHT half of frame, his face clearly visible, the thin gold-rimmed reading "
 "glasses held in one hand and the flat black case still under his left arm. " + THANG + " stands at the LEFT "
 "edge of frame turned THREE-QUARTERS so only a sliver of his cheek is seen and his face is never fully visible. "
 "A plain square verandah post touches the right edge of frame and the front edge of the raised step crosses the "
 "frame; these are the fixed reference edges. " + NOTEXT_PROP,
 lock=oneface("ONG DUNG", "THANG", "turned three-quarters away from the camera"),
 lip=lip_one("ONG DUNG", "LINE 1, LINE 3 and LINE 4", "LINE 2", "THANG", "LINE 2 turned away from camera,"),
 changes="Two visible changes: at about 4.0s ONG DUNG PUTS THE READING GLASSES BACK ON low down his nose; at "
 "about 7.0s he OPENS THE FLAT BLACK CASE out in front of him, still standing on the same spot. Every line he "
 "speaks is said in the same quiet level tone, with no raised voice and no sharp gesture of any kind. " + NOMOVE,
 lines=[("ONG DUNG", 0.5, u"Tôi cho người khất, chứ không cho nhà.", VD),
        ("THANG", 2.8, u"Nghĩa là thế nào hả bác?", VT),
        ("ONG DUNG", 4.9, u"Hai anh em cùng đứng tên. Ba năm.", VD),
        ("ONG DUNG", 7.1, u"Thiếu một người là tôi lấy nhà.", VD)])

SC[23] = dict(words=27, voices=2, set=S_TABLE + LIGHT['trua'] +
 "TIGHT OBJECT SHOT down onto the table top, no standing person in frame. One sheet of A4 ruled paper lies OPEN "
 "AND PERFECTLY FLAT on the timber, never once folded, with TWO EMPTY RULED LINES near the foot of the page. A "
 "man's hand comes in from above, sets a pen tip down on the UPPER of those two lines leaving ONE INK MARK, then "
 "WITHDRAWS COMPLETELY OUT OF FRAME. Only after it is entirely gone does a thinner hand come in and set a pen tip "
 "down on the LOWER line. THE TWO HANDS ARE NEVER IN FRAME AT THE SAME MOMENT and they never touch each other. By "
 "10.0s there are TWO ink marks on TWO DIFFERENT LINES. " + NOTEXT_PROP + "No stamp, no seal, no emblem and no "
 "readable word appears on the sheet at any moment. The far edge of the table crosses the frame and one square "
 "table leg touches the right edge; these are the fixed reference edges. ",
 lock=NOFACE, lip=NOFACE_LIP,
 changes="Two visible changes: at about 3.5s the man's hand leaves an ink mark on the upper line and withdraws "
 "completely out of frame; at about 7.5s the thinner hand sets its pen tip down on the lower line, leaving a "
 "second ink mark. Nothing else moves, nobody enters frame. ",
 lines=[("THANG, off-screen", 0.5, u"Lần này em đọc trước khi ký.", VT),
        ("KHANG, off-screen", 2.8, u"Chú ký dòng dưới, tôi dòng trên.", VK),
        ("THANG, off-screen", 4.9, u"Ba năm, tháng nào cũng phải đủ.", VT),
        ("KHANG, off-screen", 7.1, u"Tôi với chú. Không ai khác.", VK)])

SC[24] = dict(words=28, voices=2, set=S_GATE + LIGHT['trua'] +
 "TIGHT OBJECT SHOT of the gate timber, no standing person in frame, exactly the same angle on the gate as in the "
 "opening clip. Across the UPPER part of the timber runs one horizontal row of EXACTLY FIFTEEN hand-drawn white "
 "chalk strokes, all of them dusty and faintly smudged, filling the row right to its end with no free space after "
 "it. About a hand-span BELOW that row the timber is completely bare. One thin bare hand draws ONE SINGLE BRIGHT "
 "WHITE CHALK STROKE at the START OF THAT LOWER ROW, loose chalk dust falling, then WITHDRAWS COMPLETELY OUT OF "
 "FRAME. COUNT LOCK: the upper row holds EXACTLY FIFTEEN strokes from 0.0s to 10.0s, and the lower row ends with "
 "EXACTLY ONE stroke and no more. Apart from that single new stroke being drawn, " + CHALK_LOCK[0].lower() +
 CHALK_LOCK[1:] + "Through the gap the gate now stands pushed WIDER OPEN onto a bright empty band of sunlit "
 "village lane with NOT ONE person, no crowd, no vehicle and no readable sign in it. The black iron hinge plate "
 "touches the left edge of frame and the edge of the gate leaf touches the right edge; these are the fixed "
 "reference edges. ",
 lock=NOFACE, lip=NOFACE_LIP,
 changes="Two visible changes: at about 3.0s the hand finishes the single new chalk stroke on the lower row and "
 "WITHDRAWS COMPLETELY OUT OF FRAME; at about 7.5s a little loose chalk dust drifts down the timber while every "
 "edge of the frame stays on exactly the same pixel. Nothing else moves, nobody enters frame. ",
 lines=[("HOA, off-screen", 0.5, u"Chú lại gạch nữa à, chú Thắng?", VH),
        ("THANG, off-screen", 2.8, u"Hàng trên mười lăm vạch, xong rồi.", VT),
        ("HOA, off-screen", 4.9, u"Thế hàng dưới gạch đến bao giờ?", VH),
        ("THANG, off-screen", 7.1, u"Ba mươi sáu vạch. Hai anh em.", VT)])

# ---------------- xuat ----------------
for n in range(1, 25):
    s = SC[n]
    mid = "SET AND FRAMING: " + s['set']
    if s['lock'] == NOFACE:
        mid += PAD_OBJ
    mid += s['lock'] + s['changes'] + s['lip']
    mid += ("THIS CLIP IS DIALOGUE-DENSE: 4 spoken lines, %d words in total, delivered as an ordinary calm family "
            "conversation - brisk but each word fully and clearly pronounced. Speak at a natural brisk Vietnamese "
            "conversational pace, NOT slowly: all lines must be completely finished before 9.3s. Leave only a "
            "short gap between lines. " % s['words'])
    for i, (who, t, txt, voice) in enumerate(s['lines'], 1):
        mid += u'LINE %d - %s starting at about %.1fs: "%s" %s. ' % (i, who, t, txt, voice)
    mid += "Do NOT add any word or sentence beyond these lines. No other voices, no background chatter, no music. "
    body = (HEAD + mid + TAIL).replace('\n', ' ').replace('\r', ' ')
    while '  ' in body:
        body = body.replace('  ', ' ')
    body = body.strip()
    out = body
    if s.get('duphong'):
        out = body + u"\n### DU PHONG: " + s['duphong']
    p = os.path.join(OUT, 'T4-C%02d.txt' % n)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(out)
    print('T4-C%02d %d' % (n, len(body)))
