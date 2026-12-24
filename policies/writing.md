# Writing and revising course text

These are notes on how to explain well: how to plan a chapter, build a section, and revise a chapter that is correct but hard to learn from. They grew out of rewriting two chapters of the physics course, and they will grow with the next ones.

[de-slop.md](de-slop.md) is about sentences and passages: what confuses, what pads, and how to repair it without changing the claims. [design.md](design.md) gives the order of teaching and the rules for figures. This page does not repeat them. It is advice, and [RULES.md](RULES.md) says what is compulsory.

## The fault to look for first

A first draft of a whole course is often **correct and too terse**. Each result is there, but the reason to want it, the step that makes it believable and the case worked with numbers are missing. The writer was saving space, and nothing on the page looks wrong.

You find this fault by asking what each paragraph *does* for the reader. In the first draft of the chapter on space and time, this was the whole introduction to the central fact of relativity:

> Why would moving make a clock run slow? Because of something found by experiment: light in empty space passes everyone at the same speed, c = 299,792,458 m/s, whether they run towards the lamp or away from it.

It is true and clear. But a newcomer has no reason to be surprised, no reason to believe it, and no idea why it should touch time. The rewrite spends a section on it. A smooth train shows that nobody can feel a steady speed. Walking inside the train shows that speeds add up. An experiment with very fast lamps shows that light does not follow that rule. Then comes the step that was missing: a speed is a distance divided by a time, so people who agree on the speed and disagree on the distance must also disagree on the time.

## Before you write

**Know the reader.** Take the background that the topic states, and the chapters before this one, and nothing else. Write down what this reader already believes about the subject, including what is wrong. The text has to meet those beliefs.

**Write the chapter as one question and one answer.** Then list the steps between them, each as a question that the step before raises. If two steps can swap places and nothing breaks, they are a list and not yet an argument.

**Find the hard step.** Most chapters have one or two places where readers get lost. Give them the most space, the best figure and a worked case. Easy parts can stay short.

**Collect the debts.** List what earlier chapters used on trust, with a promise such as "we will see why later". Paying such a debt makes a good opening for a section, because the reader already knows what the result is for. The program that counts muons, for example, borrows the rule that the stretch factor is energy divided by mass, and the same chapter pays it back once energy has been explained.

