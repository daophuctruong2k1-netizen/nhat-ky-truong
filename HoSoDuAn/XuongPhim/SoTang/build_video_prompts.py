# -*- coding: utf-8 -*-
import io, os
os.makedirs("prompt/video", exist_ok=True)

HEAD = ("FICTIONAL 3D CARTOON ANIMATION, NOT LIVE ACTION, NOT A PHOTOGRAPH OF ANY REAL PERSON. "
"Render every character as an obviously stylised 3D cartoon figure in the look of a family animated feature: "
"smooth matte clay-like skin with no pores, simplified rounded cartoon features, large stylised cartoon eyes, "
"soft simple shading, clearly not photoreal. The people are invented cartoon characters and resemble no real individual. "
"The uploaded picture is a frame from a 3D animated cartoon movie, not a photograph. It is an everyday family story in a Vietnamese village house. ")

NEG = ("Negative prompt: dolly in, push in, zoom in, zoom, camera move, moving camera, crane shot, handheld, parallax, "
"reframing, cut, scene change, subtitles, captions, on-screen text, burned-in lettering, Vietnamese words on screen, "
"pushing, shoving, hitting, violence. ")

CAM = ("ABSOLUTELY LOCKED-OFF TRIPOD CAMERA: the camera is bolted to a tripod and NEVER moves, NEVER pushes in, NEVER pulls back, "
"NEVER pans or tilts; focal length and framing are frozen; the first frame and the last frame are identical in framing, scale "
"and background position. Use the uploaded image as the FIRST FRAME and keep it exactly: same framing, same people, same poses, "
"same clothes, same objects, same colours, same background. ")

STYLE = ("STYLE LOCK: 3D PIXAR-STYLE CARTOON RENDER, rounded stylized cartoon proportions, soft cel-like shading, NOT photorealistic, "
"NOT realistic skin texture, animated movie look, vertical 9:16, DEEP FOCUS - razor sharp front to back, no bokeh, nothing blurred. "
"Keep the exposure and colour of the uploaded image unchanged for all 10 seconds: bright clean daylight, lifted blacks (nothing crushed "
"to pure black), no blown-out white, no bloom, no flare, and the lighting must NOT change during the clip. "
"DO NOT create extra people, DO NOT duplicate any body, DO NOT change outfits, faces, hair or the set, DO NOT let anybody new enter frame. ")

TAIL = ("ABSOLUTELY NO TEXT, NO SUBTITLES, NO CAPTIONS, NO WATERMARK, NO LETTERING BURNED INTO THE PICTURE - dialogue is heard as voice "
"audio only; any paper or notebook shows only blurred unreadable wavy marks. Clear natural Vietnamese with correct tones, slow and "
"distinctly articulated, calm steady pace, every word fully pronounced; do NOT rush, do NOT slur, add NO extra words and NO extra "
"sentences beyond the lines listed; no other voices, no background chatter, no music, clean dialogue audio only. "
"STATIC CAMERA: locked-off shot, no zoom, no camera movement, no cuts (not photorealistic). Single continuous take, framing and "
"background of the last frame identical to the first frame. FINAL REMINDER: zero camera motion of any kind - no dolly, no push-in, "
"no slow zoom, no drift, no parallax; only the people and small objects move.")

