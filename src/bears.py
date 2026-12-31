import parts
from parts import *
# Every pose takes pal= (PAL, COOL, GOLD, WARM), and the head takes eyes= and mouth=, so a state works on any phase.

ARM_L = [(455, 505, 62), (345, 590, 80), (300, 690, 68), (305, 770, 54)]
ARM_R = [(755, 505, 62), (868, 590, 80), (910, 690, 68), (902, 770, 54)]

def upper(pal, arms, w=1, pocket=1, cs=1, b=1, bs=1, sl=1):
    """Torso, sleeves, hood and chest details in the right order."""
    return ''.join([torso(pal, pocket, w), *arms, G(collar(pal), 603*(1-cs), 440*(1-cs), cs), G(strings(pal, sl)), badge(738+(w-1)*120, 572, bs, pal) if b else ''])
def stand_legs(spread=0):
    return furry('M380 830C370 930 450 960 603 950C760 960 836 930 826 830Z', 14, 50) + leg([(480, 860, 112), (458-spread, 980, 98), (450-spread, 1080, 82)]) + leg([(730, 860, 112), (752+spread, 980, 98), (760+spread, 1080, 82)]) + \
        foot(436-spread, 1082) + foot(774+spread, 1082, -1) + brush('M392 930Q376 1000 398 1050', 9, GREY)+brush('M818 930Q834 1000 812 1050', 9, GREY)+brush('M560 960Q604 940 650 962', 8, GREY)

def b_newborn(pal=PAL, eyes=('open', 'open'), mouth='smile'):
    """Curled up inside the hood of a grown-up hoodie that lies on the table."""
    r = pal['red']
    o = [shape('M150 1010C110 900 170 800 300 790C420 700 860 690 960 800C1090 800 1130 920 1080 1010C900 1062 330 1062 150 1010Z', r),
        sleeve([(300, 900, 74), (170, 930, 72), (70, 1000, 60)], None, pal, trim=.3),
        shape('M250 800C190 560 380 380 610 380C850 380 1030 560 960 800C900 960 320 960 250 800Z', r),
        shape('M330 780C300 590 430 470 608 470C790 470 910 590 880 780C840 890 370 890 330 780Z', pal['shade'], 15), brush('M300 640Q340 500 470 436', 9), brush('M914 640Q880 510 760 440', 9)]
    o += [P('M420 850C400 720 500 690 610 690C740 690 820 740 800 850Z', INK), A(f'<g id="head" transform="translate(612 850)rotate(-7)scale(1.02)translate(-605-440)">{head(.5, 74, 1.18, 24, es=1.3, gap=74, look=(-6,-6), eyes=eyes, mouth=mouth, tilt=-3)}</g>', 'hd', 612, 1000)]
    o += [shape('M262 800C330 872 460 880 604 880C760 880 890 866 950 796C990 860 960 950 900 984C740 1030 460 1030 310 984C240 950 226 860 262 800Z', r), brush('M300 900Q440 950 600 948', 9), brush('M910 890Q840 936 740 946', 9)]
    for x, t in ((452, 6), (752, -6)): o.append(G([P(el(0, 0, 56, 50), INK), claw(-26, 24, 8, .8), claw(0, 30, 0, .8), claw(26, 24, -8, .8), brush('M-40-14Q-20-34 6-34', 6, GREY)], x, 880, 1, t))
    for x, y, x2, y2 in ((520, 960, 470, 1090), (680, 960, 720, 1096)):
        d = f'M{x} {y}Q{x} {y+80} {x2} {y2}'; o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{pal["string"]}" stroke-width="9"/>')
    o.append(badge(886, 950, 1.0, pal)); return ''.join(o)

def b_cub(pal=PAL, eyes=('open', 'open'), mouth='open'):
    """Sitting; the hoodie is so big that only toes and claws come out."""
    o = [A(sole(420, 900, -16, .8), 'll', 400, 975), A(sole(800, 900, 16, .8), 'lr', 820, 975)]
    arms = [sleeve([(440, 510, 70), (300, 620, 96), (230, 760, 92), (205, 868, 80)], 'down', pal, hs=.5), sleeve([(770, 510, 70), (912, 620, 96), (985, 760, 92), (1012, 868, 80)], 'down', pal, hs=.5)]
    body = G(upper(pal, arms, 1.14, cs=1.2, bs=1.1), 0, 60, 1, 0, .86)
    return body+''.join(o)+big_head(1.2, 5, 0, 40, shag=.62, ear=66, face_s=1.12, face_y=16, es=1.26, gap=70, look=(-8, -2), eyes=eyes, mouth=mouth, tilt=-5)

