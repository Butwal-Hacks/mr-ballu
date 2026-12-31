import parts
from bears import *

def S(d, fill, w=2.6): return shape(d, fill, w, 6, 1)
def B(d, w=2, col=INK): return brush(d, w, col, 6, 1)
def K(d, fill, w=2): return P(d, fill, f' stroke="{INK}" stroke-width="{n(w,1)}" stroke-linejoin="round"')   # plain line for tiny or repeated things
def rect(x, y, w, h): return f'M{x} {y}H{x+w}V{y+h}H{x}Z'
GLOW = False   # card.py turns this on for a 52-week streak
def put(b, x, y, s, base=1080, mid=520):
    glow = ''.join(A(P(el(605, mid, r, r), c), 'gl', 605, mid) for r, c in ((760, '#ffb54a55'), (620, '#ffc65a77'), (490, '#ffdf8f99'))) if GLOW else ''
    return G(glow+A(A(b, 'br', 605, base), 'ho', 605, base), x, y, s, id='ballu')

def cup(x, y, s, c='#e9b44c'):
    return G([S(el(2, 100, 92, 15), '#fff3d6', 3), S('M58 22C96 14 96 74 50 70L52 60C78 60 78 30 58 34Z', c, 3), S('M-60 0C-58 60-44 96-30 102H34C48 96 60 60 62 0Z', c, 3.4), S(el(1, 0, 61, 13), '#fff3d6', 3), E(1, 2, 50, 8, '#a8612d'),
        B('M-46 22Q-40 62-28 84', 3, '#ffdc8d'), B('M-28 101Q0 106 32 101', 2.4)] +
        [A(B(d, 5, '#ffffff'), 'sm', css=f'animation-delay:-{i*.25}s') for i, d in enumerate(('M-20-20C-34-40-4-52-18-78', 'M8-22C-6-46 24-58 8-90', 'M34-20C22-38 46-48 36-70'))], x, y, s)
def note(x, y, c, r): return G([S('M-19-19H19V12L10 20H-19Z', c, 2), P('M19 12L10 20L9 11Z', '#00000033'), B('M-12-8H11', 1.8), B('M-12-1H8', 1.8), B('M-12 6H3', 1.8)], x, y, 1, r)
def cloud(x, y, s, c='#ffffff', w=0):
    d = 'M-100 24C-124 20-122-12-94-12C-92-40-52-48-38-28C-24-58 26-58 36-26C54-42 88-32 86-8C116-10 120 22 98 24Z'
    return G(S(d, c, 2.6/s) if w else P(d, c), x, y, s)

def s1(**look):
    o = [P('M0 0H640V400H0Z', '#f6dfae'), P(el(420, 150, 250, 190), '#fbeecb'), P('M0 262H640V400H0Z', '#c98a4b')]
    o += [B('M0 262H640', 3.4), B('M20 300H210', 1.6, '#8d5527'), B('M380 380H620', 1.6, '#8d5527'), B('M30 350H130', 1.6, '#8d5527'), B('M470 285H600', 1.6, '#8d5527')]
    o += [E(172, 354, 140, 12, '#8d552766'), E(440, 370, 190, 14, '#8d552766'), cup(166, 128, 2.12)]
    return ''.join(o)+put(b_newborn(**look), 252, 58, .29, mid=780)

