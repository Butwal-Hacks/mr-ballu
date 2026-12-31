"""Mr Ballu, drawn from hand-written paths. Bear space is about 1200 x 1200 units.
brush() turns a path into an uneven ink line; every other helper is a body part."""
import math, random, re, zlib

INK, CREAM, WHITE, GREY = '#111112', '#f8d59b', '#fffaf0', '#47474c'
PAL = dict(red='#d7141a', shade='#a90d14', string='#d7141a', rim='#ffffff', disc='#d7141a', letters='#ffffff')
GOLD = dict(PAL, string='#ffc21f', rim='#fff0b0', disc='#f0a818', letters='#3a1d05')
WARM = dict(GOLD, red='#c4000f', shade='#8c0410')
COOL = dict(PAL, red='#a8283a', shade='#7c1c30', disc='#a8283a', string='#a8283a', rim='#e3e8f0', letters='#e3e8f0')
MOVE = False      # build.py turns this on for the animated files
EXTRA = []        # keyframes made while drawing (the flag)
def A(s, cls, x=None, y=None, css=''):
    """Group that motion.py can move, with its joint at x, y. The still files get no group."""
    if isinstance(s, (list, tuple)): s = ''.join(s)
    if not MOVE: return s
    st = (f'transform-origin:{n(x)}px {n(y)}px;' if x is not None else '')+css
    return f'<g class="{cls}"'+(f' style="{st.rstrip(";")}"' if st else '')+f'>{s}</g>'
def rng(*k): return random.Random(zlib.crc32(repr(k).encode()))   # same path, same wobble, in every file

def n(v, k=0):
    s = f'{v:.{k}f}'
    if '.' in s: s = s.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s

def flat(d, step=14):
    """Path (absolute M L H V C Q Z) to evenly spaced points."""
    t = re.findall(r'[A-Za-z]|-?\d*\.?\d+', d); i = 0; c = None; p = (0, 0); out = []; start = p
    def num():
        nonlocal i; i += 1; return float(t[i-1])
    while i < len(t):
        if t[i].isalpha(): c = t[i]; i += 1
        if c == 'Z': segs = [p, start]
        elif c == 'H': segs = [p, (num(), p[1])]
        elif c == 'V': segs = [p, (p[0], num())]
        elif c in 'ML': segs = [p, (num(), num())]
        elif c in 'QC': segs = [p] + [(num(), num()) for _ in range(2 if c == 'Q' else 3)]
        else: raise ValueError(c)
        if c == 'M': p = start = segs[1]; out.append(p); c = 'L'; continue
        L = sum(math.dist(a, b) for a, b in zip(segs, segs[1:])); m = max(1, round(L/step))
        for k in range(1, m+1):
            q, u = segs, k/m
            while len(q) > 1: q = [(a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u) for a, b in zip(q, q[1:])]
            out.append(q[0])
        p = segs[-1]
    return out

def poly(pts, k=0, close=True):
    f = 10**k; q = [(round(x*f), round(y*f)) for x, y in pts]
    s = f'M{n(q[0][0]/f,k)} {n(q[0][1]/f,k)}l'
    s += ' '.join(f'{n((b[0]-a[0])/f,k)} {n((b[1]-a[1])/f,k)}' for a, b in zip(q, q[1:]) if a != b)
    return s.replace(' -', '-') + ('z' if close else '')

