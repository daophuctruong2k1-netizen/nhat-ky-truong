# -*- coding: utf-8 -*-
# Sinh prompt anh K13..K20 cho phim SoTang, dung nguyen cac khoi da chay dat o K01..K12
import io, os, sys
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prompt")

SAFE = "A gentle fictional animated short film. No violence, no physical contact, no weapons."

THANG = ("THANG, the younger brother, 34 - SILHOUETTE FIRST: rounded soft outline with no sharp edge anywhere on the body, "
 "round sloping shoulders drawn inward, thin wiry frame, head carried slightly forward with the chin lowered. Face: soft round jaw, "
 "cheeks slightly hollow from exhaustion, LARGE ROUND EYES OVERSIZED FOR THE FACE with wet glossy irises and a clear bright CATCHLIGHT "
 "in each eye, dark circles under the eyes, soft rounded eyebrows. Short plain black hair, unkempt. Warm tanned village skin. Wearing a "
 "creased, rumpled, slept-in WHITE short-sleeve shirt of soft worn cotton with a soft rounded collar, a BLACK MOURNING BAND pinned "
 "slightly crooked around the LEFT upper sleeve, faded pale clay-brown trousers, plain brown plastic sandals. Lit by a soft warm key from "
 "40 degrees above-left, low shadow ratio, NO harsh shadow on his face.")

KHANG = ("KHANG, the eldest brother, 45, THE ANTAGONIST - he must read as the villain at first glance, even as a pure black silhouette. "
 "SILHOUETTE FIRST: triangular build, POINTED SHOULDERS SLOPING SHARPLY DOWNWARD AND OUTWARD into hard angular points, long neck, torso "
 "tapering to a narrow waist, posture closed and bolt upright with the CHIN TILTED UP so he looks DOWN at whoever he speaks to. Face: "
 "INVERTED-TRIANGLE face with a wide forehead and a narrow POINTED CHIN, thin HIGH-ARCHED eyebrows slanting sharply upward, NARROW "
 "ELONGATED half-lidded cold eyes with the eye sockets falling into shadow, THIN TIGHT LIPS, high flat cheekbones, hair combed flat with a "
 "hard straight side part, clean-shaven, pale indoor skin clearly paler than Thang. Wearing an INK-BLUE DARK NAVY long-sleeve dress shirt "
 "tucked in, with a SHARP POINTED COLLAR with long pointed tips and HARD ANGULAR SHOULDER SEAMS showing a crisp edge at each shoulder "
 "point, sleeves buttoned at the wrist, thin black belt, pressed charcoal-grey creased trousers, dark polished leather shoes, and a black "
 "mourning band on the left upper sleeve pinned perfectly flat and straight. Every garment crisp, pressed and hard-edged. NO warm colour "
 "anywhere on him.")

HOA = ("HOA, the middle sister, 38 - rounded soft outline, round shoulders, slightly stout, hands held together at her waist. Round kind "
 "face with a soft jaw, tired eyes with visible catchlight, hair pulled back in a low bun, warm tanned skin. Wearing a faded clay-brown "
 "long-sleeve soft-cotton blouse, a WHITE MOURNING CLOTH tied around her head, plain dark trousers, brown plastic sandals.")

BACO = ("THE GREAT-AUNT, about 62 - short and round, round sloping shoulders, plump, one hand on her hip. Round full face with deep smile "
 "lines, round open eyes, short grey-black hair, warm open expression. Wearing a pale brown small-floral pyjama-style house set and a short "
 "WHITE MOURNING CLOTH tied over her hair, brown plastic sandals, holding a straw-yellow woven bamboo hand fan with a red cloth edge in her "
 "right hand.")

LEDGER = ("THE MOURNING LEDGER: an A5 notebook with a faded CLAY-BROWN stiff paper cover, thread-sewn spine, four corners worn white, ivory "
 "ruled pages carrying only blue ink strokes arranged in columns that are completely ILLEGIBLE - no readable writing of any kind - and, "
 "right against the spine, the RAGGED SAW-TOOTH PAPER STUBS OF THREE PAGES THAT HAVE BEEN TORN OUT, fibrous and uneven.")