def room(wall, floor, light):
    o = [P('M0 0H640V400H0Z', wall), P('M0 318H640V400H0Z', floor), B('M0 318H640', 3)]
    o += [S(rect(40, 42, 150, 106), '#d9b27c', 3), note(72, 76, '#ffe07a', -5), note(116, 72, '#9fd6c4', 4), note(158, 80, '#f7b08a', -3), note(84, 120, '#f7f0dc', 5), note(130, 118, '#ffe07a', -4)]
    o += [S('M486 42H598V148H486Z', light, 3), B('M542 42V148', 2.4), B('M486 94H598', 2.4)]                                         # window
    # office chair: the size to compare with
    o += [S('M508 196C508 184 516 180 530 180H584C598 180 604 186 604 198L598 262C597 272 590 276 580 276H532C522 276 515 272 514 262Z', '#557a86', 3.2), S('M506 284C506 276 512 274 520 274H596C606 274 610 278 610 286C610 296 604 300 594 300H520C510 300 506 294 506 284Z', '#6b929c', 3.2),
        S('M553 300H563V336H553Z', '#3a3a40', 2.4), B('M558 336L512 358', 7), B('M558 336L604 358', 7), B('M558 336V366', 7), P(el(512, 361, 7, 7), INK), P(el(604, 361, 7, 7), INK), P(el(558, 368, 7, 7), INK)]
    return ''.join(o)
def s5(bear=None, wall='#a9cbc3', floor='#d8b98a', light='#f9e3a4', glow=''):
    o = room(wall, floor, light)+glow+E(306, 380, 180, 12, '#00000026')
    return o+put(bear or b_crossed(), 114, 26, .325)+cup(74, 334, .42)

def bird(x, y): return B(f'M{x-12} {y}Q{x-6} {y-8} {x} {y}Q{x+6} {y-8} {x+12} {y}', 2)
def person(x, y, h, shirt='#2f7f86', wave=1):
    """Small friend, y is the ground, h the height in px."""
    s = h/100
    arm = '' if wave else 'M13-62L22-38'
    line = lambda d, w, c: f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    legs, left = 'M-7-34L-9-4M7-34L10-4', 'M-13-62L-23-38'
    return G([line(legs, 18, INK), line(legs, 10, '#3f5570'), line(left+arm, 16, INK), line(left+arm, 8, '#c98d5e'), A(line('M12-62L34-92', 16, INK)+line('M12-62L34-92', 8, '#c98d5e'), 'pa', 12, -62) if wave else '', S('M-16-70Q0-76 16-70L14-32H-14Z', shirt, 4), S(el(0, -86, 14, 15), '#c98d5e', 4), P('M-15-88C-14-108 14-108 15-88Q0-98-15-88Z', INK)], x, y, s)
def house(x, y, w, floors, c, fh=30, roof='flat', d=1):
    """Butwal-style house: painted concrete, balcony, flat roof with pillars and a black water tank. y is the ground."""
    rect_ = lambda *a: rect(*(round(v, 1) for v in a)); S = K if fh < 20 else globals()['S']; h = floors*fh; t = y-h; k = fh/30; lw = 2.4*k**.5; o = []
    if roof == 'flat':
        o += [S(rect_(x+w*.62, t-15*k, w*.2, 15*k), '#3c3c42', lw), P(''.join(rect_(x+w*u, t-11*k, 2.4*k, 11*k) for u in (.05, .3, .92)), INK)]
    o += [S(rect_(x, t, w, h), c, lw), P(rect_(x+w*.8, t+1, w*.2-1, h-1), '#00000022')]
    if roof == 'tin': o.append(S(f'M{x-5*k} {t+2*k}L{x+w*.2} {t-16*k}H{x+w*.8}L{x+w+5*k} {t+2*k}Z', '#7f9aa3', lw))
    else: o.append(S(rect_(x-3*k, t-3*k, w+6*k, 5*k), '#f4ead2', lw*.8))
    m = max(2, round(w/(18*k))); win = ''
    for f in range(floors):
        yy = t+f*fh
        for i in range(m):
            cx = x+w*(i+.5)/m
            if f == floors-1 and i == m//2: o.append(S(rect_(cx-5*k, yy+10*k, 10*k, 20*k), '#7a4a2a', lw*.7)); continue
            win += rect_(cx-4.5*k, yy+9*k, 9*k, 10*k)
        if d and f < floors-1: o += [S(rect_(x-4*k, yy+fh-3*k, w+8*k, 4*k), '#f4ead2', lw*.7), B(f'M{x-3*k} {yy+fh-9*k}H{x+w+3*k}', 1.4*k)]+[P(rect_(x+w*j/7-.6*k, yy+fh-9*k, 1.2*k, 7*k), INK) for j in range(8)]
    return ''.join(o)+K(win, '#cfe7ea', lw*.7)
