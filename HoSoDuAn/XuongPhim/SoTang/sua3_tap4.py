# -*- coding: utf-8 -*-
"""Dot sua 3: THAP LAI SANG - chia 24 canh thanh 4 moc gio trong ngay.
Chi doi ANH SANG, giu nguyen bo cuc / nhan vat / trang phuc / do vat / so vach phan."""
import io, os
import bocuc_tap4 as BC

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prompt', 'tap4')
OUT = os.path.join(D, '_sua3')
os.makedirs(OUT, exist_ok=True)

LANH = ("LIGHT LOCK - COLD MISTY FIRST LIGHT, LONG BEFORE THE SUN IS HIGH: the whole picture is lit by COOL "
        "BLUE-WHITE DAYBREAK LIGHT of about 5500-6000 Kelvin, there is NO warm sunlight anywhere, no golden "
        "tone, no orange, no amber. The sky is MILKY WHITE, not blue. A layer of cold grey-blue MIST lies over "
        "everything in the distance so the far background is pale, silvery and almost colourless. Shadows are "
        "VERY LONG, soft-edged and clearly BLUE-GREY. Every white surface reads slightly BLUE-WHITE, the brick "
        "reads dusty mauve-grey rather than hot orange, foliage reads cool blue-green. OVERALL COLOUR BALANCE: "
        "the picture is on the COOL side of neutral - the blue channel is as strong as the red channel. The "
        "scene is still BRIGHT and clearly readable - this is early morning, not night. ")

VANG = ("LIGHT LOCK - LATE AFTERNOON GOLDEN LIGHT: the sun is LOW in the sky, raking in from the LEFT at a very "
        "shallow angle, colour temperature about 3200 Kelvin, so the whole picture is bathed in WARM AMBER-GOLD "
        "light. Every lime-washed wall turns warm CREAM-ORANGE, the brick paving glows deep red-orange, the "
        "roof tiles burn copper, skin is warmly lit on the sunlit side. SHADOWS ARE VERY LONG and stretch right "
        "across the ground in long soft blue-violet bars, so the ground is a clear pattern of long warm stripes "
        "and long cool shadow stripes. The sky toward the horizon is pale warm peach rather than blue, with "
        "golden dust in the air. OVERALL COLOUR BALANCE: strongly WARM - the red channel clearly dominates the "
        "blue channel across the whole frame. Still bright and clearly readable, nothing crushed to black. ")

CHANGVANG = ("LIGHT LOCK - DUSK, THE LAST OF THE DAY: the sun has gone. The sky and all open air read COOL "
             "VIOLET-GREY and deep blue, the far lane dissolving into blue shadow, no sunlight anywhere "
             "outdoors. The ONE warm light in the whole picture is a single old TUNGSTEN BULB burning inside "
             "the house, which throws a narrow WARM AMBER GLOW out across the near part of the subject from one "
             "side only, with a clear soft falloff into the blue. TWO COLOUR TEMPERATURES IN ONE FRAME: warm "
             "amber close to the lamp, cold blue everywhere else. The overall picture is DARKER than the "
             "daytime scenes of this film - a low-key dusk frame - but every important shape stays readable, "
             "nothing is crushed to pure black. ")

MOC = {
    'K01': ('_sua3', LANH, None), 'K06': ('', LANH, None), 'K07': ('_sua', LANH, None),
    'K08': ('_sua', LANH, None), 'K09': ('', LANH, None),
    'K16': ('', VANG, None), 'K18': ('', VANG, None), 'K19': ('_sua2', VANG, None),
    'K20': ('', VANG, None), 'K22': ('_sua', VANG, None), 'K23': ('', VANG, None),
    'K24': ('_sua', CHANGVANG, None),
}

for k, (sub, new, _) in MOC.items():
    src = os.path.join(D, sub, k + '.txt') if sub and sub != '_sua3' else os.path.join(D, k + '.txt')
    if not os.path.isfile(src):
        src = os.path.join(D, k + '.txt')
    t = io.open(src, encoding='utf-8').read()
    old = ' '.join(BC.LIGHT[k].split())
    assert old in t, (k, 'khong tim thay khoi anh sang cu')
    t = t.replace(old, ' '.join(new.split()) + ' ')
    io.open(os.path.join(OUT, k + '.txt'), 'w', encoding='utf-8').write(t)
print('da sinh', len(MOC))