def b_crawl(pal=PAL, eyes=('open', 'open'), mouth='open'):
    """On all fours, coming to us, one paw on a key."""
    r = pal['red']
    o = [furry('M900 520C1040 470 1170 560 1180 700C1190 800 1110 860 1000 850C900 850 860 700 900 520Z', 22, 46), leg([(1080, 760, 86), (1130, 830, 74), (1190, 868, 60)], 12), A(sole(1236, 838, 66, .74), 'lr', 1190, 850),
        shape('M390 640C420 460 700 380 900 440C1010 480 1040 640 1000 800C840 850 560 850 420 800Z', r),
        shape('M930 452C1010 490 1060 640 1026 812L972 822C1000 660 960 520 886 446Z', r, 13)] + [brush(f'M{a} {b}L{a+46} {b-10}', 6) for a, b in ((938, 530), (962, 590), (976, 650), (982, 710), (978, 764))]
    o += [brush('M720 470Q800 520 820 600', 10), brush('M880 760Q800 800 720 790', 9), leg([(930, 800, 76), (900, 850, 66), (850, 884, 54)], 12), foot(812, 872, 1, .72),
        sleeve([(640, 620, 84), (690, 740, 80), (690, 850, 58)], 'down', pal, trim=.3, hrot=6, SIDE='r'), sleeve([(400, 620, 84), (300, 730, 78), (236, 830, 58)], 'down', pal, trim=.45, hrot=-10),
        G(strings(pal, .8, 500, 560), -30, 170), badge(612, 728, .92, pal)]
    o.append(G(collar(pal), 490-603*1.02, 640-450*1.02, 1.02))
    o.append(G(big_head(1.12, -5, shag=.7, ear=52, face_s=1.06, face_y=10, es=1.18, gap=67, look=(-7, 8), eyes=eyes, mouth=mouth), 490-605, 636-440))
    return ''.join(o)

def laptop(closed=0):
    if closed: return shape('M330 846L640 868L830 838L520 818Z', '#5b5b60', 12)+shape('M330 846L640 868V888L330 866Z', '#3b3b40', 9)+shape('M640 868L830 838V858L640 888Z', '#4a4a50', 9)
    return shape('M330 868L640 892L850 862L800 838L420 838Z', '#3b3b40', 11)+shape('M236 620C234 610 242 604 252 604L560 620C570 620 576 626 578 634L640 878C642 888 636 892 626 892L320 872C310 871 304 866 302 858Z', '#58585e', 15)+brush('M262 632L320 846', 6, '#85858c')+bh(446, 752, 1.15, '#f3e6cc', 3)

def b_learner(pal=PAL, eyes=('open', 'open'), mouth='smile'):
    """On a stool, legs hanging, small laptop. The desk edge of the scene crosses at y 850."""
    o = [A(leg([(500, 850, 80), (478, 940, 70), (482, 1000, 58)], 14)+foot(470, 1012, 1, .78), 'll', 500, 850), A(leg([(710, 850, 80), (730, 940, 70), (724, 1000, 58)], 14)+foot(738, 1012, -1, .78), 'lr', 710, 850), torso(pal, 0),
        sleeve([(455, 505, 62), (340, 600, 80), (300, 700, 70), (380, 790, 54)], None, pal), G(laptop(), 100, 130, .78),
        sleeve([(755, 505, 62), (890, 610, 80), (900, 710, 70), (790, 748, 54)], 'down', pal, hrot=-30), collar(pal), strings(pal, .7), badge(pal=pal, y=580)]
    return ''.join(o)+big_head(1.24, -4, 0, 14, shag=.74, ear=46, face_s=1.05, face_y=9, es=1.17, gap=66, look=(-9, 9), eyes=eyes, mouth=mouth)

