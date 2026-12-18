# -*- coding: utf-8 -*-
"""Lop BO CUC + ANH SANG moi cho SO TANG Tap 4.

Sinh ra tu LuatBoCuc_Tap4.md sau khi anh Truong che Tap 3 "boi canh o que nhin chan".
Module nay KHONG tu chay - build_prompts_tap4.py import no va dap len 24 lenh.

Sua 5 loi goc:
 1. ba lop cung do bao hoa  -> khoi DEPTH GRADE bat hau canh bac di
 2. khong co tien canh that -> moi canh mot vat tien canh rieng, over-shoulder chi 3 canh
 3. lang trong + mot gio nang -> hau canh co doi song (khong them nguoi) + 5 moc anh sang
 4. 10 can do vat tren cung mat ban go -> mat ban go con 3 canh, con lai doi mat nen
 5. chan troi chia doi khung -> ep ve 1/3 tren hoac 2/3
"""

# ================= ANH SANG - 5 MOC, moi moc >= 3 canh =================
# A tinh mo suong lanh + den vang mot nguon trong nha : C01 C02 C03 C04
# B nang som xien thap, bong dai                      : C05 C06 C07 C08
# C nang sang len cao, troi trong                     : C09 C10 C11 C12 C13
# D gan trua gat, bong ngan, chenh sang manh          : C14..C19
# E trua dung bong, chang chang trang                  : C20..C24

A_OUT = ("LIGHT LOCK - FIRST GREY LIGHT BEFORE SUNRISE: cool pale dawn light of about 5500 Kelvin coming from the "
         "UPPER LEFT, no direct sun yet, a thin layer of cold MIST hanging beyond the gate so everything far away "
         "reads pale milky white and almost colourless, shadows very long, very soft and faintly blue, the wood "
         "lit by flat even skylight. Silvery and pale - and still BRIGHT overall, NOT a dark night frame, NOT "
         "golden-orange. ")

A_LAMP = ("LIGHT LOCK - ONE WARM LAMP INSIDE AGAINST A COLD BLUE DAWN OUTSIDE: a single old warm tungsten bulb "
          "hanging over the altar is the ONE key light, laying soft amber light across the subject from the UPPER "
          "RIGHT, while the open doorway on the LEFT shows only the cold pale blue-grey of first light with thin "
          "mist outside and no sun in it yet. TWO CLEARLY DIFFERENT COLOUR TEMPERATURES IN ONE FRAME: warm amber "
          "indoors, cool blue through the door. Shadows long and soft. The picture still stays BRIGHT and "
          "readable everywhere, no crushed blacks. ")

B_OUT = ("LIGHT LOCK - LOW EARLY SUN JUST CLEARING THE ROOFS: warm 3800 Kelvin sunlight raking in almost "
         "horizontally from the UPPER LEFT, LONG shadows stretching far across the ground to the RIGHT, the tops "
         "of walls and roof tiles catching a warm rim of light while the lower part of the ground is still in cool "
         "soft shade, a faint trace of morning mist softening everything far away. Bright and clear, warm but with "
         "NO heavy orange cast. ")

C_OUT = ("LIGHT LOCK - CLEAR MID-MORNING SUN: bright neutral daylight from the UPPER LEFT at a medium height, "
         "shadows of medium length angled to the RIGHT with crisp but still soft edges, the sky a clean bright "
         "pale blue with a few thin high clouds, the far distance slightly hazy and pale. Fresh, clear and "
         "neutral - NOT golden, NOT misty. ")

D_OUT = ("LIGHT LOCK - HARSH LATE-MORNING SUN CLOSE TO MIDDAY: strong, almost white sunlight from high up on the "
         "LEFT, shadows SHORT, hard-edged and tucked tight under everything, a strong difference between the "
         "blazing sunlit ground and the ONE narrow deep band of verandah shade, the air over the yard shimmering "
         "faintly with heat, the far background bleached pale and hazy by the glare. Detail still readable inside "
         "the shade. ")

E_OUT = ("LIGHT LOCK - FULL VERTICAL NOON SUN: hard white light coming almost straight down and only slightly from "
         "the LEFT, shadows shrunk to small tight pools directly beneath each object, highlights bright and "
         "crisp, the distant lane and sky bleached almost white with glare and heat haze. Strong contrast, but "
         "readable detail is kept inside every shadow. ")


