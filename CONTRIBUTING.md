# Contributing

Useful contributions, smallest first: report a mistake, fix one, [de-slop](policies/de-slop.md) a confusing or padded passage, add a problem or a figure, review a topic you know well, write a new topic.

You do not need permission to fix something. For a new topic or a change to the rules, open an issue first, so that nobody writes the same thing twice.

## Make a change in the web app

Open <https://open-school-1.onrender.com>, also on a phone, go to a chapter and press **Edit**. There is nothing to install. Your changes stay in your browser until you open **Your changes**, sign in with GitHub and press **Contribute**, which opens the pull request for you. [How it works](generated-materials/_viewer/README.md#let-readers-contribute).

To change a program, or to rebuild the course and run the checks yourself, use the web app on your own computer. After the setup below, run `python3 generated-materials/_viewer`. There **Edit** saves to `src/`. [How it works](generated-materials/_viewer/README.md#edit-a-course).

## Set up once

You need this only to work on your own computer.

```bash
git clone https://github.com/adamcatto/open-school
cd open-school
git config core.hooksPath policies/hooks
```

The last line makes git run the fast checks before each commit. They need Python 3.11 or later and nothing else. To rebuild a topic you also need the tools listed in [the kit](generated-materials/_kit/README.md#requirements).

## Make a change by hand

1. Create a branch named after the change, such as `astronomy/add-pulsar-chapter` (GIT-3).
2. Edit the source, in `src/`. Never edit `web/`, the PDF or the flashcards: they are built.
3. Rebuild: `python generated-materials/_kit/build.py <subject>/<topic>`
4. Look at what you changed, on a narrow screen, in dark mode and in the PDF (LEARN-5).
5. Check: `python3 policies/check.py`
6. Open a pull request and fill in the form, with screenshots of what you changed (GIT-4). They are optional if you only edited existing text, without AI, or only changed `.github/`.

Commit the sources only, and leave out what the build made. Two pull requests that both contain a rebuilt course always conflict. The action [Rebuild courses](.github/workflows/rebuild.yml) builds the course in your pull request, to prove that it works, and builds it again and commits the result after the merge. So you can also contribute if you cannot run the build. The checks then warn that the pages are older than the text (BUILD-1) and that the counts in the catalogue are behind (REPO-7). Neither warning needs anything from you.

## Licence of what you contribute

By opening a pull request you agree to share your text and figures under [CC BY 4.0](LICENSE) and your code under [MIT](LICENSE-CODE), and you confirm that you have the right to do so. You keep your copyright. Do not contribute anything you may not share this way (FACT-4).

## What reviewers look for

- **Is it true?** Every number has a source ([content.md](policies/content.md)).
- **Does it teach?** Meaning comes before method ([design.md](policies/design.md)), and each step has a reason ([writing.md](policies/writing.md)).
- **Can a newcomer follow it?** The idea comes first, nothing is skipped and nothing is padded ([de-slop.md](policies/de-slop.md)).
- **Can you defend it?** You answer for all of it, also for what a tool wrote ([agents.md](policies/agents.md)).

How review works is in [review.md](policies/review.md). The complete list of rules is in [RULES.md](policies/RULES.md).

## With each other

Be kind and specific. Criticise the text, not the writer. Assume that a confusing sentence is the sentence's fault. Beginners' questions are evidence about the material, so thank people for them. Harassment and insults are removed, and so are people who persist. To report a problem privately, contact the repository owner through GitHub.