S = [
("C01","Brick-paved front yard at noon, bright sun. KHANG (45, the villain: sharp sloping shoulders, pointed chin, angled brows, narrow eyes, thin lips, dark blue-black shirt with a pointed collar, tucked in) stands UP ON THE STONE STEP, higher than everyone. THANG (34, thin, tired shadowed eyes, large round eyes with a clear catchlight, crumpled white shirt, black mourning band on the sleeve) stands DOWN IN THE YARD holding a bundle of receipts. Two or three neighbours are blurred shapes behind the iron gate.",
 "Two visible changes: at about 4.0s KHANG lifts his chin and points once with a flat hand (he stays a full arm's length away, he never touches anyone); at about 7.5s THANG lowers the bundle of receipts to his side.",
 6.4, "KHANG", [("KHANG",0.6,'Bo moi mat, chu da tinh den cai phong bi.'),("KHANG",4.2,'Chu co may nguoi khach dau.')]),

("C02","CLOSE-UP of THANG at eye level, the bundle of receipts in his hand at the bottom of frame, a clear catchlight in his large eyes. Only the pointed shoulder of KHANG's dark blue-black shirt shows at the LEFT frame edge; KHANG's face is never visible.",
 "Two visible changes: at about 3.0s THANG's thumb turns over the top receipt; at about 6.5s his jaw tightens and he looks down then back up.",
 6.0, "THANG", [("THANG",0.6,'Nam tu trieu em vay, lai tinh tung ngay.'),("KHANG_OFF",4.0,'Chu la con, chu khong lo thi ai lo.')]),

("C03","NO PEOPLE AT ALL in the frame. CLOSE-UP of an open hand-written condolence ledger lying on a light wooden table inside the main room, white lime-washed wall behind, the altar out of focus at the back. A breeze turns one page. THREE TORN-OUT PAGES are clearly visible: a ragged paper stub still attached at the spine. The arguing voices come from the yard outside.",
 "Two visible changes: at about 2.5s the breeze lifts and turns a page, exposing the torn stubs; at about 7.0s the page settles back down.",
 0.0, "NOBODY", [("KHANG_OFF",0.6,'Tien vieng toi ghi du, tam sau trieu.'),("THANG_OFF",4.2,'Cho em xem so.'),("KHANG_OFF",6.6,'So toi cat roi.')]),

("C04","Brick yard, bright noon. Staged in DEPTH, not side by side: KHANG stands CLOSE TO CAMERA on the left and therefore looks large, holding the ledger against his chest; THANG stands FURTHER BACK in the yard and therefore looks small. KHANG is standing in the shade of the porch while the yard and walls around him stay bright.",
 "Two visible changes: at about 3.5s KHANG moves the ledger from one hand to the other, away from THANG; at about 7.0s THANG takes half a step forward and stops.",
 6.2, "BOTH", [("KHANG",0.6,'Xem thi xem, khach cua ai phan nguoi ay.'),("THANG",4.4,'Khach cua bo thi tinh vao phan ai?')]),

("C05","Brick yard. MEDIUM SHOT of the AUNT (62, grey bobbed hair, round friendly face, reading glasses, brown floral house suit) stepping in between, fanning herself with a palm-leaf fan. KHANG is a dark blue-black shoulder at the right edge. Bright daylight.",
 "Two visible changes: at about 2.0s the aunt steps forward into the middle of frame; at about 6.0s she stops fanning and points the folded fan at KHANG.",
 7.2, "AUNT", [("AUNT",0.6,'Tien vieng di theo tinh, sau con tra le.'),("AUNT",4.6,'Khach thang Khang dong, no phai tra nhieu.')]),

("C06","CLOSE-UP of THANG at eye level, holding the bundle of receipts up towards camera, bright daylight on his face, catchlight in his eyes. Nobody else fully visible.",
 "Two visible changes: at about 2.0s he raises the receipts into frame; at about 7.0s he lets his hand drop and looks away to the side.",
 6.5, "THANG", [("THANG",0.6,'Quan tai, ken trong, ba muoi mam, tien rap.'),("THANG",4.6,'Hom ay anh ban, em ky het.')]),

("C07","Inside the main room. MEDIUM SHOT of KHANG standing beside the light wooden table, the mother-of-pearl altar behind him, bright room, white lime-washed walls. He taps the closed ledger down onto the table top.",
 "Two visible changes: at about 3.0s he taps the ledger down on the table once; at about 7.0s he puts his flat hand on top of it and leaves it there.",
 6.3, "KHANG", [("KHANG",0.6,'Bo dan toi lo lieu, chu khong biet dau.'),("KHANG",4.3,'Bo moi nam xuong bon chin ngay.')]),

("C08","Inside the main room, bright. HOA (38, plain, hair in a low bun, soft warm-brown blouse) steps into the middle of frame between the two men, then is edged towards the LEFT FRAME EDGE. KHANG on the right, closer to camera and larger. THANG only a shoulder at the far right edge.",
 "Two visible changes: at about 2.0s HOA steps into the middle; at about 7.0s she is edged back and ends up at the left edge of frame.",
 6.2, "BOTH", [("HOA",0.6,'Hai chu im di, bo dang nhin kia kia.'),("KHANG",4.3,'Co benh no thi co bo tien ra ma bu.')]),

("C09","Inside the main room, bright. MEDIUM SHOT of KHANG at the table directly in front of the altar, counting banknotes into TWO separate piles. THANG stands further back, smaller.",
 "Two visible changes: at about 2.0s he finishes one pile and starts the second; at about 7.0s he pushes the smaller pile across the table.",
 6.4, "BOTH", [("KHANG",0.6,'Coc nay cua toi, coc kia co voi chu chia.'),("THANG",4.5,'Anh dem truoc mat bo a?')]),

("C10","Inside the main room, bright. The AUNT is bent over the open ledger with her reading glasses, a finger on a line. She straightens up and looks at KHANG. KHANG is at the right of frame and freezes.",
 "Two visible changes: at about 2.5s the aunt straightens up from the ledger; at about 6.0s KHANG's hand stops in mid-air and stays still.",
 7.0, "AUNT", [("AUNT",0.6,'O, nha toi vieng nam trieu, sao day ghi hai?'),("KHANG",4.6,'Ba nho nham.'),("AUNT",6.4,'Toi nham sao duoc, tien nha toi ma.')]),

("C11","CLOSE-UP OF HANDS AND THE LEDGER at table height, bright room. KHANG's hand grips the closed ledger tight; the TORN PAGE STUBS at the spine are clearly visible between his fingers. HOA's open hand reaches in from the left edge of frame and waits.",
 "Two visible changes: at about 3.0s HOA's open hand comes into frame; at about 7.0s KHANG pulls the ledger back towards himself and her hand is left empty.",
 0.0, "OFFSCREEN_ONLY", [("KHANG_OFF",0.6,'Chac toi ghi nham, de toi xem lai.'),("HOA_OFF",4.4,'Anh dua em cam so mot lat.')]),

("C12","Night on the porch, warm bulb light, lifted blacks so nothing is pure black and the whitewashed wall is still readable. MEDIUM SHOT of THANG sitting alone on the porch step, phone lit in his hand, facing camera. BEHIND HIM, through the window, the silhouette of KHANG is burning a few sheets of paper in a charcoal brazier; the paper curls up. THANG never turns round.",
 "Two visible changes: at about 2.0s the phone screen lights his face; at about 6.0s the burning paper behind the window curls and flares once.",
 7.0, "THANG", [("CREDITOR_PHONE",0.8,'Ba ngay nua khong co la toi cho nguoi xuong.'),("THANG",6.0,'Vang... em biet roi.')]),
]