def _surf(bucket, direction):
    return bucket + "LIGHT ON THE SURFACE: the light falls " + direction + " "


LIGHT = {
    'K01': A_OUT,
    'K02': A_LAMP,
    'K03': A_LAMP + ("LIGHT ON THE SURFACE: the warm lamp light rakes ACROSS THE TABLE FROM THE UPPER RIGHT, so "
                     "every object throws a long soft shadow to the lower left, and the cold blue doorway light "
                     "only touches the far left corner of the wood. "),
    'K04': A_LAMP,
    'K05': B_OUT,
    'K06': _surf(B_OUT, "ALMOST HORIZONTALLY FROM THE LOWER LEFT across the motorbike seat, so the notebook and "
                        "the leather case throw LONG shadows right across the vinyl and over the edge of the "
                        "seat, and the vinyl catches a long bright streak of reflected sun."),
    'K07': B_OUT,
    'K08': B_OUT,
    'K09': _surf(C_OUT, "FROM BEHIND THE SUBJECT, slightly back-lit, so the lip of the concrete step and the edge "
                        "of the hand and sleeve carry a bright rim of light while their near faces sit in open "
                        "soft shade, and the sunlit brick beyond glares pale."),
    'K10': C_OUT,
    'K11': _surf(C_OUT, "STRAIGHT DOWN FROM DIRECTLY ABOVE, so every object on the wood casts a small tight "
                        "shadow straight beneath itself with almost no sideways shadow at all - a completely "
                        "different light from the long raking table light used earlier in the film."),
    'K12': C_OUT,
    'K13': _surf(C_OUT, "AS A HARD SIDE LIGHT FROM THE RIGHT, almost parallel to the top of the wall, so each "
                        "object lays a long shadow leftwards along the brick course and the brick texture reads "
                        "strongly in raking light."),
    'K14': D_OUT,
    'K15': D_OUT,
    'K16': _surf(D_OUT, "AS A VERY SHALLOW GRAZING LIGHT skimming along the concrete almost parallel to it, so "
                        "the grain, grit and small chips of the concrete throw tiny long shadows and the surface "
                        "texture is the strongest texture in the frame."),
    'K17': D_OUT,
    'K18': _surf(D_OUT, "THROUGH THE OPEN DOORWAY IN BROKEN PATCHES, laying one bright hard-edged panel of "
                        "daylight across the reed mat from the LOWER LEFT while the rest of the mat stays in "
                        "cool open shade, so the weave of the reeds reads in the lit patch."),
    'K19': D_OUT,
    'K20': _surf(E_OUT, "FROM THE FAR SIDE OF THE FLOOR, slightly against the camera, so the top edges of the "
                        "piled envelopes are rim-lit bright and their near faces are in soft shade, and a hard "
                        "panel of doorway light lies on the tiles behind them."),
    'K21': E_OUT,
    'K22': E_OUT,
    'K23': _surf(E_OUT, "FROM HIGH ON THE UPPER LEFT AND ALMOST STRAIGHT DOWN, so the pen and the hand cast one "
                        "small hard shadow tucked tight beneath them and the paper is a bright clean plane with "
                        "no long shadow across it."),
    'K24': E_OUT,
}

# ================= KHOI BO CUC CHUNG =================

_CORE = ("COMPOSITION AND DEPTH - FOLLOW THIS EXACTLY, IT MATTERS AS MUCH AS THE SUBJECT. {cam} "
         "THE FRAME MUST READ AS THREE SEPARATE DEPTH LAYERS, EACH GRADED DIFFERENTLY. "
         "FOREGROUND LAYER: {fg} It occupies roughly 8-18% of the picture area hard against the frame edge, it is "
         "18-30 brightness units DARKER than the subject, and it is slightly out of focus. "
         "MIDGROUND LAYER: the subject itself - the SHARPEST layer, the MOST SATURATED layer and the best lit. "
         "BACKGROUND LAYER: {bg} The background MUST VISIBLY RECEDE: desaturate it by 10-18% compared with the "
         "subject, make it 8-15 brightness units BRIGHTER and paler, slightly soft, with a thin veil of "
         "atmospheric haze between it and the subject. THE THREE LAYERS MUST NOT SHARE THE SAME SATURATION - the "
         "far layer is visibly washed out and silvery while the subject keeps full colour. This is a deep frame, "
         "not a flat pasted-on backdrop. {hz} {bal} "
         "NOT ONE EXTRA PERSON in any of the three layers - the background shows the life of the village through "
         "OBJECTS ONLY, never through people. ")

