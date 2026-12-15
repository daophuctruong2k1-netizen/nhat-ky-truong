# -*- coding: utf-8 -*-
"""Sinh 18 prompt video Tap 1 "NGUOI NGOAI". Moi file 1 DONG DUY NHAT.
Theo dung khuon da chung minh dat o Tiem Vang Co Bay (T2-C01_v2, T3-C24)."""
import io, os, re

NEG = ("Negative prompt: dolly in, push in, zoom in, zoom, camera move, moving camera, crane shot, "
       "handheld, parallax, reframing, cut, scene change, subtitles, captions, on-screen text, "
       "burned-in lettering, Vietnamese words on screen.")

FICT = ("FICTIONAL 3D ANIMATED CARTOON SHORT FILM. The uploaded picture is a frame from a 3D "
        "animated cartoon movie, not a photograph. Every character in it is a stylized invented "
        "cartoon character with rounded cartoon features; none of them is a real person and none of "
        "them resembles any real individual. It is a warm everyday family story set in a village house.")

LOCK = ("ABSOLUTELY LOCKED-OFF TRIPOD CAMERA: the camera is bolted to a tripod and NEVER moves, NEVER "
        "pushes in, NEVER pulls back, NEVER pans or tilts; the focal length and framing are frozen; the "
        "first frame and the last frame must be identical in framing, scale and background position. "
        "Use the uploaded image as the FIRST FRAME and keep it as the exact starting point - same framing, "
        "same people, same poses, same clothes, same objects, same colours, same background.")

STYLE = ("STYLE LOCK: 3D PIXAR-STYLE CARTOON RENDER, rounded stylized cartoon facial features and "
         "proportions, soft cel-like cartoon shading, NOT photorealistic, NOT realistic skin texture, "
         "animated movie look, vertical 9:16, DEEP FOCUS - everything razor sharp front to back, no bokeh, "
         "nothing blurred. Keep the exposure and colour of the uploaded image unchanged for all 10 seconds: "
         "cool neutral daylight, low muted saturation, no global orange or amber wash, nothing crushed to "
         "pure black, no blown-out pure white, no bloom, no light flare, and the lighting must NOT change "
         "during the clip.")

NOEXTRA = ("DO NOT create extra people, DO NOT duplicate or clone any body, DO NOT swap or change outfits, "
           "DO NOT change faces or hair, DO NOT change the set, DO NOT let anybody new walk into the frame.")

SPEECH = ("SPEECH DELIVERY, most important: clear natural Vietnamese with correct tones, slow and distinctly "
          "articulated, calm steady pace, every word fully pronounced and separated; do NOT rush, do NOT slur "
          "or mumble, add NO extra words and NO extra sentences beyond the lines listed; no other voices, no "
          "background chatter, no music, clean dialogue audio only.")

NOTEXT = ("ABSOLUTELY NO TEXT, NO SUBTITLES, NO CAPTIONS, NO WATERMARK, NO LETTERING BURNED INTO THE PICTURE - "
          "dialogue is heard as voice audio only; any paper, booklet, exercise book or phone screen shows only "
          "blurred unreadable wavy marks and at most one round red thumbprint or seal.")

TAIL = ("STATIC CAMERA: locked-off shot, no zoom, no camera movement, no cuts (not photorealistic). Single "
        "continuous take, framing and background of the last frame identical to the first frame. NO ZOOM TEST: "
        "before finishing, compare your last frame with the first frame - every wall, door frame, cabinet, bed, "
        "table and floor must be at exactly the same size and the same position in the frame; if anything has "
        "grown larger or shifted you have moved the camera and must redo it with zero camera motion. FINAL "
        "REMINDER: zero camera motion of any kind - no dolly, no push-in, no slow zoom, no drift, no parallax; "
        "only the people and the small objects move.")

# giong tung nhan vat
V = {
 'HANH': "natural Vietnamese woman's voice (36), quiet, tired, gentle, never shrill, never crying out loud",
 'DUNG': "natural Vietnamese man's voice (46), firm, flat and a little impatient, speaking at normal volume, never screaming",
 'TUYET': "natural Vietnamese woman's voice (44), polite, cool, measured, almost friendly on the surface",
 'BAHX': "natural elderly Vietnamese countryside woman's voice (60), warm, gentle, unhurried",
 'CANBO': "natural Vietnamese man's voice (40), neutral and administrative, matter-of-fact",
 'ME': "natural elderly Vietnamese woman's voice (70), thin, warm, slow and a little frail",
}

C = {}

