# Mr Ballu grows with your GitHub activity

All your contributions since you joined GitHub are counted, so a quiet year does not make the bear smaller. A phase starts at the number shown.

| Phase | Contributions | Size compared with | Pose | What changes |
|---|---|---|---|---|
| 1 Newborn | 0 | a tea cup | curled up in a hoodie hood, paws on the rim | very big head and eyes, round ears |
| 2 Cub | 10 | a keyboard | sitting, toes to the front | first hoodie, far too big |
| 3 Explorer | 50 | a laptop | crawling over the keys, one key pressed | can move, longer arms |
| 4 Learner | 200 | a big study desk | on a high stool with a small laptop, feet in the air | hoodie starts to fit, still a round child face |
| 5 Hacker | 600 | an office chair | cross-legged with a laptop | adult face, full fur |
| 6 Builder | 1,500 | a door | standing, holding the bh flag | stands up, stronger legs |
| 7 Big Ballu | 4,000 | houses and a small person | waving | broader body, shaggier fur |
| 8 Giant | 10,000 | a hill town and its river | leaning over the hills, paws on the ridge | wide shoulders |
| 9 Mountain | 25,000 | snow peaks and a helicopter | arms around two peaks, clouds at the waist | wider again, long fur |
| 10 Legend | 50,000 | the Earth | sitting on the Earth among the stars | shaggiest fur, cream outline |

On the card he hops, winks, tilts his head and wiggles his ears. Some phases have their own trick: the Hacker stops typing to wave, Big Ballu and the small person wave to each other, and the Giant plays peekaboo behind the hill. A speech bubble shows a short line that fits the phase or the state. The line changes once a week, on Sunday.

## States

The pictures in `states/` show them on the phase 5 bear. On your own card they are drawn on your own phase.

| State | When | What changes |
|---|---|---|
| a Resting | 14 quiet days | eyes closed, laptop closed, cooler colours |
| b Waking | first commit after a rest | one eye open, yawning, arms stretched |
| c Streak 13 weeks | 13 weeks in a row | gold drawstrings and gold bh badge |
| d Streak 52 weeks | 52 weeks in a row | gold details, richer red, warm glow |
| e Milestone | the 7 days after a new phase, or after every 1,000 contributions | small red ink marks and happy eyes; the phase 5 bear jumps |

## Use a state on another phase

Every bear in `src/bears.py` takes the same settings: `pal` (`PAL`, `COOL`, `GOLD`, `WARM`), `eyes` and `mouth`. For example, `b_giant(GOLD)` is the giant with a 13-week streak. In the SVG files, the groups `head`, `face`, `badge` and `drawstrings` have their own ids.

`python3 src/build.py` writes all SVG files again. `python3 src/overview.py` does that and also writes `overview.html`.

## Still and moving files

`phases/` and `states/` hold the still pictures. `animated/` holds the moving ones with the same file names. Each moving file starts on the still picture, repeats without a jump, and stays still for people who ask their device for less motion. The motion rules are in `src/motion.py`.
