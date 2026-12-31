"""Draws the Mr Ballu card of one GitHub user and saves it in a repository.

In the action:    python3 src/card.py                      (saves mr-ballu.svg through the GitHub API)
On your computer: python3 src/card.py --out card.svg       (writes a file, changes nothing on GitHub)
Reads BALLU_USER, GITHUB_TOKEN and GITHUB_REPOSITORY. Needs only Python.
"""
import base64, datetime as dt, html, json, os, re, sys, time, urllib.error, urllib.request

FILE = 'mr-ballu.svg'
PHASES = [(0, 'Newborn'), (10, 'Cub'), (50, 'Explorer'), (200, 'Learner'), (600, 'Hacker'), (1500, 'Builder'), (4000, 'Big Ballu'), (10000, 'Giant'), (25000, 'Mountain'), (50000, 'Legend')]
REST_DAYS, PARTY_DAYS, STEP = 14, 7, 1000

# What he says. One line a week, so the picture is not saved again every day. Never about resting too much.
SAYS = {1: ('Hi! I am new here', 'Is that tea for me?', 'Peekaboo!'), 2: ('This hoodie has room', 'Which key is snacks?', 'I can sit! Look!'),
    3: ('What does this key do?', 'Boop!', 'I found a button'), 4: ('Teach me one more?', 'I drew a semicolon', 'My feet do not reach'),
    5: ('One more commit?', 'It works! But why?', 'Hi! Nice code'), 6: ('Let us build it!', 'I made a flag', 'Tall as a door now'),
    7: ('Hello down there!', 'Hi, small friend!', 'Is this my street?'), 8: ('Peekaboo, town!', 'I will be careful', 'Tiny houses! Cute!'),
    9: ('Best friends!', 'Snow tickles', 'Hi, helicopter!'), 10: ('Hello, Earth!', 'Nice view up here', 'I can see your house'),
    'rest': ('Zzz... 5 more minutes', 'Zzz... honey... zzz', 'Zzz... good rest'), 'wake': ('Good morning!', 'Oh! Hello again!', 'Yaaawn... hi!'), 'joy': ('We did it!', 'High five!', 'Look at us go!')}

class Problem(Exception):
    """Something the user can read and fix."""

# ---------- counting. days is {date: contributions}
def phase(total): return sum(total >= need for need, _ in PHASES)      # 1 to 10

