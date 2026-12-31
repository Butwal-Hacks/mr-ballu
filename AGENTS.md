# Mr Ballu: steps for coding agents

Mr Ballu is a GitHub Action. It draws a bear that grows with a person's GitHub contributions and saves it as `mr-ballu.svg` in their profile repository.

## Install it in a profile repository

Your user is the person who asked you. `USER` below is their GitHub username. Ask for it if you are not sure; `gh api user --jq .login` shows who is logged in.

1. **Check the repository.** The profile repository is `USER/USER`, for example `octocat/octocat`. Run `gh repo view USER/USER`.
   - If it does not exist, ask your user if you may create it as a public repository with a README. Do not create it without a yes.
   - If it is private, tell your user that GitHub shows the profile README only from a public repository. Do not change this yourself.
2. **Get a copy.** Clone it, or pull the newest version if there is already a copy. Do not touch changes that are not yours.
3. **Add the workflow.** Create `.github/workflows/mr-ballu.yml` with exactly this. If the file is there already, compare it and change only what is wrong.

   ```yaml
   name: Mr Ballu
   on:
     schedule:
       - cron: "17 2 * * *"
     workflow_dispatch:
     push:
       paths: [".github/workflows/mr-ballu.yml"]
   permissions:
     contents: write
   jobs:
     ballu:
       runs-on: ubuntu-latest
       steps:
         - uses: Butwal-Hacks/mr-ballu@v1
   ```

4. **Add the picture.** Put this line in `README.md`. If the user did not say where, put it under the first heading, or at the top if there is none. Add only this line. Do not delete, move or rewrite anything else. If a line with `mr-ballu.svg` is there already, leave it.

   ```html
   <img src="mr-ballu.svg" width="640" alt="Mr Ballu, a bear that grows with my GitHub contributions">
   ```

5. **Ask before you push.** Show your user the output of `git diff` and the new file, and say that a daily job will save one picture in this repository. Push only after they say yes. Push to the default branch; the daily job works only from there.
6. **Run it.** The push starts the first run. Watch it with `gh run list --repo USER/USER --workflow mr-ballu.yml --limit 1` and `gh run watch RUN_ID --repo USER/USER --exit-status`. If no run started, use `gh workflow run mr-ballu.yml --repo USER/USER`.
7. **Check the picture.** `gh api repos/USER/USER/contents/mr-ballu.svg --jq .size` must print a number above 20000. Then open `https://github.com/USER` and see that the bear is there. If you cannot open a page, ask your user to look.
8. **Report.** Tell your user the phase from the run log and what you changed.

If a run fails, read it with `gh run view RUN_ID --repo USER/USER --log-failed`. The line that starts with `Mr Ballu` or `::error` says what to fix. Do not make a personal token or add more permissions: `contents: write` is enough. If Actions are turned off for the repository, ask your user to turn them on.

To count another person, add `with:` and `user: NAME` under the `uses:` line.

To remove it, delete the workflow file, `mr-ballu.svg` and the picture line. Ask before you push here too.

## Change this repository

- `action.yml` runs `src/card.py`. That file counts contributions, chooses the phase and the look, draws the card and saves it through the GitHub API.
- `src/parts.py` has the parts of the bear, `src/bears.py` the poses, `src/scenes.py` the scenes, `src/motion.py` the CSS motion.
- `src/build.py` writes the pictures in `phases`, `states`, `animated`, `bears` and `icons`, and `example.svg`. Change the drawing code and run it; do not edit the SVG files by hand. It needs `rsvg-convert` and `magick`. The action itself needs only Python.
- Run the tests with `python3 -m unittest discover tests`.
- Keep it free of dependencies. The same input must give the same picture, or every user gets a new commit every day.
- The card is shown as an image, so scripts, outside fonts, outside images and links do not work in it. Escape every value that goes into it.
- Never put `${{ inputs... }}` inside a `run:` line. Pass it through `env:`.
- When a phase or a rule changes, change `PHASES` in `src/card.py`, `README.md` and `PHASES.md` together.
- Mr Ballu is a black sloth bear in a red hoodie with a round "bh" badge. Do not design another bear, and do not add poses without a yes from Butwal Hacks.
- Do not push, tag or publish without a yes from the owner. `v1` must point to a tested commit, because every user runs it.