C['C01'] = u"""
This is a calm everyday conversation between a brother and his younger sister in the back bedroom of the family house; they are calm and polite with each other.
EXACTLY 2 PEOPLE in the shot and nobody else: Hanh (36, low ponytail, no make-up, dusty-pink short-sleeve blouse) in close-up filling about half the vertical frame, and at the LEFT frame edge ONLY the blue-grey shirted shoulder and upper arm of HER OLDER BROTHER standing beside her - HIS FACE IS NEVER VISIBLE IN ANY FRAME, not even partly, and the camera never turns towards him. SET (unchanged): the mother's small back bedroom - white lime-washed walls, a plain low wooden plank bed with a pale straw sleeping mat, one high small window with a thin white curtain, a small bedside table with a lamp, pale cement floor.
ACTION over the full 10 seconds, small and restrained: the blue-grey shoulder at the left edge stays exactly where it is and never turns; Hanh keeps the stack of NINE pale-blue exercise books pressed against her chest with both arms and does NOT hand anything over and does not step back; she blinks slowly once at about 5.5s and her chin lifts a few millimetres when she answers. No big arm swings, nobody walks out of frame.
LIP RULE BY THE CLOCK, strict: from 0.0s to 5.9s NOBODY in the frame opens their mouth - the man's two lines are PURE OFF-FRAME VOICE-OVER from a face that is not in the picture; Hanh's upper lip and lower lip TOUCH EACH OTHER in every single frame between 0.0s and 5.9s, no teeth ever visible, no jaw movement, no breathing mouth. ONLY from 6.0s to 8.2s do Hanh's lips move and visibly open and close, in natural Vietnamese lip-sync. After 8.2s her lips close again and stay closed.
THERE ARE EXACTLY 3 SPOKEN LINES in the whole clip, in this order, all finished before the 10-second end. LINE 1 - MAN'S VOICE OFF-FRAME at about 0.5s: "Dua cuon so do day." (%(DUNG)s). LINE 2 - THE SAME MAN'S VOICE OFF-FRAME at about 2.6s: "Chieu nay anh phai mang len huyen." (%(DUNG)s). LINE 3 - HANH at about 6.0s: "Trong buong me." (%(HANH)s).
SILENCE from 8.2s to the end: nobody speaks, Hanh just holds the books, eyes steady, not angry, not crying.
"""

C['C02'] = u"""
EXACTLY 2 PEOPLE in the shot and nobody else: Hanh (36, low ponytail, dusty-pink short-sleeve blouse) in the yard, and the neighbour woman (about 60, grey hair in a small bun, pale green floral cotton shirt) standing OUTSIDE the green metal gate looking in. SET (unchanged): the sunlit front yard of a village house - pale red-orange brick paving, a low whitewashed wall, the green metal gate at the back, two pots of green leaves, a plain bamboo drying rack at the right edge, clear blue sky at the top edge of the frame.
ACTION over the full 10 seconds, small and slow: Hanh spreads the mother's pale straw sleeping mat over the bamboo drying rack and smooths it flat with one open palm, two unhurried strokes; she is SMILING warmly while she speaks the first line; the smile fades on the second line; on the neighbour woman's line Hanh's hand stops on the mat. The neighbour woman stays outside the gate with her hands at her sides and never comes in.
LIP RULE BY THE CLOCK, strict: from 0.0s to 6.5s ONLY Hanh's lips move and visibly open and close; the neighbour woman's upper and lower lips TOUCH in every single frame of 0.0-6.5s, no teeth visible, and she makes NO hand gesture. From 6.6s to 8.6s ONLY the neighbour woman's lips move and visibly open and close; Hanh's mouth stays fully closed with the lips touching and her smile drops. Natural Vietnamese lip-sync.
THERE ARE EXACTLY 3 SPOKEN LINES in the whole clip, in this order. LINE 1 - HANH at about 0.5s, smiling: "Chieu nay phoi nang xong la me nam thich lam." (%(HANH)s). LINE 2 - HANH at about 4.0s, smile fading: "Quen tay roi." (%(HANH)s). LINE 3 - THE NEIGHBOUR WOMAN at about 6.6s, gently: "Ba cu di roi ma." (%(BAHX)s).
SILENCE from 8.6s to the end: nobody speaks, Hanh's hand rests on the mat.
"""

C['C03'] = u"""
EXACTLY 4 PEOPLE in the shot and nobody else, with ONLY 2 FACES clearly visible: the neighbour woman (about 60, grey bun, pale green floral shirt) and Dung (46, neat short hair, polished blue-grey shirt) sitting at the light-wood table - these two have readable faces; Tuyet (44, short permed hair, dark purple-navy small-floral blouse) stands at the frame EDGE pouring water, only half of her is in frame; Hanh (36, dusty-pink blouse) stands at the OPPOSITE frame edge holding a tray, only half of her is in frame. SET (unchanged): the middle room of the village house - white lime-washed walls, the mother's altar with an incense bowl and yellow chrysanthemums in the background, pale cement floor.
ACTION over the full 10 seconds, small and restrained: the neighbour woman glances ONCE towards the back garden then turns back to Dung; Dung leans back; Hanh sets the tray of water glasses down on the table without looking at anyone and does NOT answer; Tuyet, at the frame edge, is pouring water and STOPS her pouring hand for one single beat at about 4.5s then goes on pouring - a small quiet detail, no camera emphasis, no zoom towards her, nobody looks at her.
LIP RULE BY THE CLOCK, strict: from 0.5s to 4.0s ONLY the neighbour woman's lips move and visibly open and close, while DUNG, TUYET and HANH all keep their upper and lower lips TOUCHING in every frame with no teeth visible and no hand gestures. From 5.0s to 6.4s ONLY Dung's lips move, while the neighbour woman, Tuyet and Hanh all keep their mouths fully closed. TUYET AND HANH NEVER SPEAK - their lips stay pressed together for all 10 seconds. There is NO off-frame voice and no third voice.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip. LINE 1 - THE NEIGHBOUR WOMAN at about 0.5s: "Manh vuon sau nha gio chu con tinh vao khong?" (%(BAHX)s). LINE 2 - DUNG at about 5.0s, dismissive: "Con gi ma tinh?" (%(DUNG)s).
SILENCE from 7.0s to the end, almost three seconds: NOBODY speaks at all, Hanh stands completely still with her eyes down - her silence is the answer.
"""