# Vat chung moi cua ba co ho - phai KHAC HAN cuon so tang
OLDBOOK = ("THE GREAT-AUNT'S OLD FAMILY TALLY BOOK - a COMPLETELY DIFFERENT, MUCH OLDER AND SMALLER notebook than the mourning ledger: "
 "pocket-size A6, clearly smaller than a hand span, a soft limp PALE GREY-GREEN cloth-covered cover bleached almost colourless by thirty "
 "years, rounded dog-eared corners, a cracked cloth spine with visible stitching, swollen wavy pages gone tea-yellow at the edges, a "
 "perished rubber band around it, NO torn-out pages and NO ragged stubs, every page intact. Its pages show only faint brown-ink strokes in "
 "two narrow columns, completely ILLEGIBLE, no readable writing of any kind. It must never be mistaken for the clay-brown A5 mourning "
 "ledger.")

SET_YARD = ("SET - sunlit brick yard of a single-storey Vietnamese village house on the day of the grave-opening rite: pale red-orange brick "
 "paving across the whole yard, lime-washed WHITE house wall at the back-RIGHT with an open dark-wood front door, a raised concrete step "
 "about 40 cm high running along the front of the house with two plain square verandah posts carrying a brown-tiled verandah roof, a low "
 "whitewashed boundary wall at the back-LEFT with a two-leaf WOODEN GATE, two pots of bright green leaves beside the door, a strip of white "
 "mourning cloth tied loose to one verandah post, clear pale blue sky at the top of the frame. No dark wood furniture, no brass, no carving, "
 "no well.")

LIGHT_YARD = ("LIGHT LOCK: high midday sun slightly from the UPPER LEFT, short shadows angled to the RIGHT, brick yard and white wall in "
 "FULL BRIGHT SUN, and the verandah roof casting ONE CLEAN BAND OF SHADOW that falls exactly across the raised step.")

SET_ROOM = ("SET - main room of the same village house: lime-washed WHITE walls, pale patterned cement floor tiles, an altar table against the "
 "back wall with a plain framed portrait of ONE elderly man in a simple light-wood frame, a blue-and-white porcelain incense bowl with three "
 "incense sticks, two plain red candles, a plate of fruit, a small vase of yellow chrysanthemums, and white mourning cloth draped along the "
 "front edge of the altar; one metre in front of the altar stands a plain LIGHT-WOOD RECTANGULAR TABLE with four stools; one tall open "
 "doorway on the LEFT leading out to the sunlit yard, one window with a pale blue wooden shutter on the right. No dark heavy furniture, no "
 "carved wood, no brass.")

LIGHT_ROOM = ("LIGHT LOCK: bright daylight pours in from the open LEFT doorway as the ONE dominant key light, spilling a bright patch across "
 "the pale floor tiles and the light-wood table, white walls stay bright and readable, soft shallow shadows, the lit doorway is the brightest "
 "clean area in frame.")

GRADE = ("COLOUR AND BRIGHTNESS LOCK: bright cheerful daylight grade, overall average brightness lifted to 132-140 out of 255, midtone "
 "saturation pushed slightly so brick reds and straw yellows pop while skin stays natural, LIFTED BLACKS with the black point raised 5-10 "
 "and readable detail kept inside every shadow, no crushed blacks, no blown highlights, no global yellow-orange cast, walls and courtyard "
 "clearly sunlit, narrow palette: warm earth tones (clay brown, brick red, straw yellow, ivory) for the family side and cool ink-blue and "
 "charcoal ONLY on Khang, neutral background so the characters read first.")

