"""The tool behind GitHub is named after a British insult (Tech).
Source: Learn-and-Reflect research/tech/os-word-origins.md. Every fact on screen comes from that note.
Render: python3 ../explainer_carousel.py git.py
"""
from explainer_carousel import *

META = {
    'series': 'TECH WORDS, DECODED',
    'output': 'out/git',
}

def s_cover(d, t):
    label(d, t, 'THE WORD BEHIND GITHUB')
    for i, (ln, col) in enumerate([('THE TOOL BEHIND', INK), ('GITHUB IS NAMED', INK), ('AFTER AN', INK), ('INSULT.', ACC2)]):
        rise(d, t, 0.2 + i * 0.25, (X0, 500 + i * 138), ln, fit(D, ln, X1 - X0, 128), col)
    para(d, t, 1.4, X0, 1130, 'A British one. And the person who picked it was talking about himself.', S(44, 800), INK, X1 - X0, 58)

def s_what(d, t):
    label(d, t, '01 / GIT VS GITHUB'); title(d, t, 'TWO DIFFERENT THINGS')
    a = prog(t, 0.6)
    for i, (k, v, col) in enumerate([('GIT', 'The tool that keeps track of every change to a project’s files.', ACC),
                                     ('GITHUB', 'A website built around Git, where projects are stored and shared.', ACC2)]):
        y = 650 + i * 285; ls = wrap(v, S(38, 600), X1 - X0 - 80)
        box(d, (X0, y, X1, y + 130 + len(ls) * 50), a, fill=(255, 255, 255), outline=col)
        T(d, (X0 + 40, y + 24), k, D(56), col, a)
        for j, ln in enumerate(ls): T(d, (X0 + 40, y + 112 + j * 50), ln, S(38, 600), INK, a)
    T(d, (X0, 1260), 'Same word in both. So where does “git” come from?', S(32, 600), DIM, a)

def s_2005(d, t):
    label(d, t, '02 / APRIL 2005'); title(d, t, 'BUILT IN A HURRY')
    para(d, t, 0.5, X0, 640, 'The Linux project lost free use of the tool it had been using to manage its code.', S(40, 700), INK, X1 - X0, 54)
    a = prog(t, 1.0)
    # timeline
    y = 940
    arrow(d, X0, y, X1, y, LINE, a, w=5, head=16)
    for i, (x, top, bot, col) in enumerate([(X0 + 190, 'BEFORE', 'old tool, no longer free', DIM), (X1 - 220, 'APRIL 2005', 'Linus Torvalds starts writing his own', ACC)]):
        node(d, x, y, 18, '', col, a, fill=col)
        T(d, (x, y - 50), top, M(26, 800), col, a, 'mm')
        for j, ln in enumerate(wrap(bot, S(30, 600), 300)): T(d, (x, y + 50 + j * 38), ln, S(30, 600), INK, a, 'mm')
    para(d, t, 1.4, X0, 1170, 'He’s the creator of Linux. He needed a new tool, fast, so he wrote one.', S(36, 700), INK, X1 - X0, 48)

def s_word(d, t):
    label(d, t, '03 / THE WORD'); title(d, t, 'WHAT “GIT” MEANS')
    a = prog(t, 0.6)
    box(d, (X0, 640, X1, 1060), a, fill=(255, 245, 236), outline=ACC2)
    T(d, (X0 + 40, 670), 'git', D(110), ACC2, a)
    T(d, (X0 + 40, 860), 'BRITISH SLANG, NOUN', M(26, 800), DIM, a)
    para(d, t, 0.8, X0 + 40, 910, 'A silly or unpleasant person. A mild insult.', S(40, 700), INK, X1 - X0 - 80, 52)
    para(d, t, 1.2, X0, 1130, 'So why would anyone name a tool that?', S(40, 800), INK, X1 - X0, 54)

def s_joke(d, t):
    label(d, t, '04 / THE JOKE'); title(d, t, 'HE NAMED IT AFTER HIMSELF')
    para(d, t, 0.5, X0, 640, 'Torvalds joked that he names all his projects after himself.', S(42, 700), INK, X1 - X0, 56)
    a = prog(t, 1.0)
    box(d, (X0, 840, X1, 1120), a, fill=(238, 238, 252), outline=ACC)
    T(d, ((X0 + X1) / 2, 930), '“FIRST LINUX,', fit(D, '“FIRST LINUX,', X1 - X0 - 80, 96), INK, a, 'mm')
    T(d, ((X0 + X1) / 2, 1040), 'NOW GIT.”', fit(D, 'NOW GIT.”', X1 - X0 - 80, 96), ACC, a, 'mm')
    para(d, t, 1.4, X0, 1180, 'He was joking about himself. The name stuck.', S(36, 700), INK, X1 - X0, 48)

def s_close(d, t):
    label(d, t, '05 / WHY I LOOKED IT UP'); title(d, t, 'MY AI SYSTEM LIVES IN GIT')
    para(d, t, 0.5, X0, 640, 'Every skill, note and finished video in my AI system is saved in Git, on GitHub.', S(40, 700), INK, X1 - X0, 54)
    para(d, t, 1.0, X0, 820, 'Turns out the name of the tool holding it all together is a joke.', S(40, 700), INK, X1 - X0, 54)
    a = prog(t, 1.4)
    box(d, (X0, 1110, X1, 1300), a, fill=ACC, outline=ACC)
    T(d, ((X0 + X1) / 2, 1170), 'SEND THIS TO SOMEONE WHO CODES', fit(lambda z: M(z, 800), 'SEND THIS TO SOMEONE WHO CODES', X1 - X0 - 60, 30), WHITE, a, 'mm')
    T(d, ((X0 + X1) / 2, 1240), 'Follow for more tech words, decoded', S(34, 700), WHITE, a, 'mm')

SLIDES = [s_cover, s_what, s_2005, s_word, s_joke, s_close]