def brush(d, w=17, col=INK, step=14, k=0, taper=True):
    """Uneven ink line along a path. Closed paths give a ring, open ones taper at the ends."""
    pts = d if isinstance(d, list) else flat(d, step)
    if not isinstance(d, list) and len(pts) < 12: pts = flat(d, max(.5, step*len(pts)/12))
    closed = len(pts) > 3 and math.dist(pts[0], pts[-1]) < step*.6
    if closed: pts = pts[:-1]
    r_ = rng([(round(x), round(y)) for x, y in pts[:40]], w); N = len(pts); a, b = r_.random()*6.3, r_.random()*6.3; A, B = [], []
    for i, (x, y) in enumerate(pts):
        p, q = (pts[i-1], pts[(i+1) % N]) if closed else (pts[max(0, i-1)], pts[min(N-1, i+1)])
        dx, dy = q[0]-p[0], q[1]-p[1]; L = math.hypot(dx, dy) or 1; u = i/N if closed else i/(N-1)
        h = w/2*(1+.3*math.sin(a+u*6.283*2)+.16*math.sin(b+u*6.283*7))
        if not closed and taper: h *= min(1, .12+2.6*math.sin(math.pi*u)**.8)
        A.append((x-dy/L*h, y+dx/L*h)); B.append((x+dy/L*h, y-dx/L*h))
    if closed: return f'<path fill="{col}" fill-rule="evenodd" d="{poly(A,k)}{poly(B,k)}"/>'
    return f'<path fill="{col}" d="{poly(A+B[::-1],k)}"/>'

def shape(d, fill, w=17, step=14, k=0):
    return (f'<path fill="{fill}" stroke="{INK}" stroke-width="{n(w*.6,1)}" stroke-linejoin="round" d="{d}"/>' + brush(d, w, INK, step, k))

def P(d, fill, x=''): return f'<path fill="{fill}" d="{d}"{x}/>'
def E(x, y, rx, ry, fill, rot=0, x_=''):
    t = f' transform="rotate({n(rot,1)} {n(x,1)} {n(y,1)})"' if rot else ''
    return f'<ellipse cx="{n(x,1)}" cy="{n(y,1)}" rx="{n(rx,1)}" ry="{n(ry,1)}" fill="{fill}"{t}{x_}/>'
def el(x, y, a, b):
    c = .5523; return f'M{x-a} {y}C{x-a} {y-b*c} {x-a*c} {y-b} {x} {y-b}C{x+a*c} {y-b} {x+a} {y-b*c} {x+a} {y}C{x+a} {y+b*c} {x+a*c} {y+b} {x} {y+b}C{x-a*c} {y+b} {x-a} {y+b*c} {x-a} {y}Z'
def G(s, x=0, y=0, sc=1, rot=0, sy=None, id=None):
    if isinstance(s, (list, tuple)): s = ''.join(s)
    t = f'translate({n(x,1)} {n(y,1)})' + (f'rotate({n(rot,1)})' if rot else '') + (f'scale({n(sc,3)}{"" if sy is None else " "+n(sy,3)})' if sc != 1 or sy is not None else '')
    return f'<g{" id=%r" % id if id else ""} transform="{t}">'.replace("'", '"') + s + '</g>'

# ---------- fur
def warp(d, f):
    """Move every point of a path through f(x, y). The commands stay the same, so CSS can blend the results."""
    t = re.findall(r'[A-Za-z]|-?\d*\.?\d+', d); i = 0; c = ''; p = (0, 0); st = p; o = ''; last = ''
    while i < len(t):
        if t[i].isalpha(): c = t[i]; i += 1
        if c in 'zZ': o += 'Z'; p = st; last = ''; continue
        k = dict(m=1, l=1, h=1, v=1, q=2, c=3)[c.lower()]; q = []
        for _ in range(k):
            if c in 'hv' or c in 'HV': v = float(t[i]); i += 1; a = (v, p[1]) if c == 'H' else (p[0], v)
            else: a = (float(t[i]), float(t[i+1])); i += 2
            if c.islower(): a = (p[0]+a[0], p[1]+a[1])
            q.append(a)
        p = q[-1]
        if c in 'mM': st = p
        C = 'L' if c in 'hHvV' else c.upper(); e = ' '.join(n(z) for a in q for z in f(*a)).replace(' -', '-')
        o += (C if C != last else ('' if e[0] == '-' else ' '))+e; last = C
        if c in 'mM': c = 'l' if c == 'm' else 'L'
    return o