TAIL = ("3D PIXAR-STYLE CARTOON RENDER, rounded stylized cartoon facial features and proportions, soft cel-like cartoon shading, NOT "
 "photorealistic, NOT realistic skin texture, animated movie look. Vertical 9:16 portrait aspect ratio, rendered at least 1530x2720. "
 "ABSOLUTELY NO text, no letters, no numbers, no Vietnamese writing anywhere in the frame, no subtitles, no watermark, no logo. Consistent "
 "shadow direction, correct scale, nothing floating, hands with exactly five fingers, no touching hands.")

# --- Bo cuc moi: nha cua HOA va nha BA CO - cung lang, cung kieu nha gach ngoi ---
SET_HOA = ("SET - the front yard of HOA'S OWN HOUSE in the SAME VILLAGE, early morning: the same kind of single-storey Vietnamese village "
 "house, lime-washed WHITE walls and a brown-tiled roof, but a SMALLER and plainer house than the father's - a narrow pale red-orange brick "
 "yard, a low raised concrete step with ONE square verandah post, a plain wooden plank door standing half open on the RIGHT, a bamboo "
 "drying pole with a faded towel on it, a chipped water jar beside the step, a short whitewashed garden wall with a narrow open gateway on "
 "the back-LEFT showing the empty village lane and a banana clump beyond, clear pale morning sky at the top of the frame. No dark wood "
 "furniture, no brass, no carving, no well.")

LIGHT_MORNING = ("LIGHT LOCK: LOW EARLY-MORNING SUN from the UPPER LEFT, exactly the same direction as every other scene in the film, "
 "casting LONGER soft shadows angled to the RIGHT across the brick yard; the white wall and the brick yard are brightly and cleanly lit, the "
 "light is fresh and clear, NOT golden-orange, no haze, no mist.")

SET_HOA_IN = ("SET - inside HOA'S small house: lime-washed WHITE walls, pale cement floor, a plain light-wood bench and a small plain table, "
 "a half-open plank door on the LEFT letting in bright early-morning daylight from the yard, a small window with a pale blue wooden shutter "
 "behind her, a cheap plastic flask on the table. No dark heavy furniture, no carved wood, no brass, no altar in this room.")

SET_BACO = ("SET - the main room of THE GREAT-AUNT'S HOUSE in the same village: lime-washed WHITE walls, pale patterned cement floor tiles, "
 "a tall plain PALE HONEY-WOOD cupboard with two doors standing against the back wall, one door swung open showing stacked folded cloth and "
 "old papers inside, a plain light-wood table with two stools in front of it, a bright open doorway on the LEFT leading out to her sunlit "
 "brick yard, a window with a pale blue wooden shutter on the right, a woven bamboo basket on the floor. No dark heavy furniture, no carved "
 "wood, no brass, no altar in frame.")

LIGHT_BACO = ("LIGHT LOCK: bright daylight pours in from the open LEFT doorway as the ONE dominant key light, spilling a bright patch across "
 "the pale floor tiles and the honey-wood cupboard, white walls stay bright and readable, soft shallow shadows, the lit doorway is the "
 "brightest clean area in frame.")

S = {}