def tree(x, y, s, c='#5f8f4e'):
    S = K if s < .5 else globals()['S']
    return G([S('M-4 0L-3-26H4L5 0Z', '#7a4a2a', 2/s**.3), S('M-24-26C-36-40-24-56-14-56C-10-74 14-74 16-58C32-56 34-34 22-26C10-18-14-18-24-26Z', c, 2.4/s**.3), B('M-10-44Q0-54 10-48', 1.8)], x, y, s)

def s2(**look):
    o = [P('M0 0H640V400H0Z', '#f3c9a4'), P('M0 292H640V400H0Z', '#b9783f'), B('M0 292H640', 3), B('M30 372H190', 1.6, '#8d5527'), B('M500 384H620', 1.6, '#8d5527')]
    o += [E(330, 350, 292, 14, '#7b481f55'), S('M54 148C54 140 60 134 68 134H574C582 134 588 140 588 148V332C588 340 582 346 574 346H68C60 346 54 340 54 332Z', '#f4ead2', 4), P('M58 330H584V334Q582 342 574 342H68Q60 342 58 334Z', '#d8c7a2')]
    cols = 12; kw = 41.6
    for r in range(4):
        for c in range(cols):
            x, y = 72+c*kw, 148+r*45
            if r == 3 and 3 <= c <= 8:
                if c == 3: o.append(K(rect(x, y, kw*6-7, 37), '#5f7f86', 2.4))
                continue
            o.append(K(rect(x, y, kw-7, 37), '#e9b44c' if (r, c) == (0, 0) else '#5f7f86', 2.4)); o.append(P(rect(x+6, y+6, kw-22, 2.4), '#a9c3c6'))
    o += [S('M36 366L228 384L230 394L38 377Z', '#e9b44c', 2.8), S('M36 366L16 369L38 377Z', '#f8d59b', 2.4), P('M22 367L16 369L23 372Z', INK), S('M228 384L244 385L246 395L230 394Z', '#d98a8a', 2.4)]
    return ''.join(o)+E(330, 372, 150, 13, '#7b481f66')+put(b_cub(**look), 162, 80, .282)

def s3(**look):
    o = [P('M0 0H640V400H0Z', '#8fb9b4'), S('M96 0H544L562 206H78Z', '#3b3b40', 4), P('M110 0H530L545 192H95Z', '#1f3a44')]
    o.append(A(P(rect(114, 154, 72, 8), '#ffc93f'), 'cl', 114, 158))
    for y, x, w, c in ((22, 124, 70, '#e9b44c'), (22, 204, 110, '#9fd6c4'), (44, 140, 130, '#f4ead2'), (66, 140, 50, '#f7b08a'), (88, 122, 90, '#9fd6c4'), (110, 136, 40, '#e9b44c'), (132, 118, 60, '#f4ead2'), (44, 440, 60, '#f7b08a'), (66, 460, 50, '#9fd6c4'), (22, 400, 80, '#f4ead2')): o.append(P(rect(x, y, w, 8), c))
    o += [S('M74 206H566L690 420H-50Z', '#c9c9c4', 4), P('M96 216H544L640 384H0Z', '#4a4a50')]
    def pt(u, v):   # u across, v down, with simple perspective
        t = v**1.18; return 100+u*440-(t*104)+u*t*208, 219+t*162
    R_, C_ = 5, 12
    for r in range(R_):
        for c in range(C_):
            hit = (r, c) == (3, 2); a, b = .06, .1; dy = 0 if hit else -5
            q = [pt((c+a)/C_, (r+b)/R_), pt((c+1-a)/C_, (r+b)/R_), pt((c+1-a)/C_, (r+1-b)/R_), pt((c+a)/C_, (r+1-b)/R_)]
            f = lambda k: 'M'+'L'.join(f'{x:.1f} {y+k:.1f}' for x, y in q)+'Z'
            if not hit: o.append(P(f(1), INK))
            if hit and parts.MOVE: o.append(P(f(1), INK))
            key = f'<path d="{f(dy)}" fill="{"#ffc93f" if hit else "#f4ead2"}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
            o.append(A(key.replace('<path', '<path class="kc"') if parts.MOVE else key, 'ky') if hit else key)
    marks = [f'<path d="M112 306L84 292M104 330L72 330M130 290L118 266" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M112 306L84 292M104 330L72 330M130 290L118 266" stroke="#ffc93f" stroke-width="4.5" stroke-linecap="round"/>']
    return ''.join(o)+E(350, 336, 190, 14, '#00000040')+put(b_crawl(**look), 112, 34, .335, 880)+A(marks, 'mk', 146, 330)

