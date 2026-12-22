# Review

Review protects readers, who cannot tell a fluent mistake from the truth.

## Order

1. **Machine.** The checks on GitHub are green. If they are not, stop here.
2. **Meaning.** Is it true, clear and needed? This is what you are for.
3. **Appearance.** Open the built page and the PDF.

Do not spend time on spacing or spelling that a check could find. If you keep finding the same mistake, propose a check for it.

## What to do with text you did not write

- Pick at least three numbers in each changed chapter and trace them (FACT-1). If one is wrong, check all of them.
- Open every new reference. Does it exist, and does it say this?
- Do one of the new problems without looking at the solution.
- Read the hardest paragraph aloud.
- For programs, change an input and see whether the output changes as the text predicts.

Look hardest where the prose is smoothest. Generated text is seldom clumsy and sometimes wrong, so its polish tells you nothing.

## Screenshots

Every pull request shows what it adds or changes (GIT-4), so that a reviewer knows what to expect before opening a file.

- **New or changed page, figure or layout**: the page on a wide screen, on a narrow one and in dark mode. For a change, show before and after.
- **New topic**: the cover, a typical chapter, a live figure and a page of the PDF.
- **Program, build or rule**: the output of the command, or the rendered document.

Say in the text alternative what the picture shows. Take the pictures from the version you push, and take them again if it changes. Use only pictures of this project, without names, mail or other private things from your screen.

On GitHub, drag the picture into the description. Do not commit it to the branch that will be merged, because it would stay in the history for good. An agent cannot drag, so it puts the pictures on a separate branch that is never merged, such as `viewer/screenshots`, and links to them by commit. Do not delete that branch, or the pictures disappear from the pull request.

The check sees only that there is a described picture. Whether it shows the change is for the reviewer to decide.

## Comments

Say what is wrong, quote the rule if there is one, and suggest a repair. Mark each comment as one of:

- **Must**: breaks a must rule, or is false.
- **Should**: better otherwise. The writer decides and says why.
- **Idea**: take it or leave it.

Ask when you do not understand. Your confusion is a finding.

## Merging

- A person other than the writer approves (REVIEW-1). While there is only one maintainer, that person reads the whole diff before merging their own work, and does it the next day if it is long.
- An agent's review is welcome as extra eyes. It never counts as the approval.
- Split a pull request that you cannot review in one sitting. A new topic is the exception: review it chapter by chapter.
- Changes to `policies/`, `.github/` and `_kit/` need a maintainer, whom GitHub asks through [`CODEOWNERS`](../.github/CODEOWNERS).

## When a published page is wrong

Correct it first and discuss later. Fix the source, rebuild, and name the mistake in the commit message. Then ask which check or review step could have caught it.

## Expert review

An expert who has read a whole topic may be listed in `reviewed_by` (REVIEW-2). Do it in a pull request that the expert opens or approves, and rebuild. After a substantial rewrite, remove the names until they have read it again.