C['C04'] = u"""
EXACTLY 3 PEOPLE in the shot and nobody else, with ONLY 1 FACE clearly visible: Hanh (36, low ponytail, dusty-pink blouse) in close-up at eye level; the man in the polished BLUE-GREY shirt stands with his BACK fully turned to camera filling about one third of the frame at the right - HIS FACE AND MOUTH ARE NEVER VISIBLE IN ANY FRAME and he never turns around; the neighbour woman is a small soft figure out at the gate behind him. SET (unchanged): the sunlit front yard - pale red-orange brick paving, low whitewashed wall, green metal gate.
ACTION over the full 10 seconds, small and slow: Hanh pulls her hand back from the tray and lets it fall to her side; the back-turned man gestures once with an open hand towards the neighbour woman at the gate, keeping his back to camera the whole time; Hanh looks straight ahead, not at him.
LIP RULE BY THE CLOCK, strict: from 0.0s to 5.9s NOBODY whose face is visible opens their mouth - the speaking man is turned away so his mouth is never seen at any point; Hanh's upper lip and lower lip TOUCH EACH OTHER in every single frame between 0.0s and 5.9s, NO teeth visible at all, no jaw movement, no mouthing along with the man's words. ONLY from 6.0s to 6.8s do Hanh's lips open and close once, for that single short word, then close again.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip. LINE 1 - THE BACK-TURNED MAN at about 0.5s, speaking to the neighbour woman at the gate, face never seen: "Con gai di lay chong roi thi la nguoi ngoai, ba tinh giup cho dung." (%(DUNG)s). LINE 2 - HANH at about 6.0s, very quietly: "Da." (%(HANH)s).
SILENCE from 7.5s to the end: Hanh keeps looking straight ahead, lips closed, no tears, no trembling.
"""

C['C05'] = u"""
A CLOSE-UP OF OBJECTS AND HANDS - there is NO fully visible face in this shot: only Hanh's hands and the lower part of her face enter the frame. EXACTLY 1 PERSON partly in shot and nobody else. SET (unchanged): inside the mother's small bedroom - white lime-washed walls, the open wooden drawer of the low light-wood cabinet holding a stack of NINE pale-blue exercise books with one handwritten sheet lying on top of them bearing a round RED THUMBPRINT at its lower corner, the plank bed behind, and an old tin biscuit box sitting on the floor under the furniture, clearly visible. A diagonal shaft of daylight from the high window.
ACTION over the full 10 seconds: Hanh is already holding the open red-covered land-title booklet up in her raised right hand, exactly as in the image, and she keeps holding it all 10 seconds. Her LEFT hand hovers over the handwritten sheet with the red thumbprint lying on the stack of nine exercise books, STOPS completely still for one clear beat at about 2.5s, then draws back WITHOUT touching the sheet, and at about 6.5s she pushes the drawer shut with that hand. The old tin biscuit box on the floor stays visible and untouched all 10 seconds - nobody looks at it, nobody touches it, no camera emphasis on it. No readable writing anywhere, only wavy marks and the red thumbprint.
LIP RULE BY THE CLOCK, strict: from 0.0s to 4.5s there is NO SPEECH AT ALL and no mouth in the frame moves - only the sound of the drawer and of paper; the visible lower half of Hanh's face keeps its lips closed and touching. Hanh's lips move ONLY from 4.6s to 5.8s. The man is NEVER in the frame at all - his line at 7.0-8.4s is a PURE OFF-FRAME VOICE from outside the room, and during it NO mouth in the frame moves and Hanh's lips stay fully closed and touching.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip, and the first 4 seconds are completely silent. LINE 1 - HANH at about 4.6s, calling out towards the door: "So day anh." (%(HANH)s). LINE 2 - A MAN'S VOICE OFF-FRAME, from outside the room, never seen, at about 7.0s: "Mo ra toi coi." (%(DUNG)s).
SILENCE from 8.4s to the end: her hand rests on the closed drawer.
"""

C['C06'] = u"""
EXACTLY 5 PEOPLE in the shot and nobody else, with ONLY 2 FACES clearly visible: Dung (46, polished blue-grey shirt) and Tuyet (44, dark purple-navy small-floral blouse) - these two have readable faces; Hanh (dusty-pink blouse) is seen ONLY FROM BEHIND standing on the doorstep, her face never visible; and two neighbours are distant small background figures outside the green gate with no readable faces. SET (unchanged): the sunlit front yard - pale red-orange brick paving, low whitewashed wall filling more than a fifth of the frame, green metal gate, blue sky at the top edge, two short bamboo stakes standing in the yard, and a grey plastic stool in the middle of the yard with the open red land-title booklet lying on it.
ACTION over the full 10 seconds, small and slow: Dung bends down and finishes knotting his end of the WHITE NYLON ROPE onto the left-hand bamboo stake while Tuyet, on the far side, holds and settles her end on the right-hand stake, so the rope lies straight and taut across the brick yard dividing it in two; both of them then straighten up slightly and stay where they are; Hanh stands on the doorstep with her back to camera and NEVER steps across the rope and never turns around. Nobody walks out of frame, no big arm swings.
LIP RULE BY THE CLOCK, strict: from 0.5s to 5.0s ONLY Dung's lips move and visibly open and close, while TUYET keeps her upper and lower lips TOUCHING in every frame with no teeth visible and only holds the rope. From 6.2s to 7.2s ONLY Tuyet's lips move and visibly open and close, while DUNG's mouth stays fully closed with the lips touching. HANH IS SILENT the entire clip and is seen only from behind. THE TWO BACKGROUND NEIGHBOURS NEVER OPEN THEIR MOUTHS. There is no off-frame voice and no third voice.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip. LINE 1 - DUNG at about 0.5s: "Chin nam anh gui tien ve deu, thuoc thang cua me anh lo du." (%(DUNG)s). LINE 2 - TUYET at about 6.2s, flat and short: "Chia doi." (%(TUYET)s).
SILENCE from 7.4s to the end: nobody speaks; the white rope just lies still across the bricks.
"""

