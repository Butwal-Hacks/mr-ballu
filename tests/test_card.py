import datetime as dt, pathlib, sys, unittest
import xml.etree.ElementTree as ET
from unittest import mock
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'src'))
import card

T = dt.date(2026, 6, 17)                                    # a Wednesday
ago = lambda n: T-dt.timedelta(days=n)
def weekly(n, first=0): return {ago(7*i): 1 for i in range(first, first+n)}

class Counting(unittest.TestCase):
    def test_phase_borders(self):
        for i, (need, _) in enumerate(card.PHASES):
            self.assertEqual(card.phase(need), i+1)
            if need: self.assertEqual(card.phase(need-1), i)
    def test_streak(self):
        self.assertEqual(card.look(weekly(12), T)[1:], (0, 12))
        self.assertEqual(card.look(weekly(13), T)[1:], (13, 13))
        self.assertEqual(card.look(weekly(51), T)[1:], (13, 51))
        self.assertEqual(card.look(weekly(52), T)[1:], (52, 52))
        self.assertEqual(card.weeks_in_a_row(weekly(13, 1), T), 13)     # nothing yet this week
        self.assertEqual(card.weeks_in_a_row(weekly(13, 2), T), 0)
    def test_weeks_start_on_sunday(self):
        self.assertEqual(card.weeks_in_a_row({dt.date(2026, 6, 14): 1, dt.date(2026, 6, 13): 1}, T), 2)
    def test_rest_and_wake(self):
        old = {ago(200): 5, ago(199): 5}
        self.assertEqual(card.look({**old, ago(14): 1, ago(15): 1}, T)[0], '')
        self.assertEqual(card.look({**old, ago(15): 1, ago(16): 1}, T)[0], 'rest')
        self.assertEqual(card.look({**old, T: 1}, T)[0], 'wake')
        self.assertEqual(card.look({**old, T: 1, ago(1): 1}, T)[0], '')
    def test_milestone_lasts_seven_days(self):
        self.assertEqual(card.look({ago(12): 990, ago(7): 1, ago(6): 9}, T)[0], 'joy')
        self.assertEqual(card.look({ago(12): 990, ago(8): 1, ago(7): 9}, T)[0], '')
    def test_no_contributions(self):
        self.assertEqual(card.look({}, T), ('', 0, 0)); self.assertEqual(card.look({T: 0}, T), ('', 0, 0))

class Drawing(unittest.TestCase):
    def test_every_phase_with_every_look(self):
        for need, name in card.PHASES:
            for looks in (('', 0, 0), ('rest', 0, 0), ('wake', 0, 1), ('joy', 0, 2), ('', 13, 13), ('joy', 52, 60)):
                with mock.patch.object(card, 'look', lambda *a: looks):
                    svg = card.card('someone', {T: need}, T)
                ET.fromstring(svg); self.assertIn(name, svg); self.assertLess(len(svg), 100_000)
                self.assertNotRegex(svg, r'<script|<image|<foreignObject|href=|@import|url\((?!#)')
    def test_line_changes_once_a_week(self):
        week = [dt.date(2026, 6, 14)+dt.timedelta(days=i) for i in range(8)]      # Sunday to Sunday
        for key in (5, 10): self.assertEqual([len({card.says(key, '', d) for d in week[:7]}), card.says(key, '', week[6]) == card.says(key, '', week[7])], [1, False])
        self.assertIn('Zzz', card.says(7, 'rest', T))
    def test_same_input_same_card(self):
        self.assertEqual(card.card('a', {T: 700}, T), card.card('a', {T: 700}, T))
    def test_escaping(self):
        bad = '"><script>alert(1)</script>&\''; svg = card.card(bad, {}, T); ET.fromstring(svg)
        self.assertNotIn('<script', svg)
    def test_bad_username_stops_before_any_request(self):
        for bad in ('a b', '$(id)', 'x"y', '../x', '-x'):
            with mock.patch.dict('os.environ', BALLU_USER=bad, GITHUB_TOKEN='x'), mock.patch('urllib.request.urlopen', side_effect=AssertionError):
                with self.assertRaises(card.Problem): card.main([])

class Saving(unittest.TestCase):
    def test_commits_only_when_changed(self):
        import base64
        old = dict(sha='1', content=base64.b64encode(b'same').decode())
        with mock.patch.object(card, 'call', return_value=old) as c:
            self.assertFalse(card.save('same', 'a/a', 't')); self.assertEqual(c.call_count, 1)
            self.assertTrue(card.save('new', 'a/a', 't')); self.assertEqual(c.call_args.args[2]['sha'], '1')
    def test_user_not_found(self):
        with mock.patch.object(card, 'call', return_value=dict(data=dict(user=None), errors=[dict(type='NOT_FOUND', message='x')])):
            with self.assertRaisesRegex(card.Problem, 'no user called'): card.graphql('t', 'q', login='nobody')

if __name__ == '__main__': unittest.main()
