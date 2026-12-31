# Mr Ballu

<img src="example.svg" width="640" alt="Example card: Mr Ballu as a Hacker, with a name, a count and a progress bar">

Mr Ballu is a bear for your GitHub profile. He starts as a newborn cub beside a tea cup. Every contribution you make helps him grow, until he sits on the Earth.

He counts all your contributions since you joined GitHub, so a quiet year does not make him smaller. He is free, he updates himself every day, and you do not need a password or a token.

## Set it up

It takes about two minutes. If you use a coding agent, you can [let it do this for you](#give-this-to-your-ai-agent).

**1. Open your profile repository.** It has the same name as your username. For example, `your-name/your-name`. If you do not have one, [make a new public repository](https://github.com/new) with that name and tick "Add a README file".

**2. Add one file.** Choose "Add file", then "Create new file". Name it exactly `.github/workflows/mr-ballu.yml`, paste this, and commit it:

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

Mr Ballu starts as soon as you commit the file. After about a minute there is a new file in your repository called `mr-ballu.svg`.

**3. Show the picture.** Open `README.md` in the same repository, choose the pencil to edit, and paste this line where you want the bear:

```html
<img src="mr-ballu.svg" width="640" alt="Mr Ballu, a bear that grows with my GitHub contributions">
```

Commit it and open your profile. That is all.

## Level sheet

| Phase | Picture | Name | Contributions needed | About as big as |
|---|---|---|---|---|
| 1 | <img src="animated/01-newborn.svg" width="200" alt="Mr Ballu, Newborn"> | Newborn | 0 | a tea cup |
| 2 | <img src="animated/02-cub.svg" width="200" alt="Mr Ballu, Cub"> | Cub | 10 | a keyboard |
| 3 | <img src="animated/03-explorer.svg" width="200" alt="Mr Ballu, Explorer"> | Explorer | 50 | a laptop |
| 4 | <img src="animated/04-learner.svg" width="200" alt="Mr Ballu, Learner"> | Learner | 200 | a study desk |
| 5 | <img src="animated/05-hacker.svg" width="200" alt="Mr Ballu, Hacker"> | Hacker | 600 | an office chair |
| 6 | <img src="animated/06-builder.svg" width="200" alt="Mr Ballu, Builder"> | Builder | 1,500 | a door |
| 7 | <img src="animated/07-big-ballu.svg" width="200" alt="Mr Ballu, Big Ballu"> | Big Ballu | 4,000 | a house |
| 8 | <img src="animated/08-giant.svg" width="200" alt="Mr Ballu, Giant"> | Giant | 10,000 | a whole town |
| 9 | <img src="animated/09-mountain.svg" width="200" alt="Mr Ballu, Mountain"> | Mountain | 25,000 | the Himalaya |
| 10 | <img src="animated/10-legend.svg" width="200" alt="Mr Ballu, Legend"> | Legend | 50,000 | the Earth |

## Special looks

These show what is happening now. The pictures show phase 5, but your bear keeps his own size.

| Picture | Look | When | What changes |
|---|---|---|---|
| <img src="animated/a-resting.svg" width="200" alt="Mr Ballu, Resting"> | Resting | 14 full days with no contribution | He sleeps and the colours turn cool. |
| <img src="animated/b-waking.svg" width="200" alt="Mr Ballu, Waking"> | Waking | Your first active day after a rest | One eye opens and he yawns. |
| <img src="animated/c-streak-13-weeks.svg" width="200" alt="Mr Ballu, 13-week streak"> | 13-week streak | At least one contribution every week for 13 weeks | Gold strings and a gold badge. |
| <img src="animated/d-streak-52-weeks.svg" width="200" alt="Mr Ballu, 52-week streak"> | 52-week streak | At least one contribution every week for 52 weeks | Gold, a richer red and a warm glow. |
| <img src="animated/e-milestone.svg" width="200" alt="Mr Ballu, Milestone"> | Milestone | For 7 days after a new phase, or after every 1,000 contributions | Happy eyes and red ink marks. |

He also says a short line in a speech bubble. He picks a new one every Sunday.

If you have asked your device for less motion, he stands still.

## Settings

You do not need to change anything. If you want to:

- **Another user.** Mr Ballu counts the owner of the repository. To count somebody else, change the last line of the workflow file to this:

  ```yaml
      - uses: Butwal-Hacks/mr-ballu@v1
        with:
          user: their-username
  ```

- **Size.** Change `width="640"` in the picture line.
- **Time.** `17 2 * * *` means 02:17 every day, in UTC. Change the numbers to choose another time.

## Common problems

- **The picture is broken.** The first run is not finished, or it failed. Open the "Actions" tab of your repository and look at the "Mr Ballu" run. A red run tells you what is wrong.
- **I want to update him now.** Open "Actions", choose "Mr Ballu", then "Run workflow".
- **The number is lower than I expected.** GitHub counts private work only if you allow it. Open your profile, choose "Contribution settings" above the green squares, and turn on "Private contributions".
- **The number went down.** This can happen if you delete a repository or hide private contributions. The bear follows the number GitHub gives.
- **I still see the old picture.** GitHub keeps a copy of pictures for a few minutes. Wait and load the page again.
- **He stopped updating after a long break.** GitHub pauses daily jobs when a public repository has no activity for 60 days. Open "Actions", choose "Mr Ballu", then "Enable workflow".
- **GitHub answered 403.** Check that your workflow file has the two lines `permissions:` and `contents: write`.

## Give this to your AI agent

Copy this and paste it to your coding agent:

```text
Add Mr Ballu to my GitHub profile. He is a bear that grows with my contributions.
Read https://github.com/Butwal-Hacks/mr-ballu/blob/main/AGENTS.md and follow the part
"Install it in a profile repository". Keep everything that is already in my README.
Show me the changes and ask me before you push.
```

## How it works

The action asks GitHub for your contribution calendar, draws one SVG picture, and saves it in your repository only if it changed. It uses the token GitHub gives to every workflow run, and it can only write to the repository it runs in. The code is plain Python with nothing to install.

To draw a card on your own computer, you need Python 3.9 or newer and a GitHub token in `GITHUB_TOKEN`:

```sh
BALLU_USER=your-name python3 src/card.py --out card.svg
```

## Licence

The code is free under the [MIT licence](LICENSE).

The Mr Ballu character, his pictures and his name belong to Butwal Hacks. You are free to use him on your own profile and in your own projects. You may not sell him or present him as the mascot of somebody else.

Mr Ballu is the mascot of Butwal Hacks, a youth-led nonprofit in Butwal, Nepal.