def b_crossed(pal=PAL, eyes=('open', 'open'), mouth='open', head_rot=-3, head_dy=0, arms='type', shag=.86, look=(-7, 7)):
    """Cross-legged with the laptop. The states change eyes, mouth, arms and palette."""
    legs = furry('M400 800C260 800 170 880 176 960C186 1050 400 1074 605 1070C820 1074 1024 1050 1034 960C1040 880 950 800 810 800Z', 22, 44)
    legs += brush('M236 940C270 870 360 850 440 862', 10, GREY)+brush('M980 940C950 870 860 850 790 866', 10, GREY)+brush('M420 1040C500 1000 540 990 580 985', 8, GREY)+brush('M800 1040C740 1000 700 990 650 985', 8, GREY)
    legs += sole(516, 1004, -62, .72)+sole(698, 1004, 62, .72)
    h = big_head(1, head_rot, 0, head_dy, shag=shag, eyes=eyes, mouth=mouth, look=look); top = collar(pal)+chest(pal, .82)
    if arms == 'type':                                                  # sometimes the typing arm becomes a waving one
        hi = A(sleeve([(755, 505, 62), (900, 560, 80), (1000, 450, 70), (1030, 330, 54)], 'palm', pal, trim=.45), 'w1', css='opacity:0') if parts.MOVE else ''
        return torso(pal, 0)+sleeve([(455, 505, 62), (340, 600, 80), (306, 720, 72), (330, 800, 60)], None, pal)+legs+laptop()+A(sleeve([(755, 505, 62), (890, 610, 82), (930, 720, 74), (800, 800, 54)], 'down', pal, hrot=-14, trim=.45), 'w0')+hi+top+h
    if arms == 'rest':
        return torso(pal, 0)+legs+laptop(1)+sleeve([(455, 505, 62), (320, 620, 82), (300, 740, 72), (420, 800, 52)], 'down', pal, hrot=20)+sleeve([(755, 505, 62), (890, 620, 82), (912, 740, 72), (780, 796, 52)], 'down', pal, hrot=-20)+top+h
    return torso(pal)+legs+laptop(1)+sleeve([(450, 520, 66), (310, 450, 82), (190, 330, 68), (165, 200, 54)], 'fist', pal, trim=.3)+sleeve([(760, 520, 66), (900, 460, 82), (1020, 350, 68), (1050, 220, 54)], 'back', pal, trim=.3)+top+h

def wave(svg, frames=6):
    """Send a wave along the flag: each path gets a few frames, zero movement at the pole and in frame 0."""
    if not parts.MOVE: return svg
    D = lambda x, t: 34*min(1, max(0, x)/330)*(math.sin(x/95-t)-math.sin(x/95)); css = []
    def one(m):
        i = len(css); base = warp(m[1], lambda x, y: (x, y)); T = [2*math.pi*k/frames for k in range(frames)]
        css.append(f'.f{i}{{animation:f{i} 3s linear infinite}}@keyframes f{i}{{'+''.join(f'{100*k/frames:.4g}%{{d:path("{warp(m[1], lambda x, y: (x, y+D(x, t)))}")}}' for k, t in enumerate(T) if k)+'}')
        return f' class="f{i}" d="{base}"'
    head, tail = svg.split('<g ', 1); head = re.sub(r' d="([^"]+)"', one, head)
    T = [2*math.pi*k/frames for k in range(frames)]
    css.append('.fb{animation:fb 3s linear infinite}@keyframes fb{'+''.join(f'{100*k/frames:.4g}%{{transform:translateY({D(280, t):.1f}px) skewY({math.degrees(math.atan((D(330, t)-D(230, t))/100)):.1f}deg)}}' for k, t in enumerate(T) if k)+'}')
    parts.EXTRA[:] = css
    return head+A('<g '+tail, 'fb', 280, 108)
def flag(x=214, y=-190):
    o = ''.join([shape('M0 0C120-60 200-40 300 10C400 50 470 40 560-6C540 60 560 130 600 214C480 262 400 250 290 216C190 180 110 190 24 236Z', PAL['red'], 15), brush('M60 160Q150 120 240 140', 7), brush('M420 60Q480 70 520 40', 7), G(P(BH, '#f8efdc', ' fill-rule="evenodd"')+P(BH_H, '#f8efdc'), 280, 108, 2.7, 7)])
    return G(A(wave(o), 'fl', 0, 0), x, y)
def b_flag(pal=PAL, eyes=('open', 'open'), mouth='open'):
    pole = shape('M190-224L212-226L252 560L228 562Z', '#38383d', 11)+shape(el(200, -236, 24, 24), '#38383d', 11)
    arms = [pole, sleeve([(455, 510, 64), (330, 520, 82), (236, 430, 70), (222, 320, 56)], 'fist', pal, trim=.3), sleeve([(755, 505, 62), (900, 600, 82), (930, 710, 72), (838, 780, 54)], 'back', pal, hrot=-16, trim=.45)]
    return stand_legs()+flag()+upper(pal, arms, 1.03)+big_head(1, 4, shag=.95, eyes=eyes, mouth=mouth, look=(5, 4))