def tufts(vt, shag=1, puff=0):
    """Alternating valley / tip points to a shaggy closed outline."""
    if puff: vt = [v if i % 2 else (605+(v[0]-605)*(1+puff), 250+(v[1]-250)*(1+puff)) for i, v in enumerate(vt)]
    N = len(vt); d = f'M{n(vt[0][0])} {n(vt[0][1])}'
    for i in range(0, N, 2):
        v, t, w = vt[i], vt[i+1], vt[(i+2) % N]
        m = ((v[0]+w[0])/2, (v[1]+w[1])/2); t = (m[0]+(t[0]-m[0])*shag, m[1]+(t[1]-m[1])*shag)
        bx, by = (t[0]-m[0])*.32, (t[1]-m[1])*.32
        a = ((v[0]+t[0])/2+bx, (v[1]+t[1])/2+by); b = ((w[0]+t[0])/2-bx*.5, (w[1]+t[1])/2-by*.5)
        d += 'Q'+' '.join(n(z) for z in (*a, *t, *b, *w)).replace(' -', '-')
    return d+'Z'

def furry(d, size=26, every=46, lean=.7, fill=INK):
    """Shaggy version of a smooth closed path; tufts lean down like hanging fur."""
    p = flat(d, every)[:-1]; N = len(p); vt = []; R = rng(d, size)
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(p, p[1:]+p[:1])); s = 1 if area > 0 else -1
    for i, a in enumerate(p):
        b = p[(i+1) % N]; L = math.dist(a, b) or 1; nx, ny = s*(b[1]-a[1])/L, -s*(b[0]-a[0])/L; z = size*(.35+1.1*R.random())*(.3 if ny > .8 else 1)
        vt += [a, ((a[0]+b[0])/2+nx*z, (a[1]+b[1])/2+ny*z*.7+z*lean)]
    return P(tufts(vt), fill)

# ---------- limbs
def limb(sp):
    """Spine [(x, y, radius)...] to its two sides."""
    S = [sp[0]]+list(sp)+[sp[-1]]; q = []
    for i in range(1, len(S)-2):
        a, b, c, d = S[i-1:i+3]
        for k in range(10):
            u = k/10; q.append(tuple(.5*(2*b[j]+(c[j]-a[j])*u+(2*a[j]-5*b[j]+4*c[j]-d[j])*u*u+(3*b[j]-a[j]-3*c[j]+d[j])*u**3) for j in range(3)))
    q.append(tuple(map(float, sp[-1]))); A, B = [], []
    for i, (x, y, r) in enumerate(q):
        p, w = q[max(0, i-1)], q[min(len(q)-1, i+1)]; dx, dy = w[0]-p[0], w[1]-p[1]; L = math.hypot(dx, dy) or 1
        A.append((x-dy/L*r, y+dx/L*r)); B.append((x+dy/L*r, y-dx/L*r))
    e, f = q[-1], q[-3]
    return A, B, math.degrees(math.atan2(e[1]-f[1], e[0]-f[0]))-90