S['K13'] = dict(
 co="TRUNG-RỘNG (hai người, thấy trọn người)",
 dd="Sân nhà HOA - sáng sớm hôm sau (bối cảnh MỚI, cùng làng)",
 nd="Hoa đứng ở bậc cửa nhà mình vẫy Thắng vào, mắt liếc ra phía ngõ. Thắng vừa bước qua lối cổng vào sân.",
 td="1) Hoa nhấc bàn tay phải lên vẫy gọi vào trong nhà. 2) Mặt cô ngoảnh liếc ra phía ngõ sau lưng Thắng.",
 body=" ".join([
  "MEDIUM-WIDE TWO-SHOT, locked-off static camera at EYE LEVEL, both figures visible head to toe, lower half of the frame kept relatively empty.",
  SET_HOA, LIGHT_MORNING,
  "STAGING: " + HOA,
  "She stands ON THE LOW RAISED STEP in front of her half-open plank door on the RIGHT of the frame, nearer the camera, her body turned "
  "half towards the house, her RIGHT HAND LIFTED AND BECKONING INWARDS towards the open door, mouth open mid-sentence, while her HEAD IS "
  "TURNED BACK OVER HER SHOULDER, eyes flicking anxiously out towards the lane behind him, eyebrows pulled up, a crumpled handkerchief in "
  "her left hand.",
  THANG,
  "He has just walked in through the narrow gateway at the back-LEFT and stands DOWN IN THE BRICK YARD, lower and set back from her, "
  "smaller in the frame, body facing her, head carried forward, shoulders drawn in, puzzled, eyebrows raised in the middle, the bundle of "
  "bills gone - both hands empty, the left one holding the hem of his shirt.",
  "Clear empty negative space of sunlit brick between them. NO touching, NO pushing, NO grabbing. Two hard edges touch the frame border for "
  "stability: the vertical verandah post on the right and the line of the raised step along the bottom right. The village lane beyond the "
  "gateway is EMPTY - no other people anywhere in the frame.",
  GRADE, TAIL]))

S['K14'] = dict(
 co="CẬN MẶT (Hoa)",
 dd="Trong nhà HOA - sáng sớm (bối cảnh MỚI)",
 nd="Cận mặt Hoa, tay vân vê vạt áo, mắt cụp xuống, sợ và ân hận.",
 td="1) Hai bàn tay cô vặn xoắn vạt áo lên vào mép dưới khung. 2) Mắt cô cụp xuống, một giọt nước đọng ở mi dưới.",
 body=" ".join([
  "TIGHT FACIAL CLOSE-UP, locked-off static camera at EYE LEVEL, no low angle. One single clearly visible face filling about half the "
  "frame, eyes placed on the UPPER THIRD line of the vertical frame, lower half of the frame kept relatively empty. NO other person in the "
  "frame.",
  HOA,
  "Seen from slightly front-right, head tilted to one side, mouth open mid-sentence, eyes LOWERED AND TURNED AWAY from the camera with a "
  "clear wet catchlight and a single tear welling on the lower lid, eyebrows pulled up in the middle, shame and fear on her face. Her TWO "
  "HANDS are lifted to just below her chest, the fingers TWISTING AND WRINGING THE HEM OF HER BLOUSE into a tight twist of cloth, entering "
  "the bottom of the frame in sharp focus, exactly five fingers on each hand, her own two hands clearly apart and not interlocked.",
  SET_HOA_IN,
  "Background behind her: the bright lime-washed WHITE wall and the pale blue window shutter, deep focus, completely empty of other people. "
  "Two hard edges touch the frame border for stability: the vertical edge of the half-open plank door on the left and the horizontal window "
  "sill behind her shoulder.",
  "LIGHT LOCK: soft bright early-morning daylight from the open door at the UPPER LEFT as the one key light, soft warm key on her face, no "
  "harsh shadow, white wall behind her stays bright and readable.",
  GRADE, TAIL]))

