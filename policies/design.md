# Design

A topic should take a motivated beginner to working expertise. These guidelines say how, and [RULES.md](RULES.md) says which of them are compulsory.

## Teaching

**Go in this order** (LEARN-2): a question worth asking, the idea in plain words, a picture, the formula, a program, a problem. Each step should make the next one feel obvious. The question is the one that the chapter answers, so that the reader knows from the first paragraph what it is about (LEARN-6).

**One new idea at a time.** If a paragraph needs two new terms, split it. If a chapter needs an "advanced" box in every section, it is two chapters.

**Put derivations in boxes.** The main text must make sense to someone who skips them. The boxes must satisfy someone who does not.

**Make the reader work.** Place a few recall cards right after the idea they test, at least twice in a chapter (TOPIC-4). End with problems, each with a full solution (TOPIC-3). A good card asks for one thing and has one right answer. A good problem changes something in the text and asks what happens.

**Use real data at least once.** Being able to reproduce a famous result convinces more than any explanation.

**End beyond the textbook.** The last chapters should reach questions that are open today.

## Words

- Short sentences and common words. Say "use", not "utilise".
- Speak to the reader as "you".
- Keep one name for one thing.
- No "clearly", "simply" or "it is easy to see". If it were, you would not need to say so.
- Give sizes a feeling: not only 40 µas, but "an orange on the Moon".

## Figures

- A figure answers one question (LEARN-3). Write the question down before you draw.
- The caption says what to notice (TOPIC-5). Someone who reads only the captions should get the outline of the argument.
- Label lines and parts directly instead of using a legend.
- Colour supports a label and never replaces it (LEARN-4). Keep a colour's meaning through the whole topic.
- Name the axes and their units. Start bars at zero. Never use two vertical scales in one plot.
- Take fonts and colours from `_kit/plots.py`, which also makes the dark version.

Live figures should start in an interesting state, answer to the first touch, and let the reader break things. Use at most six controls. Give each one a printed twin that shows two or more settings, because paper has no sliders.

## Pages

- **Offline and private** (WEB-1). No outside scripts, fonts or trackers.
- **For everyone** (WEB-2, WEB-4). Text alternatives, enough contrast, and everything reachable by keyboard.
- **On a phone.** The page works at 400 pixels wide. A wide figure may scroll sideways, the page may not.
- **Light and dark.** Check both.
- **On paper.** No heading at the foot of a page, no table or program cut at an awkward place.

Checks cannot see an ugly page. Look at it (LEARN-5).

## Changing the look

All topics share `_kit/`, so that a reader who knows one knows them all. Do not restyle a single topic. Propose the change for the kit, show it in light, dark and print, and rebuild every topic in the same pull request.