def sleeve(sp, hand='down', pal=PAL, trim=.4, hs=1, hrot=0, cuff=1, folds=1, SIDE=''):
    """Arm of the hoodie. trim hides the start of each side line so the shoulder melts into the body."""
    A_, B, ang = limb(sp); x, y, r = sp[-1]; o = []
    N = len(A_); col = pal['red']
    side = 'l' if x < sp[0][0] or sp[0][0] < 603 else 'r'; side = SIDE or side
    if hand: o.append(A(G(HANDS[hand](), x, y, hs*r/50, ang+hrot), 'h'+side, x, y))
    x0, y0, r0 = sp[0]; t0 = math.atan2(B[0][1]-y0, B[0][0]-x0)
    cap = [(x0+r0*math.cos(t0-k*math.pi/6), y0+r0*math.sin(t0-k*math.pi/6)) for k in range(1, 6)]
    o.append(P(poly(A_+B[::-1]+cap), col))
    a, b = (0, int(N*trim)) if sp[-1][0] < sp[0][0] or sp[0][0] < 603 else (int(N*trim), 0)
    o += [brush(A_[a:], 17), brush(B[b:], 17)]
    if folds:
        i = int(N*.52); m = lambda z, u: ((z[0]*(1-u)+(A_[z[2]][0]+B[z[2]][0])/2*u), (z[1]*(1-u)+(A_[z[2]][1]+B[z[2]][1])/2*u))
        for S, j in ((A_, i), (A_, i+3), (B, i+5)):
            if j < N-2:
                s = S[j]; q = m((s[0], s[1], j), .85); e = S[max(0, j-3)]
                c = ((s[0]+q[0])/2+(e[0]-s[0])*.3, (s[1]+q[1])/2+(e[1]-s[1])*.3)
                o.append(brush(f'M{n(s[0])} {n(s[1])}Q{n(c[0])} {n(c[1])} {n(q[0])} {n(q[1])}', 9))
    if cuff:
        w = r*1.12; h = 44
        c = f'M{n(-w)} -8C{n(-w*.5)} 6 {n(w*.5)} 6 {n(w)} -8C{n(w*1.05)} 10 {n(w*1.03)} 25 {n(w*.97)} {h-6}C{n(w*.5)} {h+8} {n(-w*.5)} {h+8} {n(-w*.97)} {h-6}C{n(-w*1.03)} 25 {n(-w*1.05)} 10 {n(-w)} -8Z'
        o.append(G([shape(c, col, 15)]+[brush(f'M{n(w*u)} 8L{n(w*u*.97)} {h-6}', 7) for u in (-.66, -.34, 0, .34, .66)], x, y, 1, ang))
    return A(o, 'a'+side, sp[0][0], sp[0][1])

def claw(x, y, rot=0, s=1): return G(P('M-13-16C-14-30 14-30 13-16C14 4 6 22 0 25C-8 20-14 4-13-16Z', CREAM, f' stroke="{INK}" stroke-width="5"'), x, y, s, rot)
def h_down():
    return P('M-54 0C-70 50-62 112-30 128C0 142 40 134 56 104C70 70 62 30 54 0Z', INK, f' stroke="{INK}" stroke-width="8" stroke-linejoin="round"') + \
        brush('M-46 40C-56 70-48 100-36 112', 6, GREY) + brush('M44 40C54 62 52 80 48 92', 5, GREY) + claw(-30, 104, 12) + claw(0, 114, 0) + claw(30, 102, -12)
def h_palm():
    b = el(0, 62, 66, 62)
    f = [(-52, 108, 22), (-19, 134, 8), (19, 134, -8), (52, 108, -22)]
    return P(b, INK) + ''.join(E(x, y, 25, 32, INK, r) for x, y, r in f) + ''.join(brush(f'M{x-9} {y+26}Q{x+4} {y+34} {x+14} {y+22}', 5, GREY) for x, y, r in f) + \
        E(0, 66, 34, 27, CREAM) + ''.join(E(x*.92, y-4, 12, 18, CREAM, r) for x, y, r in f)
def h_fist():
    return P(el(0, 62, 66, 66), INK) + brush('M-50 30Q-66 62-46 100', 6, GREY) + ''.join(E(-6+3*i, 34+30*i, 21, 13, CREAM, -8) for i in range(3))
def h_back():
    return P(el(0, 62, 66, 64), INK)+''.join(E(x, y, 24, 26, INK) for x, y in ((-40, 104), (0, 118), (40, 104))) + ''.join(brush(f'M{x} 86Q{x+5} 104 {x} 124', 6, GREY) for x in (-20, 20))+brush('M-56 40Q-68 70-58 96', 6, GREY)
def h_flop():   # empty end of a sleeve that is too long
    return ''
HANDS = dict(down=h_down, palm=h_palm, fist=h_fist, back=h_back, flop=h_flop)