S['K15'] = dict(
 co="TRUNG (hai người, trong nhà bà cô)",
 dd="Nhà BÀ CÔ HỌ - ban ngày (bối cảnh MỚI, cùng làng)",
 nd="Bà cô lục tủ gỗ sáng màu, lôi ra quyển sổ ghi đám CŨ HƠN, nhỏ hơn, bìa bạc màu - khác hẳn cuốn sổ tang. Thắng đứng cạnh chờ.",
 td="1) Bà cô rút quyển sổ cũ ra khỏi tủ, giơ lên ngang ngực. 2) Thắng chồm người tới trước nửa bước, mắt mở to nhìn quyển sổ.",
 body=" ".join([
  "MEDIUM SHOT, locked-off static camera at EYE LEVEL, both figures visible from the knees up, lower part of the frame kept relatively "
  "empty.",
  SET_BACO, LIGHT_BACO,
  "STAGING: " + BACO,
  "She stands on the RIGHT in front of the open honey-wood cupboard, nearer the camera and the larger figure, half turned towards it, her "
  "LEFT HAND still resting on the open cupboard door and her RIGHT HAND HELD OUT AT CHEST HEIGHT PRESENTING the old tally book, her bamboo "
  "fan tucked under her right arm, mouth open mid-sentence showing a few teeth, round eyes wide and cheerful, completely well-meaning.",
  OLDBOOK,
  "The old tally book is held up clearly and sharply in the middle of the frame, obviously smaller, limper, greyer and older than the "
  "clay-brown ledger seen elsewhere in the film.",
  THANG,
  "He stands on the LEFT, set slightly back and lower, smaller in the frame, leaning forward from the waist, shoulders drawn in, head "
  "carried forward, LARGE ROUND EYES WIDE OPEN with a bright catchlight fixed on the little book, lips slightly parted, both his hands held "
  "low and open at his waist, clearly NOT touching her and NOT touching the book, a visible gap of air between them.",
  "Empty negative space of pale floor tile between them. NO touching, NO grabbing, NO hand-to-hand contact. Two hard edges touch the frame "
  "border: the vertical edge of the cupboard on the right and the near edge of the light-wood table along the bottom.",
  GRADE, TAIL]))

S['K16'] = dict(
 co="CẬN ĐỒ VẬT (không thấy mặt ai, chỉ bàn tay)",
 dd="Nhà BÀ CÔ HỌ - ban ngày",
 nd="Cận quyển sổ ghi đám cũ mở trên mặt bàn, ngón tay già của bà cô dò từng dòng. KHÔNG thấy mặt bất kỳ ai.",
 td="1) Ngón trỏ già trượt xuống dọc một cột chữ. 2) Mép một trang giấy cong lên khỏi mặt bàn.",
 body=" ".join([
  "OBJECT CLOSE-UP. NO FACE OF ANY PERSON IN THE FRAME - no head, no shoulders, no body, ONLY ONE OLD HAND. Locked-off static camera "
  "looking down at the table at about 25 degrees, never more.",
  OLDBOOK,
  "It lies OPEN on a plain light-wood table top, filling the upper two thirds of the vertical frame, large and sharply in focus, the swollen "
  "wavy tea-yellowed pages carrying two narrow columns of faint brown-ink strokes that are completely illegible, the spine intact with NO "
  "torn stubs. ONE ELDERLY WOMAN'S RIGHT HAND enters from the RIGHT edge of the frame - a plump, weathered, sun-browned old hand with short "
  "nails, loose skin and raised veins, EXACTLY FIVE FINGERS, the INDEX FINGER pressed to the page and TRACING DOWN one column, the other "
  "fingers curled. Nothing else of the person is visible. The corner of a straw-yellow bamboo fan with a red cloth edge rests on the table at "
  "the right edge of the frame.",
  "Background: the pale cement floor and the bright lime-washed WHITE wall of the great-aunt's room, deep focus, empty. The lower part of "
  "the frame is empty pale table top. Two hard edges touch the frame border: the near edge of the table along the bottom and the vertical "
  "line of the bright left doorway.",
  LIGHT_BACO,
  GRADE, TAIL]))