def weeks_in_a_row(days, today):
    """Weeks run Sunday to Saturday, like the GitHub calendar. This week may still be empty."""
    active = {d.toordinal()//7 for d, c in days.items() if c}
    w = today.toordinal()//7
    if w not in active: w -= 1
    n = 0
    while w-n in active: n += 1
    return n

def look(days, today):
    """What the bear shows now: mood is rest, wake, joy or nothing; streak is 52, 13 or 0."""
    active = sorted(d for d, c in days.items() if c)
    weeks = weeks_in_a_row(days, today); streak = 52 if weeks >= 52 else 13 if weeks >= 13 else 0
    if not active: return '', 0, 0
    quiet = lambda a, b: (b-a).days-1                                   # full days between two dates
    if quiet(active[-1], today) >= REST_DAYS: return 'rest', streak, weeks
    if len(active) > 1 and quiet(active[-2], active[-1]) >= REST_DAYS: return 'wake', streak, weeks
    total = sum(days.values()); before = sum(c for d, c in days.items() if (today-d).days >= PARTY_DAYS)
    if phase(before) < phase(total) or before//STEP < total//STEP: return 'joy', streak, weeks
    return '', streak, weeks

def says(p, mood, today):
    lines = SAYS[mood or p]; return lines[today.toordinal()//7 % len(lines)]

# ---------- drawing
def card(user, days, today):
    import build, motion, parts, scenes
    total = sum(days.values()); p = phase(total); need, name = PHASES[p-1]
    mood, streak, weeks = look(days, today)
    pal = parts.COOL if mood == 'rest' else parts.WARM if streak == 52 else parts.GOLD if streak else parts.PAL
    drawn = {'rest': 'sa', 'wake': 'sb', 'joy': 'se'}.get(mood) or {52: 'sd', 13: 'sc'}.get(streak)
    if p == 5 and drawn:                                                # these pictures exist already
        scene = (lambda: scenes.se(pal)) if drawn == 'se' else getattr(scenes, drawn)
        body, css = build.moving(drawn, scene); classes = ''
    else:
        kw = dict(pal=pal)
        if mood == 'rest': kw.update(eyes=('closed', 'closed'), mouth='sleep')
        if mood == 'wake': kw.update(eyes=('half', 'closed'), mouth='yawn')
        if mood == 'joy': kw.update(eyes=('happy', 'happy'), mouth='open')
        x, y = scenes.HEADS[p-1]; extra = {'rest': scenes.sleep_marks, 'joy': scenes.joy_marks}.get(mood)
        fn = getattr(scenes, f's{p}')
        def scene(): return (fn(bear=scenes.b_crossed(**kw)) if p == 5 else fn(**kw))+(extra(x, y) if extra else '')
        scenes.GLOW = streak == 52
        try: body, css = build.moving(f's{p}', scene)
        finally: scenes.GLOW = False
        on = [mood]*bool(mood)+['gold']*bool(streak)+['glow']*(streak == 52)
        css += ''.join(motion.LOOKS[c] for c in on); classes = ' '.join(on)
    body += scenes.bubble(p, says(p, mood, today))
    e = lambda v: html.escape(str(v), quote=True); s = '' if total == 1 else 's'
    if p < len(PHASES):
        goal, following = PHASES[p]; part = (total-need)/(goal-need); left = f'{goal-total:,} more to {following}'
    else: part, left = 1, 'The biggest bear of all'
    count = f'{total:,} contribution{s}'+(f', {weeks} weeks in a row' if streak else '')
    size = min(27, round(330/(.62*max(1, len(user))), 1))               # long names get smaller letters
    text = lambda x, y, z, v, w=400, a='start', c='#111112': f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" text-anchor="{a}" fill="{c}">{e(v)}</text>'
    strip = ('<path d="M0 400H640V508H0Z" fill="#fff6e2"/><path d="M0 400H640" stroke="#111112" stroke-width="4"/><g font-family="system-ui,-apple-system,Segoe UI,Helvetica,Arial,sans-serif">'
        +text(24, 437, size, user, 700)+text(616, 437, 21, f'Phase {p}: {name}', 700, 'end', '#b30f15')+text(24, 490, 18, count)+text(616, 490, 18, left, a='end')+'</g>'
        f'<rect x="24" y="451" width="592" height="15" rx="7.5" fill="#fff" stroke="#111112" stroke-width="3"/>'+(f'<rect x="24" y="451" width="{max(15, 592*part):.0f}" height="15" rx="7.5" fill="#d7141a" stroke="#111112" stroke-width="3"/>' if part else ''))
    body = f'<g class="{classes}">{body}</g>'.replace('<rect width="640" height="400" rx="22"/>', '<rect width="640" height="508" rx="22"/>')
    body = f'<defs><clipPath id="whole"><rect width="640" height="508" rx="22"/></clipPath></defs><g clip-path="url(#whole)">{body}{strip}</g>'
    note = {'rest': ' He is resting.', 'wake': ' He is waking up.', 'joy': ' He is celebrating.'}.get(mood, '')
    return build.svg('0 0 640 508', f'Mr Ballu of {e(user)}', f'Phase {p} of 10, {name}. {e(count)}. {left}.{note}', f'<style>{motion.BASE}{css}</style>{body}')

# ---------- GitHub
def call(url, token, data=None, method=None):
    """One API call. Tries again when GitHub itself has a problem."""
    q = urllib.request.Request(url, json.dumps(data).encode() if data is not None else None, method=method, headers={
        'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json', 'Content-Type': 'application/json', 'User-Agent': 'mr-ballu'})
    for wait in (2, 6, None):
        try:
            with urllib.request.urlopen(q, timeout=40) as r: return json.load(r)
        except urllib.error.HTTPError as x:
            if x.code < 500 or wait is None: raise
        except (urllib.error.URLError, TimeoutError) as x:
            if wait is None: raise Problem(f'GitHub did not answer: {x}')
        time.sleep(wait)

def graphql(token, query, **variables):
    a = call(os.environ.get('GITHUB_GRAPHQL_URL') or 'https://api.github.com/graphql', token, dict(query=query, variables=variables))
    if any(x.get('type') == 'NOT_FOUND' for x in a.get('errors', [])):
        raise Problem(f'GitHub has no user called "{variables["login"]}". An organisation does not work. Set "user" in the workflow file to a personal account.')
    if a.get('errors') or not (a.get('data') or {}).get('user'): raise Problem(f'GitHub could not count the contributions: {(a.get("errors") or [{}])[0].get("message", "empty answer")}')
    return a['data']['user']

def contributions(user, token, now):
    made = graphql(token, 'query($login:String!){user(login:$login){login createdAt}}', login=user); days = {}
    for year in range(int(made['createdAt'][:4]), now.year+1):
        c = graphql(token, 'query($login:String!,$a:DateTime!,$b:DateTime!){user(login:$login){contributionsCollection(from:$a,to:$b){contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}',
            login=user, a=f'{year}-01-01T00:00:00Z', b=f'{year}-12-31T23:59:59Z')
        for w in c['contributionsCollection']['contributionCalendar']['weeks']:
            for d in w['contributionDays']: days[dt.date.fromisoformat(d['date'])] = d['contributionCount']
    return made['login'], days

def save(svg, repo, token):
    """Commit the card, but only when it is different."""
    url = f'{os.environ.get("GITHUB_API_URL") or "https://api.github.com"}/repos/{repo}/contents/{FILE}'; new = svg.encode(); body = {}
    try:
        old = call(url, token); body['sha'] = old['sha']
        if base64.b64decode(old.get('content', '')) == new: return False
    except urllib.error.HTTPError as x:
        if x.code != 404: raise
    call(url, token, dict(body, message='Update Mr Ballu', content=base64.b64encode(new).decode()), 'PUT')
    return True

def main(args):
    env = os.environ.get; repo = env('GITHUB_REPOSITORY', ''); token = env('GITHUB_TOKEN')
    user = (env('BALLU_USER') or repo.split('/')[0]).strip().lstrip('@')
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,99}', user): raise Problem('Set "user" in the workflow file to a GitHub username.')
    if not token: raise Problem('GITHUB_TOKEN is missing.')
    now = dt.datetime.now(dt.timezone.utc)
    user, days = contributions(user, token, now); svg = card(user, days, now.date())
    print(f'{user}: {sum(days.values()):,} contributions, phase {phase(sum(days.values()))}, look: {look(days, now.date())}')
    if args[:1] == ['--out']:
        with open(args[1], 'w', encoding='utf-8') as f: f.write(svg)
    elif not re.fullmatch(r'[\w.-]+/[\w.-]+', repo): raise Problem('GITHUB_REPOSITORY is missing. Use --out FILE on your own computer.')
    else: print(f'Saved {FILE}.' if save(svg, repo, token) else 'Nothing changed.')

if __name__ == '__main__':
    try: main(sys.argv[1:])
    except Problem as x: sys.exit(f'::error title=Mr Ballu::{x}')
    except urllib.error.HTTPError as x:
        hint = {401: 'The token was refused.', 403: 'Check that the workflow file has "permissions: contents: write". It can also be a rate limit; then try again in an hour.', 404: 'The repository was not found or the token may not write to it.', 409: 'Somebody changed the file at the same time. Run it again.', 422: 'The branch may be protected.'}.get(x.code, 'Try again later.')
        sys.exit(f'::error title=Mr Ballu::GitHub answered {x.code}. {hint} The old picture is still there.')