HZ13 = ("HORIZON: the main horizontal division of the picture - the line where the far roofs and wall tops meet "
        "the sky - sits ABOUT ONE THIRD DOWN FROM THE TOP of the frame, so the ground and the figures fill the "
        "lower two thirds. IT MUST NOT CUT THE FRAME IN HALF ACROSS THE MIDDLE, and it must be perfectly level, not "
        "tilted.")

HZ23 = ("HORIZON: the main horizontal division of the picture - the far wall and roof line against the sky - sits "
        "ABOUT TWO THIRDS DOWN the frame, leaving a tall open band of pale sky above it. IT MUST NOT CUT THE "
        "FRAME IN HALF ACROSS THE MIDDLE, and it must be perfectly level and not tilted.")

HZO13 = ("HORIZON: no sky and no horizon is visible in this close shot; instead the strongest horizontal line in "
         "the frame - the far edge of the surface the objects lie on - sits ABOUT ONE THIRD DOWN FROM THE TOP of "
         "the frame. IT MUST NOT RUN ACROSS THE MIDDLE OF THE FRAME.")

HZO23 = ("HORIZON: no sky and no horizon is visible in this close shot; instead the strongest horizontal line in "
         "the frame - the far edge of the surface the objects lie on - sits ABOUT TWO THIRDS DOWN the frame. IT "
         "MUST NOT RUN ACROSS THE MIDDLE OF THE FRAME.")


def _bal(side, eyes, mass):
    return ("PLACEMENT AND BALANCE: the subject is NOT in the middle of the frame - its centre of interest ("
            + eyes + ") sits on the " + side + " THIRD LINE, about "
            + ("one third" if side == 'LEFT' else "two thirds") + " of the way across the frame. A heavier dark "
            "mass - " + mass + " - is placed on the OPPOSITE side so the visual weight of the whole picture "
            "still balances about the centre.")


B = {}

B['K01'] = _CORE.format(
    cam="TIGHT OBJECT CLOSE-UP, locked-off static camera at EYE LEVEL, square on to the planks.",
    fg="the black iron hinge strap and the thick near edge of the gate leaf cross the LOWER RIGHT corner of the "
       "frame in deep shade.",
    bg="through the narrow gap where the two gate leaves do not meet, a sliver of the misty lane with the ridge of "
       "a neighbour's brown-tiled roof and the very top of a bamboo clump behind it - all pale, colourless and "
       "almost dissolved in the dawn mist, and NOT ONE PERSON in it.",
    hz=HZO13.replace("the far edge of the surface the objects lie on", "the row of chalk strokes itself"),
    bal=_bal('LEFT', "the last bright chalk stroke and the chalk held at its foot",
             "the dark iron hinge strap and the shadowed gate edge"))

B['K02'] = _CORE.format(
    cam="WIDE SHOT, locked-off static camera placed SLIGHTLY HIGH, at door-lintel height, looking a little DOWN "
        "into the room.",
    fg="the dark vertical edge of the wooden door frame and the near corner of the honey-wood table cross the "
       "LOWER LEFT of the frame, and the younger brother's back and shoulder sit in that same dark foreground - "
       "THIS IS ONE OF ONLY THREE OVER-THE-SHOULDER FRAMES ALLOWED IN THE WHOLE FILM.",
    bg="the altar wall at the back, and through the open doorway on the LEFT a cold pale blue-grey slice of the "
       "misty yard with the silhouette of a glazed water jar and the top of a bamboo clump beyond it.",
    hz=HZO23.replace("the far edge of the surface the objects lie on", "the line where the back wall meets the "
                     "floor"),
    bal=_bal('RIGHT', "the seated man's eyes", "the dark door frame and the shadowed back of the standing man"))

