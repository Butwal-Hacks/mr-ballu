"""Writes every SVG (needs only Python; rsvg-convert and magick measure the bears). Run: python3 src/build.py"""
import pathlib, subprocess, re
import parts, motion, scenes as s, bears as b
OUT = pathlib.Path(__file__).resolve().parent.parent
PHASES = [  # file, name, scene, bear, icon colour, icon head, desc
 ('01-newborn', 'Newborn', s.s1, b.b_newborn, '#f6dfae', dict(shag=.5, ear=74, face_s=1.18, face_y=24, es=1.3, gap=74), 'Tiny newborn Mr Ballu curled up in a red hoodie hood beside a tea cup that is bigger than he is.'),
 ('02-cub', 'Cub', s.s2, b.b_cub, '#f3c9a4', dict(shag=.62, ear=66, face_s=1.12, face_y=16, es=1.26, gap=70, mouth='open'), 'Cub Mr Ballu sits in a far too big red hoodie in front of a computer keyboard of about his height.'),
 ('03-explorer', 'Explorer', s.s3, b.b_crawl, '#8fb9b4', dict(shag=.7, ear=52, face_s=1.06, face_y=10, es=1.18, gap=67, mouth='open'), 'Young Mr Ballu crawls over a laptop keyboard and presses one key.'),
 ('04-learner', 'Learner', s.s4, b.b_learner, '#efc75e', dict(shag=.74, ear=46, face_s=1.05, face_y=9, es=1.17, gap=66), 'Mr Ballu, the size of a school child, works on a small laptop at a big study desk. His feet hang above the floor.'),
 ('05-hacker', 'Hacker', s.s5, b.b_crossed, '#a9cbc3', dict(shag=.86, mouth='open'), 'Person-size Mr Ballu sits cross-legged with a laptop, near sticky notes, a cup and an office chair.'),
 ('06-builder', 'Builder', s.s6, b.b_flag, '#e7c48f', dict(shag=.95, mouth='open'), 'Mr Ballu stands as tall as a door and holds the bh flag.'),
 ('07-big-ballu', 'Big Ballu', s.s7, b.b_wave, '#a9d8e6', dict(shag=1.05, mouth='open'), 'Mr Ballu is taller than the houses and waves to a small person below.'),
 ('08-giant', 'Giant', s.s8, b.b_giant, '#c9d3a0', dict(shag=1.18, es=.96), 'Giant Mr Ballu leans over the hills above a town with small Butwal-style houses and a river.'),
 ('09-mountain', 'Mountain', s.s9, b.b_mountain, '#d3e8f0', dict(shag=1.3, es=.94), 'Mr Ballu stands shoulder to shoulder with snow peaks, clouds at his waist.'),
 ('10-legend', 'Legend', s.s10, b.b_sit, '#3d4a8c', dict(shag=1.35, es=.95, mouth='open'), 'Mr Ballu sits on the Earth among the stars. The Himalaya is a small white line below him.')]
STATES = [('a-resting', 'Resting', s.sa, 'Mr Ballu sleeps over his closed laptop in cool, quiet colours.'), ('b-waking', 'Waking', s.sb, 'Mr Ballu opens one eye, yawns and stretches both arms.'),
 ('c-streak-13-weeks', '13-week streak', s.sc, 'Mr Ballu at his laptop with gold drawstrings and a gold bh badge.'), ('d-streak-52-weeks', '52-week streak', s.sd, 'Mr Ballu in a richer red hoodie with gold details and a warm glow.'),
 ('e-milestone', 'Milestone', s.se, 'Mr Ballu jumps for joy with small red ink marks around him.')]

def svg(vb, title, desc, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc>{body}</svg>\n'
def card(body, k=''): return f'<defs><clipPath id="card"><rect width="640" height="400" rx="22"/></clipPath></defs><g{k} clip-path="url(#card)">{body}</g>'
def save(path, text, top=60_000):
    assert len(text) < top and not re.search(r'<script|<image|<text|href=', text), (path, len(text))
    p = OUT/path; p.parent.mkdir(exist_ok=True); p.write_text(text)
def moving(k, scene):
    """The scene with its joints on. Returns the drawing and its own CSS."""
    parts.MOVE = True; parts.EXTRA[:] = []
    try: body = scene()
    finally: parts.MOVE = False
    return card(body, f' class="{k}"'), motion.css(k)+''.join(parts.EXTRA)
def bbox(body):
    png = subprocess.run(['rsvg-convert', '-w', '600'], input=svg('-600 -600 2400 2400', '', '', body).encode(), capture_output=True, check=True).stdout
    w, h, x, y = map(int, re.split(r'[x+]', subprocess.run(['magick', '-', '-format', '%@', 'info:'], input=png, capture_output=True, check=True).stdout.decode()))
    return x*4-624, y*4-624, w*4+48, h*4+48

def main():
    for f, name, scene, bear, col, hd, desc in PHASES:
        save(f'phases/{f}.svg', svg('0 0 640 400', f'Mr Ballu, {name}', desc, card(scene())))
        k = scene.__name__; body, css = moving(k, scene); save(f'animated/{f}.svg', svg('0 0 640 400', f'Mr Ballu, {name}', desc, f'<style>{motion.BASE}{css}</style>{body}'), 80_000)
        body = bear(); x, y, w, h = bbox(body)
        save(f'bears/{f}.svg', svg(f'{x} {y} {w} {h}', f'Mr Ballu, {name}', f'Mr Ballu alone, {name} phase, transparent background.', s.RIM.format(6)+f'<g filter="url(#rim)">{body}</g>'))
        face = parts.G(parts.collar()+parts.head(**hd), 32-605*.104, 32-262*.104, .104)
        save(f'icons/{f}.svg', svg('0 0 64 64', f'Mr Ballu, {name}', f'Head icon for the {name} phase.', f'<defs><clipPath id="c"><rect width="64" height="64" rx="14"/></clipPath></defs><g clip-path="url(#c)"><path fill="{col}" d="M0 0H64V64H0Z"/>{face}</g>'))
    for f, name, scene, desc in STATES:
        save(f'states/{f}.svg', svg('0 0 640 400', f'Mr Ballu, {name}', desc, card(scene())))
        k = scene.__name__; body, css = moving(k, scene); save(f'animated/{f}.svg', svg('0 0 640 400', f'Mr Ballu, {name}', desc, f'<style>{motion.BASE}{css}</style>{body}'), 80_000)
    import card as cards, datetime as dt
    (OUT/'example.svg').write_text(cards.card('your-name', {dt.date(2026, 6, 1): 700, dt.date(2026, 6, 2): 140}, dt.date(2026, 6, 12)))

if __name__ == '__main__': main()