C['C07'] = u"""
A CLOSE-UP WITH EXACTLY 1 CLEARLY VISIBLE FACE: Tuyet (44, short permed hair, thin gold necklace, reading glasses pushed up on her head, dark purple-navy small-floral blouse) - her face fills about a third to a half of the vertical frame, camera exactly at EYE LEVEL, never tilted up from below. At the LEFT frame edge in the near foreground there is ONLY a DUSTY-PINK shirted shoulder belonging to Hanh - that face is NEVER in the frame. Two neighbours are distant background figures outside the gate, no readable faces. The WHITE NYLON ROPE runs straight across the frame just under Tuyet's chin, a bamboo stake touches the left frame border and the edge of the whitewashed wall touches the right frame border. NO bokeh, nothing blurred.
ACTION over the full 10 seconds, small and restrained: Tuyet stands on the FAR side of the white rope and points once towards the back room with a small HALF-SMILE, lips closed, never a wide open-mouth smile and never showing teeth in a smile; she lowers her pointing hand at about 7.0s; the dusty-pink shoulder in the foreground never moves across the rope.
LIP RULE, strict: ONLY TUYET SPEAKS in this clip. Hers is the only visible mouth in the frame; the foreground shoulder has no face in frame; there is NO off-frame voice and NO second speaker anywhere in the 10 seconds. Natural Vietnamese lip-sync on her two lines only; her lips are closed and touching at all other times.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip, both by Tuyet. LINE 1 at about 0.5s, calm and polite: "Co cu o lai cai buong sau, chung toi khong duoi co dau." (%(TUYET)s). LINE 2 at about 5.6s, shorter, same polite tone: "O nho thoi." (%(TUYET)s).
SILENCE from 7.0s to the end: Tuyet holds her half-smile and says nothing more.
"""

C['C08'] = u"""
A CLOSE-UP WITH EXACTLY 1 CLEARLY VISIBLE FACE and EXACTLY 1 PERSON in the frame: Hanh (36, low ponytail, dusty-pink blouse), camera at EYE LEVEL. On the white wall at the RIGHT of the frame there is the cast SHADOW of a woman standing outside the frame - only the shadow, never the person. SET (unchanged): the mother's bedroom at night - white lime-washed wall, the low wooden plank bed with the pale straw sleeping mat, the bedside table with a warm lamp as the only light source, the window reading clear NAVY-BLUE night sky, never pure black; the white wall stays plainly legible as WHITE.
ACTION over the full 10 seconds, small and slow: Hanh sits down on the edge of the mother's wooden plank bed and lays one open palm flat on the straw mat, then lets it rest there. The shadow on the white wall FREEZES completely still from about 7.0s to 9.0s - it does not grow, does not move closer and does not leave.
LIP RULE, strict: Hanh is the ONLY person in the frame and the ONLY voice in the clip; there is NO off-frame voice and NO second speaker; the shadow belongs to someone who never speaks and never appears. Her lips move and visibly open and close only on her two lines and are closed and touching at all other times. Natural Vietnamese lip-sync.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip, both by Hanh. LINE 1 at about 0.5s, quiet, not angry, not crying: "Chi yen tam, chin nam nay em ngu ngay canh giuong me." (%(HANH)s). LINE 2 at about 5.4s, shorter: "Quen buong do roi." (%(HANH)s).
SILENCE from 7.0s to the end: nobody speaks, Hanh's hand stays on the mat, the shadow on the wall holds still.
"""

C['C09'] = u"""
A CLOSE-UP OF OBJECTS AND HANDS AT NIGHT. Only ONE person is in the shot and only the lower part of his face - his chin and mouth - is visible in the top-left corner, exactly as in the picture; his eyes and forehead are outside the frame and the camera never moves to show them. SET (unchanged): the middle room at night lit by a desk lamp, white lime-washed wall still legible as white, the window reading clear NAVY-BLUE night sky and never pure black. No readable writing at all - the booklet shows only wavy unreadable marks and ONE round red seal.
ACTION over the full 10 seconds, small and slow: the man's hand turns ONE page of the booklet; his index finger rests on the page, stops for one clear beat on a box on the page at about 3.0s and then slides past it without really reading; he is already holding the phone to his ear with the other hand and keeps it there for all 10 seconds; the phone screen shows only a round grey avatar shape and two plain round coloured buttons, no words. The gold watch stays on his left wrist.
LIP RULE BY THE CLOCK, strict: this is the only clip where the visible mouth belongs to the speaker. His lips move and visibly open and close ONLY from 1.0s to 5.2s and from 6.4s to 7.6s; at every other moment his upper and lower lips TOUCH and stay closed. No other mouth exists in the frame and there is no second voice, not even from the phone.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip, both by the same unseen man speaking into the phone. LINE 1 at about 1.0s: "Giay chi co ten ong ba, khong co ten dua nao." (%(DUNG)s). LINE 2 at about 6.4s, shorter: "Mai toi xoay." (%(DUNG)s).
SILENCE from 7.8s to the end: the hand holding the phone stays still; no second voice is ever heard from the phone.
"""