S['K17'] = dict(
 co="TRUNG-RỘNG (ĐẢO THẾ - đúng khung K01)",
 dd="Sân gạch nhà bố - nắng trưa (LẶP LẠI ĐÚNG KHUNG C01)",
 nd="CẢNH ĐẢO THẾ. Y hệt khung mở đầu C01 - cùng góc máy, cùng nền, cùng hướng nắng - nhưng ĐỔI VỊ TRÍ: lần này THẮNG đứng thẳng lưng giữa sân nắng, KHANG lùi vào dải bóng hiên, cằm hạ xuống.",
 td="1) Thắng bước lên một bước vào giữa vệt nắng và vươn thẳng lưng. 2) Khang lùi nửa bước vào sâu trong bóng hiên, hạ cuốn sổ xuống khuất sau hông.",
 body=" ".join([
  "THIS SHOT MUST REPEAT THE EXACT OPENING FRAME OF THE FILM - same locked-off static camera position, same eye-level height, same lens, "
  "same wide-ish two-shot framing, same background layout, same sun direction - ONLY THE TWO MEN HAVE SWAPPED THEIR BEARING. Both figures "
  "visible head to toe, lower half of the frame kept relatively empty.",
  SET_YARD,
  "BACKGROUND LOCK - every single background element must sit exactly where it sat in the opening shot: the brown-tiled verandah roof and "
  "the lime-washed white house wall fill the BACK-RIGHT, the raised concrete step with its two plain square verandah posts runs along the "
  "RIGHT, the strip of white mourning cloth hangs loose from the nearer post, the two pots of bright green leaves stand beside the open "
  "dark-wood door, the low whitewashed boundary wall and the two-leaf WOODEN GATE are at the BACK-LEFT, a green leafy tree shows above the "
  "wall at the upper left, the pale red-orange brick paving runs diagonally across the whole lower half of the frame, pale blue sky at the "
  "top. Do NOT mirror or flip the layout.",
  LIGHT_YARD,
  "REVERSED STAGING - this is the point of the shot:",
  THANG,
  "THIS TIME THANG HAS THE POWER OF THE FRAME: he stands DOWN IN THE BRICK YARD on the LEFT, exactly where he stood in the opening shot, but "
  "now FULLY INSIDE THE BRIGHT SUNLIGHT, STANDING BOLT UPRIGHT with his back straight, shoulders squared and pulled back instead of drawn "
  "in, head level and CHIN RAISED, looking steadily across at his brother, mouth open mid-sentence, eyebrows level, eyes wide with a bright "
  "catchlight, no tears; his right arm hangs relaxed at his side, his left hand open. His silhouette stays rounded and soft - he is taller in "
  "posture, not in shape.",
  KHANG,
  "THIS TIME KHANG HAS LOST IT: he stands ON THE RAISED STEP on the RIGHT, exactly where he stood in the opening shot, but now he has "
  "RETREATED BACKWARDS DEEPER INTO THE BAND OF VERANDAH SHADOW, close to the open dark-wood door, his weight on his back foot, body angled "
  "away from his brother, SHOULDERS PULLED IN and the CHIN LOWERED for the first time in the film so that he is NO LONGER looking down at "
  "anyone, eyes narrowed and flicked sideways away from Thang, thin lips pressed tight; the mourning ledger is LOWERED and half hidden "
  "behind his hip in his left hand. His silhouette stays triangular, pointed-shouldered and hard-edged, still entirely ink-blue and charcoal "
  "with NO warm colour - only his bearing has changed. He is still in local shade with a thin COOL rim light separating him from the white "
  "wall behind, while the brick yard around Thang stays in full bright sun and the overall frame still reads bright 132-140.",
  "Wide empty negative space of sunlit brick between the two men. NO pushing, NO grabbing, NO touching - the men stand at least two arm's "
  "lengths apart. NO other people anywhere in the frame: the area outside the wooden gate is empty this time.",
  GRADE, TAIL]))