B['K03'] = _CORE.format(
    cam="TIGHT OBJECT CLOSE-UP, locked-off static camera looking DOWN AT ABOUT 45 DEGREES across the table top.",
    fg="the near edge of the honey-wood table and the rolled dark edge of a woven reed mat cross the BOTTOM of the "
       "frame in shadow.",
    bg="the lime-washed wall and the cold blue-grey doorway far behind, thrown well out of focus and washed out "
       "almost to plain pale grey.",
    hz=HZO13,
    bal=_bal('LEFT', "the open notebook and the ivory sheets",
             "the dark bunch of motorbike keys and the folded slip in the near right of the frame"))

B['K04'] = _CORE.format(
    cam="MEDIUM-CLOSE SHOT, locked-off static camera at EYE LEVEL.",
    fg="a soft dark out-of-focus mass at the RIGHT frame edge - the corner of the altar table together with the "
       "younger brother's shoulder in shadow. NO back of a head fills this frame: this is NOT an over-the-shoulder "
       "shot.",
    bg="the altar wall with the dark carved picture frame softly out of focus behind his shoulder, and at the far "
       "LEFT a pale cold blue slice of the dawn doorway, washed out.",
    hz=HZO23.replace("the far edge of the surface the objects lie on", "the top edge of the altar table behind him"),
    bal=_bal('LEFT', "the man's eyes", "the dark altar table corner and shoulder mass at the right edge"))

B['K05'] = _CORE.format(
    cam="WIDE SHOT from a LOW camera about 60 cm above the brick paving, tilted very slightly UP.",
    fg="one big drooping BANANA LEAF hangs down into the frame from the UPPER LEFT corner, dark green and slightly "
       "out of focus.",
    bg="over the low boundary wall: a neighbour's brown-tiled roof, the top of a bamboo clump, a concrete power "
       "pole with one sagging wire, a straw stack and a thin thread of cooking smoke - all pale, hazy and "
       "desaturated in the low morning light, with NOT ONE PERSON anywhere among them.",
    hz=HZ23,
    bal=_bal('RIGHT', "the creditor's eyes at the open gate",
             "the dark banana leaf and the long shadows thrown left across the brick"))

B['K06'] = _CORE.format(
    cam="OBJECT CLOSE-UP, locked-off static camera looking DOWN AT ABOUT 60 DEGREES onto the motorbike seat.",
    fg="the curve of the dark handlebar and the brake lever cross the UPPER LEFT corner of the frame in shadow.",
    bg="far below and behind the seat, the sunlit brick paving of the yard and the foot of the whitewashed wall, "
       "thrown right out of focus and bleached pale by the low sun.",
    hz=HZO13,
    bal=_bal('RIGHT', "the open ash-grey notebook with its black elastic band",
             "the dark handlebar and the deep shadow under the seat on the left"))

B['K07'] = _CORE.format(
    cam="MEDIUM SHOT, locked-off static camera at EYE LEVEL.",
    fg="a bamboo fence stake and a length of washing line with one pale cloth hanging on it cross the LOWER RIGHT "
       "corner, dark and out of focus. The camera is NOT placed behind anybody's shoulder.",
    bg="beyond the low wall a straw stack, a bamboo-slat chicken coop and a row of vegetable beds, all hazy, pale "
       "and desaturated, with NOT ONE PERSON among them.",
    hz=HZ13,
    bal=_bal('RIGHT', "the creditor's eyes", "the dark bamboo stake and washing line at the lower left"))

B['K08'] = _CORE.format(
    cam="MEDIUM SHOT from a SLIGHTLY LOW camera standing in the yard, looking a little UP at the verandah.",
    fg="the brim of a conical palm-leaf hat hung on the verandah post at the LEFT frame edge, dark against the "
       "light and out of focus.",
    bg="the white lime wall, a brown glazed water jar, and past the end of the verandah a bright hazy strip of "
       "yard with a bamboo top and a neighbour's tiled roof above it - pale and washed out.",
    hz=HZ13,
    bal=_bal('RIGHT', "the old aunt's eyes", "the dark hat brim and verandah post at the left edge"))