**Look up what readers get wrong.** For many subjects, somebody has studied it. Search for "student understanding of" or "misconceptions" with the topic. For example, [Scherr, Shaffer and Vokos](https://arxiv.org/abs/physics/0207109) found that students at all levels have serious difficulties with what "at the same time" means in relativity, even after they were taught it. [Passon, Zügge and Grebe-Ellis](https://arxiv.org/abs/1811.06230) collect the pitfalls of teaching particle physics.

## Building a section

This pattern works for most new ideas. Leave a step out only if you know why.

1. **The need.** What can the reader not explain yet? Start with the puzzle that the idea solves.
2. **The scene.** One concrete situation, with few parts, that the reader can picture.
3. **The guess.** Ask what will happen before you show it. In a [study of physics lectures](https://core.ac.uk/download/76218714.pdf), students who only watched a demonstration understood it hardly better than those who never saw it. Those who had to predict the outcome first understood more.
4. **The worked case.** Real numbers, chosen so that the arithmetic is easy. The light clock at 80% of the speed of light needs only a triangle with sides 3, 4 and 5.
5. **The general rule.** Now the formula says something that the reader has already seen happen.
6. **The meaning.** Say each symbol in words, read the formula aloud, and try the extremes. What happens at everyday sizes? What happens when a quantity gets very large?
7. **The objection.** What would a careful reader say against it? Answer that in the text.
8. **The use.** A card, a live figure or a problem in which the reader does it alone.

Worked cases matter most for beginners. As readers learn more, the benefit shrinks, and solving problems on their own starts to help more ([Kalyuga, 2007](https://doi.org/10.1007/s10648-007-9054-3)). So work the first case in full, and leave more to the reader in the later ones.

## Making it convincing

**Give the reason, not only the comparison.** "A pudding cannot throw back a bullet" sounds good and explains nothing. The reason is that an alpha particle can come close to all of a small lump of charge at once, but never to all of a charge that is spread out. An image may introduce a reason. It cannot replace one.

**Say how we know.** For each thing that nobody can see, tell what was done, what was expected and what came out. "A proton contains three quarks" is a fact to memorise. That electrons bounced hard off protons far more often than a soft proton allows is a reason to believe it.

**Let each thing arrive when it is needed.** Do not list the members of a family with their properties. Raise the problem that each one solves. A neutron turns into a proton, so something must carry away the negative charge: the electron. Some energy is still missing: the neutrino.

**Take the obvious wrong idea seriously.** Name it, say why it is tempting, and show where it fails. Many readers think that a moving clock only *looks* slow because its light arrives late. If the text never mentions this, they will keep the idea and fit everything else around it. Raise only errors that readers really make.

**Say where a comparison stops.** An accelerator is like a microscope, because finer detail takes more energy. It is unlike one, because no picture comes out.

**Compare numbers with something real.** When a model gives a number, put the measured one next to it. If the two do not mean quite the same thing, say so.

**Never let a sign, a factor or a symbol appear from nowhere.** If the formula has a minus sign, the reader should have met the reason for it before.

## Figures, programs and boxes in the text

- **Lead in and follow up.** Say before a figure what question it answers, and after it what the reader should have seen. The same holds for a table or the output of a program: explain each column, and walk through one row.
- **Use the numbers that a figure already prints.** If a picture shows counts or sizes that the text never mentions, they may be the worked case you are looking for.
- **Give a live figure a task.** "Make the ball larger until nothing comes back" teaches more than "try the sliders". Carry out each task yourself and read the numbers it shows. If the text says that two readings become equal, a slider with coarse steps may never get there. Then read the same sentence beside the printed twin. Paper has no sliders, and the twin may lack a part that the text names, so the point must also come across in the PDF.
- **Do not hide the key step in a box.** Boxes are for the general derivation. The argument itself, with its easy numbers, belongs in the main text. Check this above all for the most surprising claim of the chapter, and wherever the text states a theorem. If the main text says only that it is so, a reader who skips the box has to take it on trust.
- **Check the old captions too.** They age when the text around them changes, and some were wrong from the start.

## Revising a chapter

1. **Read the whole chapter**, the end of the one before and the start of the one after. Do not change anything yet.
2. **Look at its history.** `git log -p` on the source shows which sentences a person has edited by hand. Keep them, or keep what the edit was after.
3. **Write the critique first**, one row for each paragraph:

   | Old passage | What is wrong for a newcomer | What it needs |
   |---|---|---|
   | "In 1909 Hans Geiger..." | Three names and a new particle before any question | Open with the question and the method |
   | "The pudding atom never turns..." | "One in 62,000" has no origin, and is not compared with the experiment | Explain the count as an area, and add the measured value |

   Say what the *reader* lacks. "Too short" is not a critique. "Never says why the target must be heavy" is one. If a paragraph works, write that and leave it alone.
4. **Repair the order before the sentences.** Many faults are in the outline: the question comes last, or a formula comes before the thing it describes.
5. **Rewrite paragraph by paragraph**, against the critique. More space is fine if each new sentence answers something on your list. A longer chapter is not the goal.
6. **Trace every new claim** (FACT-1). A richer explanation brings in new facts, and each needs a program, a derivation or a source that you have opened. This is where a longer text most easily goes wrong. Test each old "because" with numbers too, since both facts can be right and the link between them wrong. One chapter said that Jupiter's moons are hidden because the eye cannot separate things closer than one arcminute. But the moons stand up to about 10 arcminutes from the planet, and what hides them is its glare. Old claims that you did not check again go under "Not checked".
7. **Update what hangs on the text**: cards, problems, captions, credits, the counts in the catalogue, links from other chapters, and the lead into the next chapter.
8. **Read it once more as the newcomer**, from the top, in the built page. Then cut (see [de-slop.md](de-slop.md#cut-the-padding)).

A chapter is one pull request. Put the critique in its description, because it tells the reviewer what to look for. Say also that no newcomer or expert has read it yet, if that is so. For a single passage, follow [de-slop.md](de-slop.md#how-to-repair-a-passage) instead.

Two complete examples, each with its critique: [space, time and energy](https://github.com/adamcatto/open-school/pull/63) and [what everything is made of](https://github.com/adamcatto/open-school/pull/64).

## Before you call it done

- Can you say in one sentence what question the chapter answers, and does its first paragraph say it?
- Does each section begin because the one before made it necessary?
- Has every important formula been used on easy numbers before or right after it appears?
- For each thing that nobody can see, does the text say how we know?
- Is the most tempting wrong idea named and answered?
- Could a reader who skips every box still follow the argument?
- Which paragraph would you cut if you had to? Does the chapter lose anything without it?
- Where will a newcomer stop? If you can, ask one, and watch.

## Adding to these notes

When a rewrite or a reader teaches you something that is not here, add it with the passage that taught you. Merge it with an existing point if you can. Remove advice that did not help.