def s4(**look):
    o = [P('M0 0H640V400H0Z', '#efc75e'), P('M0 344H640V400H0Z', '#a8683a'), B('M0 344H640', 3), S(rect(56, 34, 118, 92), '#bfe3ea', 3.2), P('M58 124L92 84L112 104L140 70L172 124Z', '#7fa98a'), B('M115 34V126', 2.4), B('M56 80H174', 2.4)]
    o += [S('M462 104H612V114H462Z', '#a8683a', 2.8)]+[S(rect(x, 104-h, w, h), c, 2.4) for x, w, h, c in ((472, 14, 52, '#2f7f86'), (487, 11, 46, '#f4ead2'), (499, 16, 56, '#7b5a8c'), (516, 12, 48, '#5f8f4e'))]+[S('M566 104L562 80H592L588 104Z', '#d98a4a', 2.6), S('M577 80C556 74 556 52 566 48C572 56 576 62 577 70C580 56 588 48 598 50C600 66 592 78 577 80Z', '#5f8f4e', 2.4)]
    o += [E(320, 386, 220, 8, '#00000026'), S('M264 290H376V302H264Z', '#7a4a2a', 3), S('M276 302L258 388H270L290 302ZM364 302L382 388H370L350 302Z', '#7a4a2a', 2.6), B('M268 350H372', 4)]
    bear = put(b_learner(**look), 178, 72, .234, 860)
    d = [S('M60 268H580V286H60Z', '#d9935a', 3.4), P('M62 280H578V284H62Z', '#00000026'), S(rect(76, 286, 16, 102), '#b8743f', 3), S(rect(548, 286, 16, 102), '#b8743f', 3)]
    d += [G([S(rect(442, 277, 76, 14), '#2f7f86', 2.6), S(rect(448, 264, 66, 13), '#f4ead2', 2.6), S(rect(444, 251, 70, 13), '#7b5a8c', 2.6), B('M452 270H506', 1.4)], -108, -110, 1.3)]
    d += [G([f'<path d="{q}" stroke="{INK}" stroke-width="8"/><path d="{q}" stroke="{c}" stroke-width="4"/>' for q, c in (('M136 262L126 226', '#e08a3c'), ('M146 262L150 218', '#2f7f86'), ('M155 262L168 230', '#5f8f4e'))]+[S('M126 256H166L162 291H130Z', '#f4ead2', 2.8)], -62, -110, 1.3)]
    return ''.join(o)+bear+''.join(d)

