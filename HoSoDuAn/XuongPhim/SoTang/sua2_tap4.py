# -*- coding: utf-8 -*-
"""Dot sua 2: ep duong chan troi ra khoi giua khung va dua mat nhan vat ve duong 1/3."""
import io, os

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prompt', 'tap4')
S = os.path.join(D, '_sua')
OUT = os.path.join(D, '_sua2')
os.makedirs(OUT, exist_ok=True)

EP = (" ABSOLUTE FRAMING RULE, STRONGER THAN ANY OTHER INSTRUCTION ABOUT LAYOUT: (1) THE STRONGEST HORIZONTAL "
      "LINE IN THE PICTURE - the roof line, the wall top against the sky, or the long edge of the furniture - "
      "MUST NOT RUN ACROSS THE VERTICAL MIDDLE OF THE FRAME. Place it clearly in the UPPER THIRD of the frame, "
      "about one third of the way down from the top, with the ground and the figures filling the lower two "
      "thirds. (2) THE EYES OF THE MAIN CHARACTER MUST SIT ONE THIRD OF THE WAY DOWN FROM THE TOP OF THE FRAME, "
      "not near the top edge: bring the camera lower and closer so the head is large enough for the eyes to land "
      "on that one-third line. (3) THE MAIN CHARACTER MUST NOT STAND IN THE VERTICAL CENTRE STRIPE OF THE FRAME: "
      "place the body either one third or two thirds of the way across, never in the middle tenth.")

for k in ['K04', 'K12', 'K14', 'K15', 'K19']:
    src = os.path.join(S, k + '.txt')
    if not os.path.isfile(src):
        src = os.path.join(D, k + '.txt')
    t = io.open(src, encoding='utf-8').read().rstrip() + EP
    io.open(os.path.join(OUT, k + '.txt'), 'w', encoding='utf-8').write(t)
print('ok')