C['C10'] = u"""
EXACTLY 2 PEOPLE in the shot and nobody else, both faces clearly visible: the neighbour woman (about 60, grey bun, pale green floral shirt) sitting on a small stool beside the bed, and Hanh (36, dusty-pink blouse) with one pale-blue exercise book flat on her lap, both hands resting on it. SET (unchanged): the mother's bedroom at night - the bedside lamp is the ONLY light source, the white lime-washed wall stays plainly legible as WHITE, the window reads a clear NAVY-BLUE night sky and never pure black, nothing is crushed to black, no face sits in deep shadow.
ACTION over the full 10 seconds, small and slow: the neighbour woman leans forward slightly as she asks; Hanh answers with two words without lifting her head, then looks back down at the exercise book and stays still; the neighbour woman waits and says nothing more.
LIP RULE BY THE CLOCK, strict: from 0.5s to 4.4s ONLY the neighbour woman's lips move and visibly open and close, while HANH keeps her upper and lower lips TOUCHING in every frame with no teeth visible and makes no hand gesture. From 5.4s to 6.2s ONLY Hanh's lips move and visibly open and close, while the neighbour woman's mouth stays fully closed with the lips touching. No off-frame voice, no third voice. Natural Vietnamese lip-sync.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip. LINE 1 - THE NEIGHBOUR WOMAN at about 0.5s, gently: "Co con giu may cuon vo ghi thuoc cua ba cu khong?" (%(BAHX)s). LINE 2 - HANH at about 5.4s, two words only: "Chin cuon." (%(HANH)s).
SILENCE from 6.4s to the end - this is the longest pause of the scene, more than three seconds in which NOBODY SPEAKS AT ALL: Hanh looks down at the exercise book, the neighbour woman waits, neither mouth opens.
"""

C['C11'] = u"""
EXACTLY 2 PEOPLE in the shot and nobody else, both faces clearly visible: the neighbour woman (about 60, grey bun, pale green floral shirt) and Hanh (36, dusty-pink blouse), a medium two-shot at night. SET (unchanged): the mother's bedroom at night, the bedside lamp the only light, the BACKGROUND IS EMPTY - only the plain white lime-washed wall and the window frame, the window reading clear NAVY-BLUE night sky and never pure black.
ACTION over the full 10 seconds, small and slow: the neighbour woman looks UP at the bedside lamp as she speaks; Hanh does NOT follow her look and keeps her eyes down the whole time; after her short answer Hanh's gaze stays down.
LIP RULE BY THE CLOCK, strict: from 0.5s to 4.8s ONLY the neighbour woman's lips move and visibly open and close, while HANH keeps her upper and lower lips TOUCHING in every frame, no teeth visible, no hand gesture. From 6.0s to 7.2s ONLY Hanh's lips move, while the neighbour woman's mouth stays fully closed with the lips touching. No off-frame voice, no third voice. Natural Vietnamese lip-sync.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip. LINE 1 - THE NEIGHBOUR WOMAN at about 0.5s: "Dem nao toi cung thay den buong ba cu sang toi gan sang." (%(BAHX)s). LINE 2 - HANH at about 6.0s, flat and short: "Me so toi." (%(HANH)s).
SILENCE from 7.2s to the end: nobody speaks.
"""

C['C12'] = u"""
EXACTLY 4 PEOPLE in the shot and nobody else, with ONLY 2 FACES clearly visible: Hanh (36, dusty-pink blouse) sweeping in the yard and the neighbour woman (about 60, grey bun, pale green floral shirt) standing at the green gate; two more neighbours are distant small background figures with no readable faces who never speak. SET (unchanged): the front yard in early morning sun - pale red-orange brick paving, low whitewashed wall, the bamboo drying rack with the mother's pale straw sleeping mat on it, and the WHITE NYLON BOUNDARY ROPE which has been MOVED half a metre during the night so that it now cuts across IN FRONT of the drying rack and the mother's mat hangs entirely on the FAR side of it. The OLD BAMBOO STAKE lies fallen on the bricks at the frame edge and the OLD EMPTY POST HOLE with a smear of white mortar beside it stays clearly visible all 10 seconds.
ACTION over the full 10 seconds, small and slow: Hanh sweeps the brick yard with a broom, sweeps right up to the rope, STOPS, does NOT touch the rope, does NOT lift it, does NOT take the mat back, and quietly turns away to sweep somewhere else. NOBODY points at the rope, nobody looks at the post hole, nobody mentions either of them.
LIP RULE BY THE CLOCK, strict: from 0.5s to 4.6s ONLY the neighbour woman's lips move and visibly open and close, while HANH keeps her upper and lower lips TOUCHING in every frame with no teeth visible. From 5.8s to 7.4s ONLY Hanh's lips move, while the neighbour woman's mouth stays fully closed with the lips touching. THE TWO BACKGROUND NEIGHBOURS NEVER OPEN THEIR MOUTHS. No off-frame voice, no third voice.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip. LINE 1 - THE NEIGHBOUR WOMAN at the gate at about 0.5s: "Sao co khong dua may cuon vo do ra cho ca xom coi?" (%(BAHX)s). LINE 2 - HANH at about 5.8s, without looking up: "Coi de lam gi." (%(HANH)s).
SILENCE from 7.4s to the end: the camera just holds, nobody speaks, the mother's mat stays on the far side of the rope.
"""