def sole(x, y, rot=0, s=1):
    t = [(-54, -38, -24), (-20, -66, -8), (20, -66, 8), (54, -38, 24)]
    return G([P('M-88 10C-92-60-56-112 0-112C56-112 92-60 88 10C86 74 48 112 0 112C-48 112-86 74-88 10Z', INK, f' stroke="{GREY}" stroke-width="5"'),
        E(0, 34, 50, 44, CREAM)]+[E(a, b, 17, 26, CREAM, r) for a, b, r in t], x, y, s, rot)
def foot(x, y, m=1, s=1):
    """Standing foot seen from the front, toes to the left (m=-1 flips)."""
    return G([P('M-112 60C-124 18-92-14-40-22C10-40 88-30 104 10C112 44 104 66 90 70C30 80-60 82-100 76Z', INK), brush('M-86 6C-60-20-10-26 24-20', 9, GREY),
        claw(-84, 50, 14, 1.15), claw(-48, 55, 8, 1.25), claw(-6, 56, 4, 1.3)], x, y, s*m, 0, s)

def leg(sp, size=20):
    A, B, _ = limb(sp); p = A+B[::-1]
    return P(poly(p), INK)+furry(poly_abs(p), size, 44)
def poly_abs(p): return 'M'+'L'.join(f'{n(x)} {n(y)}' for x, y in p)+'Z'

# ---------- head
HEAD = [(436,392),(396,350),(412,330),(378,318),(406,288),(380,270),(414,236),(384,226),(402,196),(372,168),(392,146),(376,112),(414,104),(410,68),(456,82),(462,44),(500,78),(520,56),
 (538,110),(600,26),(588,70),(648,44),(642,92),(676,30),(692,52),(756,28),(746,56),(800,72),(776,92),(812,132),(782,142),(804,190),(782,196),(834,240),(802,240),(842,298),(806,292),(832,346),(792,352),(800,398),
 (752,402),(744,438),(700,434),(676,466),(640,450),(604,478),(570,448),(524,456),(500,428),(462,428)]
def eye(x, y, mode, s=1, look=(0, 0), m=1):
    a, b = 31*s, 30*s; w = E(x, y, a, b, WHITE)
    if mode == 'land': return A(eye(x, y, 'happy', s), 'ea1')+(A(eye(x, y, 'open', s, look), 'ea2', css='opacity:0') if MOVE else '')
    if mode == 'open': return A(w + A(E(x+look[0]*s, y+look[1]*s, 17.5*s, 18.5*s, INK) + E(x+look[0]*s+6*s, y+look[1]*s-8*s, 5.6*s, 5.6*s, WHITE), 'pu'), 'ey', x, y)
    if mode == 'half': return A(w + E(x+look[0]*s, y+7*s, 16*s, 16*s, INK) + E(x+look[0]*s+5*s, y+4*s, 4.6*s, 4.6*s, WHITE)+P(f'M{n(x-a-4)} {n(y-6)}Q{n(x)} {n(y-24*s)} {n(x+a+4)} {n(y-6)}V{n(y-b-6)}H{n(x-a-4)}Z', INK), 'ey', x, y)
    if mode == 'happy': return w + E(x, y+12*s, a+1, b, INK)
    return f'<path d="M{n(x-a)} {n(y-2)}Q{n(x)} {n(y+36*s)} {n(x+a)} {n(y-2)}" fill="none" stroke="{WHITE}" stroke-width="10" stroke-linecap="round"/>'