B['K09'] = _CORE.format(
    cam="OBJECT CLOSE-UP from a VERY LOW camera almost down at the level of the concrete step edge.",
    fg="the dark shoulder and handle of a brown glazed water jar at the RIGHT frame edge, out of focus.",
    bg="the sunlit brick yard running away behind, bleached and hazy, with the out-of-focus foot of the boundary "
       "wall and a washing line sagging across it.",
    hz=HZO23.replace("the far edge of the surface the objects lie on", "the lip of the concrete step"),
    bal=_bal('LEFT', "the hand holding the old phone", "the dark water jar at the right edge"))

B['K10'] = _CORE.format(
    cam="MEDIUM-CLOSE SHOT, locked-off static camera at EYE LEVEL.",
    fg="the square verandah post at the RIGHT frame edge in deep shade, with the loose strip of white cloth tied "
       "to it drifting across that corner.",
    bg="the lime-washed wall close behind him, and at the far LEFT a bright out-of-focus slice of the sunlit yard "
       "with a tiled roof beyond it, pale and hazy.",
    hz=HZO23.replace("the far edge of the surface the objects lie on", "the line where the wall meets the step"),
    bal=_bal('LEFT', "the younger brother's eyes", "the dark verandah post and white cloth at the right edge"))

B['K11'] = _CORE.format(
    cam="OBJECT CLOSE-UP, locked-off static camera looking STRAIGHT DOWN FROM ABOVE at about 80 degrees onto the "
        "table top - a plan view, clearly different from the 45 degree table angle used earlier.",
    fg="the near edge of the table and the dark top rail of a low wooden stool cross the BOTTOM LEFT corner of the "
       "frame.",
    bg="the patterned cement floor tiles far below past the table edge, out of focus and pale.",
    hz=HZO13,
    bal=_bal('RIGHT', "the fingertip resting on the lower ruled line of the ash-grey notebook",
             "the dark stool rail and table edge at the lower left"))

B['K12'] = _CORE.format(
    cam="MEDIUM SHOT, locked-off static camera at EYE LEVEL in the lane.",
    fg="a thin leafy branch hangs down into the frame from the UPPER RIGHT corner, dark and out of focus. The "
       "camera is NOT placed behind anybody's shoulder and no back of a head fills this frame.",
    bg="the lane running away between its two brick walls to a bright hazy opening where a tiled roof, a bamboo "
       "top and a leaning concrete power pole show - all pale and desaturated, and NOT ONE PERSON in the lane.",
    hz=HZ23,
    bal=_bal('LEFT', "the sister's eyes", "the dark leafy branch and the shadowed near wall at the right"))

B['K13'] = _CORE.format(
    cam="OBJECT CLOSE-UP, locked-off static camera looking ALONG the top of the brick wall at a shallow 30 "
        "degrees, almost at surface level.",
    fg="a tuft of dry grass growing out of a joint in the wall at the BOTTOM LEFT corner, dark and out of focus.",
    bg="the lane and the far brick wall beyond, strongly out of focus, bleached pale and hazy by the sun.",
    hz=HZO23.replace("the far edge of the surface the objects lie on", "the far edge of the wall top"),
    bal=_bal('RIGHT', "the pale pink slip pulled out of the row with a chip of brick laid on its corner",
             "the dark tuft of grass and the shadowed near wall face at the lower left"))

B['K14'] = _CORE.format(
    cam="WIDE SHOT from a LOW camera about 70 cm above the brick paving.",
    fg="the square verandah post with the loose white cloth tied to it stands at the RIGHT frame edge in deep "
       "shade, and the younger brother's back and shoulder sit in that same band of verandah shadow - THIS IS THE "
       "SECOND OF ONLY THREE OVER-THE-SHOULDER FRAMES ALLOWED IN THE WHOLE FILM.",
    bg="over the low wall: a neighbour's tiled roof, the top of a bamboo clump, a concrete power pole with sagging "
       "wires, a straw stack and far off one glint of sun on a pond - all bleached pale and hazy by the glare, "
       "with NOT ONE PERSON among them.",
    hz=HZ13,
    bal=_bal('LEFT', "the eldest brother's eyes out in the sunlit yard",
             "the dark verandah post, the deep shade band and the shadowed back at the right edge"))