def s6(**look):
    o = [P('M0 0H640V400H0Z', '#cfe3dc'), P('M326 0H640V376H326Z', '#e7c48f'), B('M326 0V376', 3.4), P('M0 372H640V400H0Z', '#9a9488'), B('M0 373H640', 3.4)]
    o += [B(f'M{x} {y}H{x+26}', 1.8, '#a87f45') for x, y in ((344, 40), (372, 62), (600, 128), (348, 210), (354, 330), (596, 300), (604, 40), (360, 140))]
    o += [cloud(90, 86, .7), cloud(210, 180, .5), P('M0 372V300L50 268L110 306L170 258L240 300L326 270V372Z', '#a7c6b4'),
        S('M424 84H584V373H424Z', '#f4ead2', 4), S('M440 100H568V373H440Z', '#2f7f86', 3.6), S(rect(456, 118, 40, 92), '#286d74', 2.6), S(rect(512, 118, 40, 92), '#286d74', 2.6), S(rect(456, 236, 40, 112), '#286d74', 2.6), S(rect(512, 236, 40, 112), '#286d74', 2.6), P(el(504, 226, 7, 7), '#ffc93f'), S('M410 372H598V386H410Z', '#c9c0ae', 3), S('M410 70H598V84H410Z', '#a8683a', 3)]
    return ''.join(o)+E(230, 378, 150, 9, '#00000033')+put(b_flag(**look), 76, 78, .256)
def s7(**look):
    o = [P('M0 0H640V400H0Z', '#a9d8e6'), P(el(92, 70, 30, 30), '#ffe28a'), cloud(180, 76, .6), cloud(566, 66, .75), P('M0 300C110 262 190 292 300 270C420 246 520 284 640 256V400H0Z', '#a9c98a'), P('M0 344C160 328 440 336 640 326V400H0Z', '#7fae62'), B('M0 344C160 328 440 336 640 326', 3),
        house(30, 350, 112, 3, '#f0a06a', 46), tree(166, 350, .9), house(486, 346, 118, 2, '#8fc4c0', 50, 'tin'), tree(462, 346, .8), tree(622, 352, 1)]
    return ''.join(o)+E(316, 378, 150, 10, '#2f4f2255')+put(b_wave(**look), 138, 26, .302)+E(196, 388, 14, 3, '#2f4f2255')+A(person(192, 388, 44, '#ffc93f'), 'pj', 192, 388)