C['C13'] = u"""
THIS IS A FLASHBACK SCENE SHOT PLAINLY - do NOT add any blur, sepia, vignette, dream haze or colour-fade effect of any kind; it is a normal bright shot. EXACTLY 4 PEOPLE in the shot and nobody else, with ONLY 2 FACES clearly visible: the mother (70, white hair in a small bun, pale beige ba-ba blouse) sitting in the middle on a wooden chair, and Dung (46, polished blue-grey shirt) sitting on one side - these two have readable faces; Hanh (36, dusty-pink blouse) sits on the other side; TUYET (44, dark purple-navy small-floral blouse) sits at the FRAME EDGE behind Dung and only half of her body is in frame, her face small and never emphasised. SET: the same middle room but NINE YEARS EARLIER - the walls are FRESHLY lime-washed white, and the altar has NO photograph on it, only an incense bowl and a jar of yellow chrysanthemums. Daylight through the open door, bright white walls. One handwritten sheet and a pen lie on the table in front of the mother, showing only unreadable wavy marks.
ACTION over the full 10 seconds, small and slow: the mother pushes the handwritten sheet across the table towards Dung and he takes it with BOTH hands; Hanh sits completely still with her hands flat on her thighs; and in the very last beat, from 9.2s to 9.8s, TUYET GIVES ONE SMALL NOD to herself - a single small movement of the head, no camera emphasis, no zoom towards her, and nobody in the room notices it. Nobody stands up, nobody leaves the frame, no hands touch other hands.
LIP RULE BY THE CLOCK, strict: from 0.5s to 8.0s ONLY the mother's lips move and visibly open and close, while DUNG, HANH and TUYET all keep their upper and lower lips TOUCHING in every single frame, no teeth visible, no hand gestures. From 8.4s to 9.2s ONLY Hanh's lips open and close once for one short word, while the mother's, Dung's and Tuyet's mouths stay fully closed. TUYET NEVER SPEAKS - her lips stay pressed together in every single frame of the clip INCLUDING while she nods. DUNG NEVER SPEAKS - his lips stay pressed together for all 10 seconds. No off-frame voice.
THERE ARE EXACTLY 3 SPOKEN LINES in the whole clip. LINE 1 - THE MOTHER at about 0.5s: "Phan mat duong cho thang Dung, no la con trai." (%(ME)s). LINE 2 - THE MOTHER at about 5.0s, turning her head towards Hanh: "Con gai thiet chut cung khong sao." (%(ME)s). LINE 3 - HANH at about 8.4s, quietly, one short word: "Da." (%(HANH)s).
A SHORT PAUSE from 4.3s to 5.0s in which nobody speaks at all.
"""

C['C14'] = u"""
EXACTLY 5 PEOPLE in the shot and nobody else, with ONLY 2 FACES clearly visible: Dung (46, polished blue-grey shirt) standing on the step and Hanh (36, dusty-pink blouse) standing in the middle of the lane, both seen full body; three neighbours are distant background figures in the lane with NO readable faces who never speak. SET (unchanged): a village lane at hot midday - pale cement lane, whitewashed walls on both sides, pink bougainvillea, bright sky.
ACTION over the full 10 seconds: Dung gestures once with an open hand towards the neighbours, then turns his head towards Hanh for the second line; Hanh stands still in the middle of the lane holding nothing and does not move. Everyone keeps a good distance apart and nobody touches anybody; it stays an ordinary family discussion spoken out loud in a sunny lane.
LIP RULE, strict: ONLY DUNG's lips move and visibly open and close in this clip. HANH NEVER SPEAKS - her upper and lower lips TOUCH in every single frame from 0.0s to the end, no teeth visible, no jaw movement, no mouthing along with his words, and she makes no hand gesture. THE THREE BACKGROUND NEIGHBOURS NEVER OPEN THEIR MOUTHS. There is no off-frame voice and no second voice.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip, both by Dung. LINE 1 at about 0.5s, speaking to the neighbours, voice raised a little but controlled, never screaming: "Ba con coi, dat ong ba de lai ma no ban len mot manh roi." (%(DUNG)s). LINE 2 at about 6.0s, turning to Hanh, lower and shorter: "Vao trong di." (%(DUNG)s).
SILENCE from 7.4s to the end: nobody speaks, Hanh stays standing in the lane, Dung stays on the step.
"""

C['C15'] = u"""
A CLOSE-UP WITH EXACTLY 1 PERSON AND 1 FACE in the frame and nobody else: Hanh (36, low ponytail, dusty-pink blouse), camera exactly at EYE LEVEL, never tilted up from below. SET (unchanged): the front yard - the left half of the frame is the shade of the porch roof, the right half is the still SUNLIT pale red-orange brick paving; the edge of the step and the whitewashed wall touch the frame borders.
ACTION over the full 10 seconds: Hanh sits on the brick step with the stack of NINE pale-blue exercise books in her lap; she opens the ninth one, and the handwritten sheet with the round RED THUMBPRINT slips out and falls FACE-DOWN onto the bricks at about 3.0s. She does NOT pick it up, does not reach for it and does not look down at it for long. No readable writing anywhere.
LIP RULE BY THE CLOCK, strict: from 0.0s to 4.1s there is NO SPEECH AT ALL - Hanh's upper lip and lower lip TOUCH EACH OTHER in every single frame, no teeth visible, no jaw movement; she is the only person in the frame and there is NO off-frame voice and no second voice in the whole clip. Her lips move and visibly open and close ONLY from 4.2s to 7.6s and from 8.4s to 9.8s.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip and the first four seconds are completely silent. LINE 1 - HANH at about 4.2s, quiet, eyes down: "Chin cuon vo ghi du tung vien thuoc cua me." (%(HANH)s). LINE 2 - HANH at about 8.4s, quieter still: "Khong co phan con." (%(HANH)s).
EXPRESSION: tired, resigned and sad; Hanh does NOT smile at any point in this clip.
"""