B['K15'] = _CORE.format(
    cam="MEDIUM SHOT, locked-off static camera at EYE LEVEL.",
    fg="the edge of the brown verandah roof tiles cuts across the TOP of the frame in deep shade, with one dark "
       "rafter end showing.",
    bg="the white house wall and, past the end of it, a glimpse of bright hazy yard with a tiled roof and a bamboo "
       "top above the wall, pale and washed out.",
    hz=HZO13.replace("the far edge of the surface the objects lie on", "the dark edge of the verandah roof tiles"),
    bal=_bal('RIGHT', "the eldest brother's eyes in the sun",
             "the dark roof edge above and the deep verandah shade at the left, where the younger brother stands "
             "far back as a small dark figure"))

B['K16'] = _CORE.format(
    cam="OBJECT CLOSE-UP from a VERY LOW camera looking ACROSS the concrete step surface at a shallow 20 degrees, "
        "almost lying on the concrete.",
    fg="the dark foot of the square verandah post at the LEFT frame edge.",
    bg="the blazing brick yard past the lip of the step, completely out of focus and bleached to a pale haze.",
    hz=HZO13.replace("the far edge of the surface the objects lie on", "the lip of the concrete step"),
    bal=_bal('RIGHT', "the pale pink slip lying flat on the concrete",
             "the dark post foot and the deep shadow along the left of the frame"))

B['K17'] = _CORE.format(
    cam="MEDIUM SHOT from a LOW camera about 60 cm above the brick paving, looking slightly UP so the verandah "
        "roof beam crosses the TOP of the frame.",
    fg="a dark wooden verandah beam crosses the TOP of the frame, and the hard shadow of the verandah roof lies "
       "across the brick along the BOTTOM edge. The camera is NOT behind anybody's shoulder.",
    bg="the lime-washed wall, the closed gate and a neighbour's roof beyond it, pale and hazy in the glare.",
    hz=HZO13.replace("the far edge of the surface the objects lie on", "the dark verandah beam"),
    bal=_bal('RIGHT', "the eldest brother's eyes",
             "the dark beam above and the long shadow thrown on the white wall at the left"))

B['K18'] = _CORE.format(
    cam="OBJECT CLOSE-UP, locked-off static camera looking DOWN AT ABOUT 50 DEGREES onto a woven reed mat spread "
        "on the patterned cement floor.",
    fg="the rolled dark edge of the reed mat and a corner of bare floor tile cross the BOTTOM of the frame.",
    bg="the carved foot of the altar table and a hard bright panel of doorway light lying on the tiles behind, out "
       "of focus and pale.",
    hz=HZO13.replace("the far edge of the surface the objects lie on", "the far edge of the reed mat"),
    bal=_bal('LEFT', "the notebook spine with the three ivory sheets fitted against it",
             "the dark rolled mat edge and floor shadow at the lower right"))

B['K19'] = _CORE.format(
    cam="WIDE SHOT, locked-off static camera at EYE LEVEL.",
    fg="the dark shoulder and handle of a big brown glazed water jar fill the LOWER LEFT corner of the frame, out "
       "of focus.",
    bg="the low boundary wall with a straw stack and a neighbour's brown-tiled roof rising behind it, plus a "
       "bamboo top and a power pole, all bleached and hazy, with NOT ONE PERSON among them.",
    hz=HZ13,
    bal=_bal('RIGHT', "the old aunt's eyes", "the dark water jar at the lower left"))

B['K20'] = _CORE.format(
    cam="OBJECT CLOSE-UP, locked-off static camera looking DOWN AT ABOUT 60 DEGREES onto the pale patterned cement "
        "floor tiles of the main room.",
    fg="the dark carved foot of the altar table crosses the UPPER LEFT corner of the frame.",
    bg="a hard bright panel of noon doorway light lying on the tiles far behind the envelopes, out of focus and "
       "glaring pale.",
    hz=HZO23.replace("the far edge of the surface the objects lie on",
                     "the hard edge of the panel of doorway light on the floor"),
    bal=_bal('LEFT', "the stack of ivory and pale pink envelopes",
             "the dark altar-table foot and its shadow at the upper left"))