S['K18'] = dict(
 co="CẬN MẶT (Khang)",
 dd="Sân gạch nhà bố - nắng trưa",
 nd="Cận mặt Khang, lần đầu cả phim mắt anh ta đảo đi chỗ khác, không dám nhìn thẳng. Nền tường vôi trắng và cột hiên.",
 td="1) Mắt Khang đảo lệch hẳn sang một bên, rời khỏi người đối diện. 2) Ngón cái anh ta miết lên mép cuốn sổ ở mép dưới khung.",
 body=" ".join([
  "TIGHT FACIAL CLOSE-UP, locked-off static camera at EYE LEVEL, no low angle. One single clearly visible face filling about half the "
  "frame, eyes placed on the UPPER THIRD line of the vertical frame, lower half of the frame kept relatively empty. NO other person in the "
  "frame.",
  KHANG,
  "Seen from slightly front-left, chin NO LONGER tilted up but held level and very slightly dropped, his NARROW ELONGATED COLD EYES SLID "
  "HARD TO THE SIDE, looking off out of the frame and away from whoever he is speaking to - the first time in the film he does not meet "
  "anyone's eyes - one eyebrow twitched higher than the other, thin lips pressed and pulled a little to one side, a tiny bead of sweat at "
  "his temple, the tendons of his long neck showing. NO smile. At the BOTTOM of the frame his LEFT HAND holds the mourning ledger face-down "
  "against his chest and his THUMB is rubbing along the cover edge, exactly five fingers, knuckles pale.",
  LEDGER,
  "Only the closed clay-brown cover and the fibrous torn page stubs at the spine are visible at the bottom edge of the frame.",
  "Background: the lime-washed WHITE house wall and the brown-tiled verandah roof above, deep focus, completely empty of other people. Two "
  "hard edges touch the frame border for stability: the vertical square verandah post on the right and the horizontal line of the verandah "
  "roof across the top.",
  "LIGHT LOCK: high midday sun from the UPPER LEFT, Khang is standing in the band of verandah shade so the key light is slightly from above "
  "and his eye sockets fall into shadow, a thin COOL rim light separates him from the bright white wall behind, and the sunlit brick yard "
  "visible past the post keeps the overall frame bright 132-140 - only his face and shirt sit in local shade.",
  GRADE, TAIL]))

S['K19'] = dict(
 co="RỘNG (trong nhà, đông người) - ĐỈNH TẬP",
 dd="Gian nhà chính - bàn thờ",
 nd="Khang vừa ném cuốn sổ xuống mặt bàn gỗ, sổ bật mở; Hoa cúi xuống nhặt lên. Thắng đứng giữa. Vài người làng mờ ngoài cửa sáng.",
 td="1) Cuốn sổ đập xuống mặt bàn và bật mở một trang. 2) Hoa cúi người xuống, bàn tay cô hạ xuống mặt bàn cạnh cuốn sổ.",
 body=" ".join([
  "WIDE INTERIOR SHOT, locked-off static camera at EYE LEVEL, the three family members visible from the knees up, lower part of the frame "
  "kept relatively empty.",
  SET_ROOM, LIGHT_ROOM,
  "STAGING LOCK - exactly TWO clearly visible faces, everyone else turned away or indistinct.",
  KHANG,
  "He stands on the RIGHT beside the light-wood table, NEARER the camera and the LARGEST figure in the frame, but for the first time he is "
  "NOT composed: he has JUST THROWN THE LEDGER DOWN onto the table, his right arm still extended downward and open after the throw, his "
  "body leaning slightly forward over the table, chin pushed out, HIGH-ARCHED eyebrows driven down into a hard frown, narrow eyes wide for "
  "once, THIN LIPS PARTED mid-shout. His silhouette stays triangular, pointed-shouldered, hard-edged, every garment still ink-blue and "
  "charcoal with NO warm colour - only his posture and expression have changed. His hand stays a full arm's length above the table and "
  "touches nobody.",
  LEDGER,
  "The ledger has just landed FLAT AND OPEN in the middle of the light-wood table, one page flung up by the impact, and the RAGGED "
  "SAW-TOOTH STUBS OF THE THREE TORN-OUT PAGES are clearly visible against the spine.",
  THANG,
  "He stands in the MIDDLE of the room facing Khang across the table, the SECOND clearly visible face, set back and smaller than Khang, "
  "standing straighter than before, head level, eyes wide with a bright catchlight fixed on the open ledger, mouth open mid-sentence, both "
  "hands empty at his sides.",
  HOA,
  "She is at the LEFT of the table, BENT FORWARD FROM THE WAIST reaching down towards the fallen ledger, her face turned down towards the "
  "table and mostly hidden by the fall of her own shoulder and the white mourning cloth on her head so that her face is NOT clearly "
  "readable, her right hand lowering onto the table top beside the ledger, not yet touching it, part of her body cut by the left frame edge.",
  "Behind them, through the bright left doorway and along the back wall, THREE OR FOUR faceless indistinct village neighbours stand still and "
  "watch, their faces not clearly visible, no gestures, no raised hands. The altar with its framed portrait, incense bowl, red candles and "
  "yellow chrysanthemums stands in the background behind the table. NO pushing, NO grabbing, NO touching, no hand-to-hand contact anywhere in "
  "the image. Two hard edges touch the frame border: the near edge of the light-wood table along the bottom and the vertical door frame on "
  "the left.",
  GRADE, TAIL]))