def s8(**look):
    o = [P('M0 0H640V400H0Z', '#fbdca0'), P(el(548, 78, 34, 34), '#fff3cf'), P('M0 214L60 176L120 204L190 160L260 210L380 206L450 160L520 206L590 172L640 200V400H0Z', '#c9d3a0'), A(cloud(66, 112, .55)+bird(130, 76)+bird(156, 88), 'dr'), A(cloud(566, 142, .5), 'dr', css='animation-duration:3s')]
    o.append(put(b_giant(legs=0, **look), 137, 14, .304, 850))
    o += [S('M-10 288C40 262 90 262 150 276C230 292 260 262 330 262C410 262 440 292 510 276C560 264 610 262 650 284V420H-10Z', '#8fb565', 3.4), P('M0 330C120 296 220 322 320 312C440 300 540 330 640 304V400H0Z', '#76a052'), P('M0 372C120 346 260 372 400 360C500 350 580 366 640 352V400H0Z', '#5f8c43')]
    o += [G(G(h_down(), a, 850, 1.25, r), 137, 14, .304) for a, r in ((118, 4), (1092, -4))]   # paws over the ridge
    # river
    o += [S('M352 262C330 280 420 292 392 310C360 330 262 322 276 350C286 372 330 380 316 410H410C420 372 340 362 346 346C356 328 452 330 454 306C454 286 372 282 368 262Z', '#7cc3dc', 2.8), *(f'<path class="rv" d="{d}" fill="none" stroke="#e2f5fa" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="14 22"/>' for d, w in (('M362 264C360 282 430 288 424 308C420 326 330 326 312 346C304 366 380 374 366 410', 2.2), ('M356 270C350 284 410 292 408 306C402 322 306 324 292 344C288 368 346 374 336 410', 1.8)))]
    cs = ['#f0a06a', '#f4ead2', '#8fc4c0', '#e9b44c', '#d9a3b0', '#9fb8d8']
    for i, (x, y, w, f, k) in enumerate(((236, 294, 17, 2, 7), (260, 290, 15, 1, 8), (282, 288, 16, 3, 6.5), (306, 288, 15, 2, 7), (520, 296, 17, 2, 7), (544, 294, 15, 3, 6.5), (96, 318, 21, 2, 9), (124, 322, 19, 3, 8), (190, 330, 21, 2, 9), (226, 330, 20, 3, 8), (508, 332, 20, 3, 8.5), (540, 330, 23, 1, 11), (572, 326, 20, 2, 9), (38, 366, 28, 2, 12), (76, 374, 26, 3, 11), (112, 372, 30, 1, 14), (170, 382, 28, 2, 12), (214, 384, 25, 3, 11), (440, 376, 28, 2, 12), (478, 380, 26, 3, 11), (520, 378, 30, 1, 14), (578, 376, 28, 2, 12))):
        o.append(house(x, y, w, f, cs[(i*5+i//4) % 6], k, 'tin' if f == 1 else 'flat', 0))
    o += [tree(x, y, s, '#3f7040') for x, y, s in ((20, 336, .28), (66, 330, .26), (252, 334, .26), (610, 340, .3), (20, 384, .36), (148, 386, .36), (256, 390, .36), (556, 388, .36), (622, 386, .4))]
    return ''.join(o)

def peak(x, y, s, m=1):
    """Sharp snow peak; origin is the top."""
    return G([S('M0 0L34 38L52 26L250 300H-230L-60 62L-34 48Z', '#7d96b5', 3.4), P('M34 38L52 26L250 300H90L56 170L70 104Z', '#5d7596'), P('M0 0L34 38L52 26L104 98L84 92L70 120L52 88L34 134L14 96L-10 140L-28 100L-60 126L-66 96L-92 106L-60 62L-34 48Z', '#ffffff'), P('M0 0L34 38L52 26L104 98L84 92L70 120L52 88L46 70L20 52Z', '#d5e4ef'), B('M0 0L10 34L2 60', 2.2)], x, y, s*m, 0, s)
def s9(**look):
    o = [P('M0 0H640V400H0Z', '#b5dcec'), P(el(566, 58, 30, 30), '#ffe9a8'), P('M0 230L60 150L108 206L170 130L236 210L330 150L420 220L478 134L546 206L600 150L640 190V400H0Z', '#d3e8f0')]
    o += [peak(70, 112, 1.12), peak(572, 106, 1.14, -1), put(b_mountain(**look), 121, 20, .33)]
    # small helicopter: the only thing here that people made
    o.insert(3, A(G([S('M-14-6C-6-14 12-12 14 0C12 8-8 8-14 2L-34-2V-6Z', '#e9b44c', 2), S('M2-9C10-8 12-4 13 0H2Z', '#fff', 1.6), A(B('M-18-15H22', 2.4), 'ro', 2, -15), B('M2-14V-9', 2), B('M-10 11H12', 2), B('M-35-11V3', 2)], 160, 66, 1), 'he'))
    # two cloud belts; each repeats, so sliding one step looks the same again
    o += [A([cloud(x, y, z, '#fff').replace('/>', e) for e in (f' stroke="{INK}" stroke-width="4.4"/>', '/>') for k in range(5) for x, y, z in ((-80+200*k, 340, 1.35), (20+200*k, 358, 1.05))], 'c1'), P('M0 366H640V400H0Z', '#fff'), A([cloud(x, y, 1.2, '#dcedf4') for k in range(5) for x, y in ((-60+240*k, 384), (60+240*k, 394))], 'c2'), bird(476, 88), bird(500, 74)]
    return ''.join(o)

RIM = '<filter id="rim" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur in="SourceAlpha" stdDeviation="{0}"/><feComponentTransfer result="a"><feFuncA type="linear" slope="14" intercept="-.7"/></feComponentTransfer><feFlood flood-color="#fff6e2"/><feComposite in2="a" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
def star(x, y, r): return P(f'M{x} {y-r}Q{x} {y} {x+r} {y}Q{x} {y} {x} {y+r}Q{x} {y} {x-r} {y}Q{x} {y} {x} {y-r}Z', '#ffe9a8')
def s10(**look):
    rnd = random.Random(4)
    o = [RIM.format(5.7), P('M0 0H640V400H0Z', '#1b2350'), P('M0 300C120 250 160 120 300 90C430 60 520 20 640 40V230C520 220 480 300 380 330C240 372 120 400 0 400Z', '#2b3570'), P('M60 330C160 290 200 170 320 140C430 116 520 90 610 110C560 190 470 200 420 280C300 340 160 360 60 330Z', '#3d4a8c')]
    dots = [f'<circle cx="{round(rnd.uniform(8, 632))}" cy="{round(rnd.uniform(8, 300))}" r="{r}" fill="#fff6dc"/>' for r in [1.3]*34+[2]*12]+[star(x, y, r) for x, y, r in ((70, 60, 13), (150, 150, 8), (560, 190, 11), (500, 60, 8), (110, 250, 7), (610, 90, 7), (424, 30, 6))]
    o += [A(dots[i::4], f't{i}') for i in range(4)]
    o += [S(el(548, 128, 26, 26), '#e6dcc4', 3), P(el(540, 120, 6, 5), '#c4b796'), P(el(557, 134, 4.5, 4), '#c4b796'), P(el(545, 141, 3, 3), '#c4b796')]
    # Earth: the land strip repeats every 300, so one step to the left closes the loop. The Himalaya is in front first.
    def land(x):
        return G([P('M176 338C200 296 236 312 266 304C300 296 330 306 366 300C404 292 440 306 458 334C446 366 420 364 398 382C386 398 380 410 372 424H334C322 392 298 378 262 382C214 386 184 366 176 338Z', '#79ad58'), P('M196 266C222 250 246 246 260 252C250 266 226 276 204 284Z', '#79ad58'), P('M388 262C412 262 440 276 450 290C430 292 406 284 388 274Z', '#79ad58'),
            K('M236 352L252 330L262 342L276 322L290 340L302 326L316 342L332 318L346 340L358 328L370 342L386 324L406 352Q320 340 236 352Z', '#8aa0bd', 1.8)]+[P(f'M{x} {y}L{x+7} {y+10}L{x+1} {y+8}L{x-6} {y+10}Z', '#fff') for x, y in ((276, 323), (332, 319), (386, 325), (302, 327), (252, 331), (358, 329))], x, 0)
    o += [E(320, 432, 208, 208, '#8fc9e866'), P(el(320, 432, 194, 194), '#3f97c4'), '<clipPath id="globe"><circle cx="320" cy="432" r="193"/></clipPath><g clip-path="url(#globe)">'+A([land(-300), land(0), land(300)] if parts.MOVE else land(0), 'ea')+'</g>', B(el(320, 432, 194, 194), 4)]
    o.append(put('<g filter="url(#rim)">'+b_sit(**look)+'</g>', 161, 13, .262, 1040))
    return ''.join(o)

# ---------- states, all on the phase 5 bear
def sa():
    z = ''.join(A(G('<path d="M-10-12H10L-10 12H10" fill="none" stroke="#f0f5fa" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>', x, y, s, r), 'zz', x, y, f'animation-delay:-{i*.4:.1f}s') for i, (x, y, s, r) in enumerate(((420, 92, .8, 8), (446, 62, 1, -6), (474, 30, 1.2, 8))))
    return s5(b_crossed(COOL, ('closed', 'closed'), 'sleep', 7, 26, 'rest'), '#6f88a6', '#8d94a0', '#dbe7f2')+z
def sb(): return s5(b_crossed(PAL, ('half', 'closed'), 'yawn', 5, 0, 'stretch'), '#b9cdd2', '#cdb898', '#fbe7b0')
def sc(): return s5(b_crossed(GOLD))
def sd():
    g = ''.join(A(P(el(306, 200, a, b), c), 'gl', 306, 200) for a, b, c in ((250, 232, '#ffb54a55'), (205, 196, '#ffc65a77'), (165, 165, '#ffdf8f99')))
    return s5(b_crossed(WARM), '#eba56a', '#c98a55', '#fff0b8', g)
def se(pal=PAL):
    m = ''.join(P(d, '#d7141a', f' stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"') for d in ('M200 34L194 6L205 5Z', 'M178 38L158 16L168 9Z', 'M154 176L120 170L124 159Z', 'M424 76L452 52L459 60Z', 'M436 104L468 96L469 107Z', 'M404 54L416 22L426 26Z', 'M158 236L130 250L128 240Z', 'M438 254L466 268L460 276Z'))
    return room('#a9cbc3', '#d8b98a', '#f9e3a4')+A(E(306, 384, 96, 8, '#00000033'), 'sh', 306, 384)+put(A(b_jump(pal), 'jp', 605, 1130), 134, 26, .285)+cup(74, 334, .42)+A(m, 'mk', 306, 190)

# ---------- looks for any phase: small drawings beside the head (x, y in the scene)
HEADS = [(418, 240), (336, 156), (276, 183), (319, 130), (306, 105), (231, 142), (321, 101), (321, 90), (321, 102), (319, 82)]
def sleep_marks(x, y):
    """Cool tint and z letters."""
    d = '<path d="M-10-12H10L-10 12H10" fill="none" stroke="{}" stroke-width="{}" stroke-linejoin="round" stroke-linecap="round"/>'
    at = ((100, 60, .6, 8), (126, 46, .8, -6), (154, 34, 1, 8)) if y < 110 else ((84, -14, .6, 8), (106, -36, .8, -6), (130, -60, 1, 8))   # below the speech bubble
    z = ''.join(A(G(d.format(INK, 9)+d.format('#f0f5fa', 5), x+a, y+b, k, r), 'zz', x+a, y+b, f'animation-delay:-{i*.4:.1f}s') for i, (a, b, k, r) in enumerate(at))
    return P(rect(0, 0, 640, 400), '#35507c4d')+z
def joy_marks(x, y):
    """The red ink marks of the milestone picture, around the head."""
    m = ''.join(G(P('M-5 14L6 13L0-13Z', '#d7141a', f' stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"'), x+100*math.cos(math.radians(a)), y+100*math.sin(math.radians(a)), 1.15, a-90) for a in (-166, -146, 176, -34, -14, 4))
    return A(m, 'bm', x, y)

# ---------- the speech bubble: left edge, middle y, and the point near the mouth that the tail shows
SPEECH = [(386, 66, 440, 150), (404, 34, 398, 92), (372, 76, 356, 130), (222, 27, 326, 50), (364, 24, 372, 70), (330, 40, 310, 96), (384, 74, 392, 112), (378, 34, 396, 74), (390, 100, 384, 126), (392, 44, 396, 74)]
def bubble(p, line, size=19):
    x, y, a, b = SPEECH[p-1]; w, h = .56*size*len(line)+30, 36; x = min(x, 630-w)+w/2
    c = min(max(a, x-w/2+30), x+w/2-30); d = f'M{x-w/2+16:.0f} {y-h/2:.0f}H{x+w/2-16:.0f}Q{x+w/2:.0f} {y-h/2:.0f} {x+w/2:.0f} {y}Q{x+w/2:.0f} {y+h/2:.0f} {x+w/2-16:.0f} {y+h/2:.0f}H{c+9:.0f}L{a} {b}L{c-9:.0f} {y+h/2:.0f}H{x-w/2+16:.0f}Q{x-w/2:.0f} {y+h/2:.0f} {x-w/2:.0f} {y}Q{x-w/2:.0f} {y-h/2:.0f} {x-w/2+16:.0f} {y-h/2:.0f}Z'
    return f'<g class="sp" style="transform-origin:{a}px {b}px">{K(d, "#fffaf0", 3)}<text x="{x:.0f}" y="{y+size*.34:.0f}" font-size="{size}" font-weight="700" text-anchor="middle" fill="{INK}" font-family="system-ui,-apple-system,Segoe UI,Helvetica,Arial,sans-serif">{line}</text></g>'