B['K21'] = _CORE.format(
    cam="WIDE SHOT, locked-off static camera at EYE LEVEL.",
    fg="the younger brother's back and near shoulder stand at the LEFT frame edge inside the verandah shade, "
       "together with the dark square post beside him - THIS IS THE THIRD AND LAST OVER-THE-SHOULDER FRAME "
       "ALLOWED IN THE WHOLE FILM.",
    bg="the half-open gate with its row of chalk strokes, and beyond it the blazing empty earth lane with a tiled "
       "roof ridge and a bamboo top bleached almost white by the noon glare - NOT ONE PERSON out there, no crowd, "
       "no onlookers, no vehicle.",
    hz=HZ13,
    bal=_bal('RIGHT', "the creditor's eyes", "the dark post and the shadowed back at the left edge"))

B['K22'] = _CORE.format(
    cam="MEDIUM SHOT, locked-off static camera at EYE LEVEL.",
    fg="the rear wheel and mudguard of a bicycle leaning against the wall fill the RIGHT frame edge, dark and out "
       "of focus. The camera is NOT behind anybody's shoulder.",
    bg="the white wall, the gate, a glazed jar and a neighbour's tiled roof above the wall, all pale, hazy and "
       "desaturated in the noon glare.",
    hz=HZ13,
    bal=_bal('LEFT', "the creditor's eyes", "the dark bicycle wheel at the right edge"))

B['K23'] = _CORE.format(
    cam="OBJECT CLOSE-UP, locked-off static camera looking DOWN AT ABOUT 40 DEGREES ACROSS the honey-wood table, "
        "from the short end of the table rather than the long side.",
    fg="the near table edge and the dark back rail of a low stool cross the BOTTOM RIGHT corner of the frame.",
    bg="the white wall and the glaring noon doorway far behind, strongly out of focus and bleached nearly white.",
    hz=HZO13,
    bal=_bal('LEFT', "the two empty ruled lines on the flat sheet of paper",
             "the dark stool rail and table edge at the lower right"))

B['K24'] = _CORE.format(
    cam="TIGHT OBJECT CLOSE-UP, locked-off static camera at EYE LEVEL, square on to the planks.",
    fg="the black iron hinge strap and the thick near edge of the gate leaf cross the LEFT side of the frame in "
       "deep shade.",
    bg="through the wide gap where the gate now stands further open, the blazing empty earth lane with a tiled "
       "roof ridge, a bamboo top and a power pole bleached pale by the noon glare - and NOT ONE PERSON in it.",
    hz=HZO13.replace("the far edge of the surface the objects lie on", "the upper row of fifteen old chalk strokes"),
    bal=_bal('RIGHT', "the single bright new chalk stroke starting the lower row",
             "the dark iron hinge strap and shadowed gate edge at the left"))


# ============ DOI MAT NEN cho K18 (chieu coi) va K20 (nen gach hoa) ============
# Luat: mat ban go nhieu nhat 3 canh -> giu K03, K11, K23; doi K18 va K20.

SET_MAT = ("SET - a WOVEN REED SLEEPING MAT of pale straw yellow spread flat on the PALE PATTERNED CEMENT FLOOR "
           "TILES of the main room of the village house, the carved foot of the dark altar table and a bright "
           "sunlit doorway softly out of focus behind. The weave of the reeds runs in clear fine stripes. ")

SET_FLOOR = ("SET - the PALE PATTERNED CEMENT FLOOR TILES of the main room of the village house, a worn pale grey "
             "and cream tile pattern, with the carved foot of the dark altar table and a bright sunlit doorway "
             "softly out of focus behind. ")