C['C16'] = u"""
EXACTLY 3 PEOPLE in the shot and nobody else, with 2 FACES clearly visible: the neighbour woman (about 60, grey bun, pale green floral shirt) and Hanh (36, dusty-pink blouse) in the sunlit yard; Dung (46, polished blue-grey shirt) stands back in the doorway seen from BEHIND and slightly in profile, small in the background - his face is barely visible and the camera never turns towards him. SET (unchanged): the sunlit front yard - pale red-orange brick paving, low whitewashed wall, green metal gate.
ACTION over the full 10 seconds, small and slow: the neighbour woman bends down, picks the fallen handwritten sheet up off the bricks and turns it FACE-UP in her hand; in the background, for about two seconds around 5.0s, DUNG GOES COMPLETELY STILL and his shoulders stiffen. NO hands touch other hands at any point, nobody grabs the paper from anybody. The sheet shows only unreadable wavy marks and one round red thumbprint.
LIP RULE BY THE CLOCK, strict: from 0.5s to 4.6s ONLY the neighbour woman's lips move and visibly open and close, while HANH and DUNG both keep their upper and lower lips TOUCHING in every frame, no teeth visible. From 5.6s to 6.8s ONLY Hanh's lips move, while the neighbour woman's and Dung's mouths stay fully closed with the lips touching. DUNG NEVER SPEAKS - his lips stay pressed together in every single frame of the clip. No off-frame voice.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip. LINE 1 - THE NEIGHBOUR WOMAN at about 0.5s: "Dau tay nay cua ba cu, chinh toi lan tay cho ba." (%(BAHX)s). LINE 2 - HANH at about 5.6s, quickly, almost alarmed: "Ba dung doc." (%(HANH)s).
SILENCE from 7.0s to the end: nobody speaks. EXPRESSION: NOBODY SMILES in this clip - Hanh is alarmed, Dung is stunned, the neighbour woman is puzzled.
"""

C['C17'] = u"""
EXACTLY 4 PEOPLE in the shot and nobody else, with ONLY 2 FACES clearly visible: the land official (about 40, short hair, plain pale blue short-sleeve shirt, holding a plain cardboard document folder) and Dung (46, polished blue-grey shirt); Hanh (36, dusty-pink blouse, holding the stack of pale-blue exercise books) and the neighbour woman are further back with softer faces. SET (unchanged): the sunlit front yard - pale red-orange brick paving, low whitewashed wall, green metal gate at the back.
ACTION over the full 10 seconds, small and slow: the land official walks a few steps in from the gate holding the plain cardboard folder and stops - the camera does NOT follow him, does not pan and does not zoom; Dung takes his hat off; Hanh keeps holding the stack of exercise books against her; at about 7.0s the official closes the folder. The folder shows no writing at all.
LIP RULE, strict: ONLY THE LAND OFFICIAL's lips move and visibly open and close in this clip. DUNG, HANH AND THE NEIGHBOUR WOMAN NEVER SPEAK - each of them keeps their upper and lower lips TOUCHING in every single frame of the whole 10 seconds, no teeth visible, no jaw movement, no mouthing along, and none of them gestures with their hands. There is NO second voice and NO off-frame voice.
THERE ARE EXACTLY 2 SPOKEN LINES in the whole clip, both by the land official. LINE 1 at about 0.5s, matter-of-fact: "Sang thu hai xa hop, ai co giay to gi mang ra du." (%(CANBO)s). LINE 2 at about 6.0s, two words only: "Tam gio." (%(CANBO)s).
SILENCE from 7.0s to the end: nobody speaks.
"""

C['C18'] = u"""
EXACTLY 2 PEOPLE in the shot and nobody else: Dung (46, polished blue-grey shirt) ALONE INSIDE the mother's bedroom, seen through the open doorway, and Hanh (36, dusty-pink blouse) standing in the open doorway in the near foreground with her BACK TO CAMERA, looking in - her face is never visible. THE CAMERA STAYS OUTSIDE looking in through the wooden door frame for all 10 seconds and never enters the room; the door frame stays exactly where it is in the picture. SET (unchanged): the mother's small bedroom - white lime-washed walls, the low wooden plank bed with the pale straw sleeping mat, the chest of drawers with one drawer pulled open, and the mother's framed photograph hanging on the wall at the right.
ACTION over the full 10 seconds, slow and heavy: from 0.0s to 5.0s NOBODY SPEAKS AT ALL; Dung is already holding ONE pale-blue exercise book, the drawer already open beside him; he lowers his eyes to the book, turns it over and back once in his hands - but he NEVER opens the back of the cover, never folds it open and never reads anything - and then raises his eyes again to the mother's framed photograph on the wall. Hanh stays standing in the doorway with her back to camera, does not come in, does not move closer and says nothing the whole clip. The exercise book shows no writing at all.
LIP RULE BY THE CLOCK, strict: from 0.0s to 5.5s NOBODY in the frame opens their mouth - every visible pair of lips TOUCHES in every single frame, no teeth visible, no jaw movement, and there is complete silence. ONLY from 5.6s to 8.0s do DUNG's lips move and visibly open and close. HANH NEVER SPEAKS - her mouth stays fully closed with the lips touching for all 10 seconds. There is NO off-frame voice and no second voice.
THERE IS EXACTLY 1 SPOKEN LINE in the whole clip. LINE 1 - DUNG at about 5.6s, quietly, speaking to the photograph on the altar, with a clear pause in the middle: "Chu nay... me viet hay co ay viet?" (%(DUNG)s).
SILENCE from 8.0s to the end: nobody speaks, Dung stands holding the exercise book, Hanh stays out in the yard. EXPRESSION: heavy and stunned, NOBODY SMILES in this clip.
"""