def b_wave(pal=PAL, eyes=('open', 'open'), mouth='open'):
    arms = [sleeve([(450, 510, 66), (320, 520, 86), (200, 420, 74), (170, 300, 58)], 'palm', pal, trim=.3, hrot=-6), sleeve([(765, 505, 66), (890, 590, 86), (944, 700, 74), (940, 790, 58)], 'down', pal)]
    return stand_legs(16)+upper(pal, arms, 1.08)+big_head(1, -6, shag=1.05, eyes=eyes, mouth=mouth, look=(-10, 11))

def b_giant(pal=PAL, eyes=('open', 'open'), mouth='smile', legs=1):
    """Leaning over the hills, both hands on the ridge."""
    arms = [sleeve([(430, 510, 70), (260, 600, 92), (150, 720, 80), (120, 830, 60)], 'down', pal, hrot=4), sleeve([(780, 510, 70), (950, 600, 92), (1060, 720, 80), (1090, 830, 60)], 'down', pal, hrot=-4)]
    return (stand_legs(34) if legs else '')+upper(pal, arms, 1.14)+big_head(1.02, -4, 0, 14, shag=1.18, es=.96, eyes=eyes, mouth=mouth, look=(-5, 13))

def b_mountain(pal=PAL, eyes=('open', 'open'), mouth='smile'):
    """Arms around two peaks like friends."""
    arms = [sleeve([(430, 515, 74), (240, 520, 94), (70, 570, 82), (-20, 670, 62)], 'down', pal, hrot=6, trim=.3), sleeve([(780, 515, 74), (970, 520, 94), (1140, 570, 82), (1230, 670, 62)], 'down', pal, hrot=-6, trim=.3)]
    return stand_legs(44)+upper(pal, arms, 1.2)+big_head(1.02, 0, shag=1.3, es=.94, eyes=eyes, mouth=mouth, look=(5, 5))

def b_sit(pal=PAL, eyes=('open', 'open'), mouth='open'):
    """Sitting with both soles to us."""
    arms = [sleeve([(430, 510, 70), (270, 610, 92), (170, 740, 80), (130, 850, 60)], 'down', pal, hrot=10), sleeve([(780, 510, 70), (940, 610, 92), (1040, 740, 80), (1080, 850, 60)], 'down', pal, hrot=-10)]
    legs = leg([(500, 925, 74), (400, 936, 92), (330, 950, 84)])+leg([(710, 925, 74), (810, 936, 92), (880, 950, 84)])
    return furry('M360 820C340 940 440 980 603 980C770 980 870 940 850 820Z', 14, 50)+upper(pal, arms, 1.14)+legs+brush('M400 850Q470 840 530 880', 9, GREY)+brush('M810 850Q740 840 680 880', 9, GREY)+A(sole(304, 948, -20, .98), 'll', 330, 1030)+A(sole(906, 948, 20, .98), 'lr', 880, 1030)+big_head(1.02, 6, shag=1.35, es=.95, eyes=eyes, mouth=mouth, look=(6, -4))

def b_jump(pal=PAL, eyes=('land', 'land'), mouth='open'):
    legs = furry('M380 830C370 930 450 950 603 946C760 950 836 930 826 830Z', 14, 50)+A(leg([(490, 860, 110), (360, 940, 96), (262, 960, 84)])+sole(222, 968, -34, .95)+brush('M420 860Q360 880 320 890', 9, GREY), 'll', 490, 860)+A(leg([(720, 860, 110), (822, 960, 98), (800, 1070, 78)])+foot(812, 1086, -1, .92), 'lr', 720, 860)
    arms = [sleeve([(450, 510, 66), (330, 480, 82), (240, 340, 70), (225, 200, 56)], 'back', pal, trim=.3), sleeve([(755, 505, 62), (900, 570, 82), (1000, 560, 70), (1050, 450, 54)], 'fist', pal, trim=.4)]
    return legs+upper(pal, arms, 1.03)+big_head(1, -7, shag=.9, eyes=eyes, mouth=mouth)