def face(eyes=('open', 'open'), mouth='smile', es=1, look=(4, 4), gap=64, tilt=-9, my=1):
    m = 'M0-88C30-88 46-66 54-54C82-38 91-14 90 8C88 58 46 88 0 88C-48 88-90 58-91 10C-92-20-74-42-50-58C-38-76-22-88 0-88Z'
    both = [eye(q*(gap+(14 if e in ('closed', 'half') else 0)), -74 if e == 'closed' else -64 if e == 'half' else -60, e, es, look) for q, e in ((-1, eyes[0]), (1, eyes[1]))]
    if MOVE and eyes[1] == 'open': both[1] = A(both[1], 'wk')+A(eye(gap+8, -72, 'closed', es), 'wa', css='opacity:0')   # the wink
    o = [*both,
        P(m, CREAM), brush('M-82 34C-66 74-26 90 6 88C44 86 74 60 84 34', 7, '#e0b26f'),
        E(0, -28, 41, 26, '#38201a'), brush('M-24-40C-10-50 12-49 24-41', 9, '#78503f')]
    br = -114-12*(es-1)
    for q, e in ((-1, eyes[0]), (1, eyes[1])):
        z = -14 if e in ('open',) else (4 if e == 'half' else 0)
        o.append(brush(f'M{q*(gap+36)} {n(br+20+z)}Q{q*(gap+2)} {n(br-24+z)} {q*(gap-30)} {n(br+12+z)}', 13, GREY))
    if mouth == 'smile': o += [brush('M0-4L1 22', 7), brush('M-66 16C-44 52 44 52 66 16', 11), brush('M-74 18Q-66 8-58 14', 6), brush('M74 18Q66 8 58 14', 6)]
    if mouth == 'open': o += [P('M-64 12C-40 24 40 24 64 12C60 50 34 72 0 72C-34 72-60 50-64 12Z', INK), P('M-36 52C-26 34-8 34 0 42C8 34 26 34 36 52C24 66-24 66-36 52Z', '#ee6a6c'), brush('M0-4V20', 7), brush('M-76 14Q-68 4-58 12', 7), brush('M76 14Q68 4 58 12', 7)]
    if mouth == 'sleep': o += [brush('M0-4L1 18', 7), f'<path d="M-34 24Q-15 42 1 20Q17 42 36 24" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>']
    if mouth == 'yawn': o.append(A([P(el(0, 40, 30, 34), INK), P('M-20 56Q0 36 20 56Q0 74-20 56Z', '#ee6a6c')], 'mo', 0, 34))
    return G(o, 605, 268, 1, tilt, id='face')
def head(shag=1, ear=0, face_s=1, face_y=0, **k):
    o = [P(tufts(HEAD, shag, .035), INK)]
    if ear: o += [A([E(438, 128, ear, ear*.95, INK), E(440, 132, ear*.56, ear*.5, '#33302f', -20)], 'e1l', 470, 170), A([E(764, 118, ear, ear*.95, INK), E(762, 122, ear*.56, ear*.5, '#33302f', 20)], 'e1r', 734, 160)]
    else:                                                               # these ears hide in the fur until they move
        a, b = (P(d, INK) if MOVE else '' for d in ('M424 170C404 100 430 66 470 70C512 78 524 120 516 160Z', 'M690 140C672 90 694 52 734 50C774 54 790 100 776 150Z'))
        o += [A(a+brush('M428 124C452 92 486 98 506 134', 12, GREY), 'e1l', 480, 170), A(b+brush('M672 92C690 62 724 56 742 66', 12, GREY), 'e1r', 730, 150)]
    o += [brush(d, 9, GREY) for d in ('M404 250Q428 214 462 208', 'M400 296Q424 270 444 262', 'M732 148Q770 160 782 204', 'M764 232Q800 238 812 272', 'M418 334Q428 370 438 388', 'M790 300Q796 330 786 350')]
    o.append(G(face(**k), 605*(1-face_s), 268*(1-face_s)+face_y, face_s))
    return ''.join(o)