# --- thoai co dau (thay vao cho ban khong dau) ---
DAU = {
 "Dua cuon so do day.": u"Đưa cuốn sổ đỏ đây.",
 "Chieu nay anh phai mang len huyen.": u"Chiều nay anh phải mang lên huyện.",
 "Trong buong me.": u"Trong buồng mẹ.",
 "Chieu nay phoi nang xong la me nam thich lam.": u"Chiều nay phơi nắng xong là mẹ nằm thích lắm.",
 "Quen tay roi.": u"Quen tay rồi.",
 "Ba cu di roi ma.": u"Bà cụ đi rồi mà.",
 "Manh vuon sau nha gio chu con tinh vao khong?": u"Mảnh vườn sau nhà giờ chú còn tính vào không?",
 "Con gi ma tinh?": u"Còn gì mà tính?",
 "Con gai di lay chong roi thi la nguoi ngoai, ba tinh giup cho dung.": u"Con gái đi lấy chồng rồi thì là người ngoài, bà tính giúp cho đúng.",
 "Da.": u"Dạ.",
 "So day anh.": u"Sổ đây anh.",
 "Mo ra toi coi.": u"Mở ra tôi coi.",
 "Chin nam anh gui tien ve deu, thuoc thang cua me anh lo du.": u"Chín năm anh gửi tiền về đều, thuốc thang của mẹ anh lo đủ.",
 "Chia doi.": u"Chia đôi.",
 "Co cu o lai cai buong sau, chung toi khong duoi co dau.": u"Cô cứ ở lại cái buồng sau, chúng tôi không đuổi cô đâu.",
 "O nho thoi.": u"Ở nhờ thôi.",
 "Chi yen tam, chin nam nay em ngu ngay canh giuong me.": u"Chị yên tâm, chín năm nay em ngủ ngay cạnh giường mẹ.",
 "Quen buong do roi.": u"Quen buồng đó rồi.",
 "Giay chi co ten ong ba, khong co ten dua nao.": u"Giấy chỉ có tên ông bà, không có tên đứa nào.",
 "Mai toi xoay.": u"Mai tôi xoay.",
 "Co con giu may cuon vo ghi thuoc cua ba cu khong?": u"Cô còn giữ mấy cuốn vở ghi thuốc của bà cụ không?",
 "Chin cuon.": u"Chín cuốn.",
 "Dem nao toi cung thay den buong ba cu sang toi gan sang.": u"Đêm nào tôi cũng thấy đèn buồng bà cụ sáng tới gần sáng.",
 "Me so toi.": u"Mẹ sợ tối.",
 "Sao co khong dua may cuon vo do ra cho ca xom coi?": u"Sao cô không đưa mấy cuốn vở đó ra cho cả xóm coi?",
 "Coi de lam gi.": u"Coi để làm gì.",
 "Phan mat duong cho thang Dung, no la con trai.": u"Phần mặt đường cho thằng Dũng, nó là con trai.",
 "Con gai thiet chut cung khong sao.": u"Con gái thiệt chút cũng không sao.",
 "Ba con coi, dat ong ba de lai ma no ban len mot manh roi.": u"Bà con coi, đất ông bà để lại mà nó bán lén một mảnh rồi.",
 "Vao trong di.": u"Vào trong đi.",
 "Chin cuon vo ghi du tung vien thuoc cua me.": u"Chín cuốn vở ghi đủ từng viên thuốc của mẹ.",
 "Khong co phan con.": u"Không có phần con.",
 "Dau tay nay cua ba cu, chinh toi lan tay cho ba.": u"Dấu tay này của bà cụ, chính tôi lăn tay cho bà.",
 "Ba dung doc.": u"Bà đừng đọc.",
 "Sang thu hai xa hop, ai co giay to gi mang ra du.": u"Sáng thứ hai xã họp, ai có giấy tờ gì mang ra đủ.",
 "Tam gio.": u"Tám giờ.",
 "Chu nay... me viet hay co ay viet?": u"Chữ này... mẹ viết hay cô ấy viết?",
}

out = os.path.dirname(os.path.abspath(__file__))
for k in sorted(C):
    body = re.sub(r'\s+', ' ', C[k] % V).strip()
    for a, b in DAU.items():
        body = body.replace('"%s"' % a, u'"%s"' % b)
    # kiem tra con thoai khong dau sot lai
    for m in re.findall(r'"([^"]+)"', body):
        if m not in DAU.values():
            raise SystemExit('THOAI CHUA CO DAU o %s: %s' % (k, m))
    head = [FICT, NEG, LOCK, STYLE, NOEXTRA]
    txt = ' '.join(head) + ' ' + body + ' ' + SPEECH + ' ' + NOTEXT + ' ' + TAIL
    io.open(os.path.join(out, 'T1-%s.txt' % k), 'w', encoding='utf-8', newline='').write(txt)
    print('T1-%s.txt' % k, len(txt), 'chars')
