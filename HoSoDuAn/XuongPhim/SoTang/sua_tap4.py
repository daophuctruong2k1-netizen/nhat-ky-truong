# -*- coding: utf-8 -*-
"""Sinh lenh SUA cho may canh dung chua dat o dot 1 Tap 4."""
import io, os

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prompt', 'tap4')
OUT = os.path.join(D, '_sua')
os.makedirs(OUT, exist_ok=True)

PROFILE = ("He stands at the LEFT EDGE of the frame in TRUE SIDE PROFILE, his shoulder line running across the "
           "frame and his whole head seen EDGE-ON FROM THE SIDE so that the OUTLINE of his profile - forehead, "
           "nose, lips and chin - is clearly readable against the background, his eyes cast down, mouth closed. "
           "CRITICAL FRAMING RULE: the camera stands BESIDE him, NOT behind him. THE BACK OF HIS HEAD IS NOT "
           "TURNED TOWARDS THE CAMERA. This is NOT an over-the-shoulder shot, there is NO large head or shoulder "
           "blocking the foreground, and he is NOT the nearest thing to the camera - he stands at the same "
           "distance from the camera as the other person.")

SUA = {
 'K07': [("He stands at the LEFT EDGE of the frame, turned mostly away in a three-quarter back angle so ONLY A "
          "SLIVER OF THE SIDE OF HIS FACE is glimpsed, his eyes cast DOWN towards the little grey notebook, "
          "mouth closed.", PROFILE)],
 'K08': [("He stands at the LEFT EDGE of the frame on the brick yard just below the verandah, turned mostly away "
          "in a three-quarter angle so ONLY A SLIVER OF THE SIDE OF HIS FACE is glimpsed, mouth closed.",
          PROFILE)],
 'K22': [("He stands at the LEFT EDGE of the frame, turned mostly away in a three-quarter angle so ONLY A SLIVER "
          "OF THE SIDE OF HIS FACE is glimpsed, mouth closed, eyes towards the open case.", PROFILE)],
 'K10': [("MEDIUM-CLOSE SHOT, locked-off static camera at EYE LEVEL.",
          "TIGHT MEDIUM-CLOSE SHOT - a HEAD-AND-SHOULDERS framing with the camera brought in close, locked-off "
          "and static, at EYE LEVEL. HIS HEAD ALONE FILLS ABOUT ONE QUARTER OF THE WHOLE FRAME HEIGHT and his "
          "body is cropped at the chest; his eyes sit about one third of the way down the frame. This is NOT a "
          "full-length shot - the legs and feet are OUTSIDE the frame.")],
 'K21': [("BACKGROUND LAYER: the half-open gate with its row of chalk strokes",
          "BACKGROUND LAYER: the half-open gate whose inside face carries the ROW OF FIFTEEN PLAIN VERTICAL "
          "WHITE CHALK STROKES, which MUST BE CLEARLY VISIBLE AND COUNTABLE on the wood - the gate is NOT blank")],
 'K24': [("filling the whole width of the plank face with no space left at its end.",
          "filling the whole width of the plank face with no space left at its end. THE UPPER ROW MUST CONTAIN "
          "FIFTEEN STROKES - not nine, not ten, not twelve: count fifteen separate upright strokes evenly spaced "
          "right across the full width of the wood.")],
}

for k, pairs in SUA.items():
    t = io.open(os.path.join(D, k + '.txt'), encoding='utf-8').read()
    for a, b in pairs:
        assert a in t, (k, a[:60])
        t = t.replace(a, b)
    io.open(os.path.join(OUT, k + '.txt'), 'w', encoding='utf-8').write(t)
io.open(os.path.join(OUT, '_kq.txt'), 'w', encoding='utf-8').write('da sinh %d lenh sua\n' % len(SUA))