S['K20'] = dict(
 co="CẬN ĐỒ VẬT (không thấy mặt ai, chỉ bàn tay)",
 dd="Gian nhà chính - bàn thờ",
 nd="Cận cuốn sổ tang mở ra trên hai bàn tay Hoa: thấy rõ gân giấy răng cưa ba trang bị xé và MỘT dòng tên viết tay nguệch ngoạc ở trang còn lại. Bóng một người đàn ông lạ đổ vào từ phía cổng. KHÔNG thấy mặt ai.",
 td="1) Ngón cái Hoa gạt sang bên, để lộ dòng chữ viết tay nguệch ngoạc. 2) Bóng dài của một người đàn ông từ phía cổng trườn vào trang giấy.",
 body=" ".join([
  "OBJECT CLOSE-UP. NO FACE OF ANY PERSON IN THE FRAME - no head, no shoulders, ONLY TWO HANDS. Locked-off static camera at chest height "
  "looking down at about 25 degrees, never more.",
  LEDGER,
  "The ledger is HELD OPEN ON TWO CUPPED WOMAN'S HANDS, Hoa's hands - warm tanned, work-worn, short nails, EXACTLY FIVE FINGERS each, the "
  "faded clay-brown sleeve cuffs of her blouse showing at the wrists - filling the upper two thirds of the vertical frame, large and sharply "
  "in focus. On the LEFT-HAND page, right against the spine, the RAGGED SAW-TOOTH PAPER STUBS OF THE THREE TORN-OUT PAGES are unmistakably "
  "visible, fibrous and uneven. On the RIGHT-HAND page, her thumb has just slid aside to reveal, alone in an otherwise empty ruled column, "
  "ONE SINGLE LINE OF HANDWRITING IN DARKER INK - and that line must be a PURELY ABSTRACT WAVY SCRIBBLE, a meaningless looping ink squiggle "
  "with NO readable letters, NO Vietnamese words, NO numbers of any kind, clearly different in colour and slant from the pale blue column "
  "strokes around it.",
  "A LONG HARD SHADOW OF AN UNSEEN STANDING MAN, cast from the bright doorway behind, has crept across the lower right of the open pages and "
  "the hands - only the shadow, the man himself is completely outside the frame.",
  "Background below and around the hands: the pale patterned cement floor tiles and the near edge of the light-wood table, bright lime-washed "
  "WHITE wall, deep focus, no other person visible. The lower part of the frame is empty pale floor and table top. Two hard edges touch the "
  "frame border: the near edge of the table along the bottom and the vertical line of the bright doorway on the left.",
  LIGHT_ROOM,
  GRADE, TAIL]))

for k in sorted(S):
    d = S[k]
    body = " ".join((SAFE + " " + d['body']).split())
    txt = (f"CANH {k} — co canh: {d['co']}\n"
           f"Dia diem: {d['dd']}\n"
           f"Noi dung: {d['nd']}\n"
           f"HAI THAY DOI NHIN THAY DUOC: {d['td']}\n\n"
           f"=== LENH DAN VAO CHATGPT (DA GOP THANH 1 DONG) ===\n{body}\n")
    with io.open(os.path.join(OUT, k + ".txt"), "w", encoding="utf-8") as f:
        f.write(txt)
    print(k, len(body), "ky tu")