VI = {
 'Bo moi mat, chu da tinh den cai phong bi.':'Bố mới mất, chú đã tính đến cái phong bì.',
 'Chu co may nguoi khach dau.':'Chú có mấy người khách đâu.',
 'Nam tu trieu em vay, lai tinh tung ngay.':'Năm tư triệu em vay, lãi tính từng ngày.',
 'Chu la con, chu khong lo thi ai lo.':'Chú là con, chú không lo thì ai lo.',
 'Tien vieng toi ghi du, tam sau trieu.':'Tiền viếng tôi ghi đủ, tám sáu triệu.',
 'Cho em xem so.':'Cho em xem sổ.',
 'So toi cat roi.':'Sổ tôi cất rồi.',
 'Xem thi xem, khach cua ai phan nguoi ay.':'Xem thì xem, khách của ai phần người ấy.',
 'Khach cua bo thi tinh vao phan ai?':'Khách của bố thì tính vào phần ai?',
 'Tien vieng di theo tinh, sau con tra le.':'Tiền viếng đi theo tình, sau còn trả lễ.',
 'Khach thang Khang dong, no phai tra nhieu.':'Khách thằng Khang đông, nó phải trả nhiều.',
 'Quan tai, ken trong, ba muoi mam, tien rap.':'Quan tài, kèn trống, ba mươi mâm, tiền rạp.',
 'Hom ay anh ban, em ky het.':'Hôm ấy anh bận, em ký hết.',
 'Bo dan toi lo lieu, chu khong biet dau.':'Bố dặn tôi lo liệu, chú không biết đâu.',
 'Bo moi nam xuong bon chin ngay.':'Bố mới nằm xuống bốn chín ngày.',
 'Hai chu im di, bo dang nhin kia kia.':'Hai chú im đi, bố đang nhìn kia kìa.',
 'Co benh no thi co bo tien ra ma bu.':'Cô bênh nó thì cô bỏ tiền ra mà bù.',
 'Coc nay cua toi, coc kia co voi chu chia.':'Cọc này của tôi, cọc kia cô với chú chia.',
 'Anh dem truoc mat bo a?':'Anh đếm trước mặt bố à?',
 'O, nha toi vieng nam trieu, sao day ghi hai?':'Ơ, nhà tôi viếng năm triệu, sao đây ghi hai?',
 'Ba nho nham.':'Bà nhớ nhầm.',
 'Toi nham sao duoc, tien nha toi ma.':'Tôi nhầm sao được, tiền nhà tôi mà.',
 'Chac toi ghi nham, de toi xem lai.':'Chắc tôi ghi nhầm, để tôi xem lại.',
 'Anh dua em cam so mot lat.':'Anh đưa em cầm sổ một lát.',
 'Ba ngay nua khong co la toi cho nguoi xuong.':'Ba ngày nữa không có là tôi cho người xuống.',
 'Vang... em biet roi.':'Vâng… em biết rồi.',
}