DOI_NEN = {
    'K18': [
        ('__SET_TABLE__', SET_MAT),
        ("Two hard edges touch the frame border for stability: the near edge of the honey-wood table across the "
         "BOTTOM frame border and the vertical table leg down the side of the frame. ",
         "Two hard edges touch the frame border for stability: the rolled edge of the reed mat across the BOTTOM "
         "frame border and the dark vertical carved foot of the altar table down the side of the frame. "),
        ("lying OPEN AND FACE-UP ON ITS SPINE so the stitched gutter runs across the frame",
         "lying OPEN AND FACE-UP ON ITS SPINE ON THE REED MAT so the stitched gutter runs across the frame"),
    ],
    'K20': [
        ('__SET_TABLE__', SET_FLOOR),
        ("ON THE TABLE: ", "ON THE FLOOR TILES: "),
        ("enters from the NEAR side at the opposite corner of the table",
         "enters from the NEAR side at the opposite corner of the frame"),
        ("A WIDE EMPTY STRETCH OF BARE WOOD lies between the two hands",
         "A WIDE EMPTY STRETCH OF BARE FLOOR TILE lies between the two hands"),
        ("Two hard edges touch the frame border for stability: the near edge of the honey-wood table across the "
         "BOTTOM frame border and the vertical table leg down the side of the frame. ",
         "Two hard edges touch the frame border for stability: the straight joint line between two floor tiles "
         "across the BOTTOM frame border and the dark vertical carved foot of the altar table down the side of "
         "the frame. "),
    ],
}

# ====== GIAM CANH QUAY SAU GAY: chi giu K02, K14, K21 ======
GIAU_MAT = {
 'K05': [("He stands INSIDE the sunlit brick yard in the FOREGROUND at the RIGHT, nearer the camera, turned away "
          "at a three-quarter BACK angle so the camera sees his BACK and the back of his head - HIS FACE IS "
          "COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one eye.",
          "He stands SMALL AND FAR BACK inside the sunlit brick yard on the RIGHT-HAND side, his whole body "
          "visible but only about half the height of the man at the gate, FACING AWAY towards the house with his "
          "head turned fully away, so NOT ONE PART OF HIS FACE IS VISIBLE AT ANY POINT, not in profile, not one "
          "eye. He is NOT in the foreground and the camera is NOT placed behind his shoulder - he is a small "
          "distant figure, not a blocking mass.")],
 'K12': [("He stands BEHIND HER in the near foreground at the LEFT, with his BACK FULLY TURNED TO THE CAMERA - "
          "only his back, his shoulders, the creased white shirt, the black cloth band on his left sleeve and the "
          "back of his head are visible.",
          "Only his NEAR FOREARM, his near SHOULDER and the black cloth band on his left sleeve enter the frame at "
          "the RIGHT-HAND EDGE, everything else of him cropped away by the frame border, so NOT ONE PART OF HIS "
          "HEAD is inside the picture at all. The camera is NOT placed behind his shoulder and there is NO back "
          "of a head in the foreground.")],
 'K15': [("He stands FURTHER BACK, UP ON THE RAISED STEP in the LEFT HALF of the frame INSIDE THE BAND OF VERANDAH "
          "SHADOW, turned away from the camera so that ONLY HIS SHOULDERS AND THE NAPE OF HIS NECK are seen - HIS "
          "FACE IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one eye.",
          "He stands FAR BACK, UP ON THE RAISED STEP in the LEFT HALF of the frame, DEEP INSIDE the band of "
          "verandah shadow, a SMALL DARK FIGURE whose head and face are swallowed completely by the shade so that "
          "NOTHING of his face can be made out at any point, not in profile, not one eye. He is NOT in the "
          "foreground and the camera is NOT behind his shoulder.")],
 'K17': [("He stands FURTHER BACK, UP ON THE RAISED STEP in the LEFT HALF of the frame INSIDE THE BAND OF VERANDAH "
          "SHADOW, turned away at a three-quarter BACK angle so the camera sees his BACK and the back of his head "
          "- HIS FACE IS COMPLETELY HIDDEN AND MUST NOT BE VISIBLE AT ANY POINT, not in profile, not one eye.",
          "He is shown ONLY as a pair of brown plastic sandals and faded clay-brown trouser legs standing on the "
          "raised step at the LEFT, with his long dark shadow thrown up the white wall beside him; his head and "
          "his whole face are ABOVE THE TOP EDGE OF THE FRAME and are never visible at any point, not in profile, "
          "not one eye. The camera is NOT behind his shoulder.")],
}