# ---------- hoodie
BH = 'M-19-24H-7V-7C9-13 14-3 14 8C14 23 6 30-7 24V27H-19ZM-7 2V16C0 19 2 15 2 8C2 1 0-2-7 2Z'
BH_H = 'M18-4H25V7C33 3 36 7 36 13V27H29V15C29 11 27 11 25 13V27H18Z'
def bh(x, y, s, fill, rot=0): return G(P(BH, fill, ' fill-rule="evenodd"')+P(BH_H, fill), x, y, s, rot)
def badge(x=738, y=572, s=1, pal=PAL):
    return G([P(el(0, 0, 54, 54), INK), P(el(0, 0, 48, 48), pal['rim']), P(el(0, 0, 41, 41), pal['disc']), brush('M-32-12Q-24-32-2-35', 5, '#ffffff66'), bh(-8, -2, .92, pal['letters'])], x, y, s, id='badge')
def strings(pal=PAL, l=1, x1=520, x2=670):
    o = []
    for x, sw in ((x1, -6), (x2, -8)):
        d = f'M{x} 490L{x+sw} {n(490+135*l)}'
        o.append(A(f'<g fill="none" stroke-linecap="round"><path d="{d}" stroke="{INK}" stroke-width="20"/><path d="{d}" stroke="{pal["string"]}" stroke-width="{8 if pal["string"]==pal["red"] else 11}"/><path d="M{x+sw} {n(496+140*l)}v18" stroke="{INK}" stroke-width="13"/></g>', 'st', x, 490))
    return '<g id="drawstrings">'+''.join(o)+'</g>'
def torso(pal=PAL, pocket=1, w=1, hem=1):
    q = lambda x: n(603+(x-603)*w)
    r = pal['red']
    o = [shape(f'M{q(405)} 440C{q(350)} 480 {q(368)} 620 {q(352)} 836C{q(480)} 884 {q(720)} 884 {q(846)} 836C{q(834)} 620 {q(858)} 480 {q(802)} 440C{q(700)} 500 {q(500)} 500 {q(405)} 440Z', r)]
    if hem:
        o.append(shape(f'M{q(350)} 816C{q(480)} 864 {q(720)} 864 {q(848)} 816C{q(852)} 834 {q(850)} 850 {q(842)} 864C{q(720)} 908 {q(480)} 908 {q(358)} 864C{q(350)} 850 {q(346)} 834 {q(350)} 816Z', r, 14))
        for i in range(1, 14):
            u = i/14; x = 350+498*u; y = 822+36*math.sin(math.pi*u); o.append(brush(f'M{q(x)} {n(y+4)}L{q(x-2)} {n(y+34)}', 6))
    if pocket: o += [brush(f'M{q(405)} 790C{q(440)} 760 {q(462)} 726 {q(472)} 684C{q(550)} 676 {q(640)} 676 {q(714)} 686C{q(726)} 730 {q(748)} 764 {q(780)} 790', 11), brush(f'M{q(412)} 790L{q(424)} 826', 9), brush(f'M{q(772)} 790L{q(758)} 830', 9), brush(f'M{q(462)} 816Q{q(560)} 820 {q(640)} 794', 8)]
    return ''.join(o)
def collar(pal=PAL):
    return shape('M405 338C366 352 362 384 384 398C364 418 372 448 404 444C470 444 540 490 603 534C680 488 760 446 846 444C880 438 878 404 862 394C880 362 852 326 812 318C700 300 500 300 405 338Z', pal['red']) + \
        shape('M462 380L603 520L776 366Z', CREAM, 13) + brush('M404 444C480 440 540 500 590 540', 15) + brush('M846 444C760 440 670 490 612 536', 15) + \
        brush('M384 398Q402 394 424 408', 8) + brush('M862 394Q836 388 814 402', 8)
def chest(pal=PAL, l=1, b=1): return strings(pal, l)+(badge(pal=pal) if b else '')
def big_head(s=1, rot=0, dx=0, dy=0, **k):
    """Head scaled and turned around the chin."""
    return A(f'<g id="head" transform="translate({n(605+dx)} {n(440+dy)})rotate({rot})scale({n(s,3)})translate(-605-440)">'+head(**k)+'</g>', 'hd', 605+dx, 440+dy)