VOICE = {
 'KHANG':"a Vietnamese man's voice, 45, hard, flat, a little contemptuous, normal volume, never shouting",
 'KHANG_OFF':"a Vietnamese man's voice, 45, hard, flat, a little contemptuous, normal volume, never shouting, heard from OFF-FRAME",
 'THANG':"a Vietnamese man's voice, 34, tired, quiet, holding himself in, never shrill",
 'THANG_OFF':"a Vietnamese man's voice, 34, tired, quiet, holding himself in, heard from OFF-FRAME",
 'HOA':"a Vietnamese woman's voice, 38, soft, trying to calm them",
 'HOA_OFF':"a Vietnamese woman's voice, 38, soft, heard from OFF-FRAME",
 'AUNT':"an older Vietnamese woman's voice, 62, chatty, loud, unaware of the harm she does",
 'CREDITOR_PHONE':"a Vietnamese man's voice heard through a telephone earpiece, thin and compressed, cold and businesslike",
}

for code, scene, changes, lipend, who, lines in S:
    t = [HEAD, NEG, CAM, STYLE, "SET AND FRAMING: ", scene, " ", changes, " "]
    if who == "NOBODY":
        t.append("THERE IS NO PERSON IN THE FRAME AT ALL. Every spoken line is PURE OFF-FRAME VOICE-OVER from faces that are not in the picture. Nothing in frame has a mouth. ")
    elif who == "OFFSCREEN_ONLY":
        t.append("NO FACE IS VISIBLE IN THE FRAME, only hands and the ledger. Every spoken line is PURE OFF-FRAME VOICE-OVER. ")
    else:
        t.append("LIP RULE BY THE CLOCK, strict: only the character named for each line opens their mouth, and only during that line. "
                 "Everyone else keeps their upper lip and lower lip TOUCHING in every single frame, no teeth visible, no jaw movement. "
                 "After %.1fs every mouth in frame is closed and stays closed to the end. " % lipend)
    t.append("THERE ARE EXACTLY %d SPOKEN LINES in the whole clip, in this order, all finished before the 10-second end. " % len(lines))
    for i,(spk,at,txt) in enumerate(lines,1):
        t.append('LINE %d - %s at about %.1fs: "%s" (%s). ' % (i, spk.replace("_OFF"," OFF-FRAME").replace("_PHONE"," ON THE PHONE"), at, VI[txt], VOICE[spk]))
    t.append("SILENCE after the last line to the end of the clip: nobody speaks. ")
    t.append(TAIL)
    io.open("prompt/video/T1-%s.txt"%code,"w",encoding="utf-8").write("".join(t))
print("da viet", len(S), "lenh video")
