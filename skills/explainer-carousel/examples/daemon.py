"""Why your computer is full of daemons (Tech).
Source: Learn-and-Reflect research/tech/os-word-origins.md. Every fact on screen comes from that note.
Render: python3 ../explainer_carousel.py daemon.py
"""
from explainer_carousel import *

META = {
    'series': 'TECH WORDS, DECODED',
    'output': 'out/daemon',
}

def big(d, t, lines, y0=520, size=150, step=160):
    for i, (ln, col) in enumerate(lines):
        rise(d, t, 0.2 + i * 0.25, (X0, y0 + i * step), ln, fit(D, ln, X1 - X0, size), col)

def s_cover(d, t):
    label(d, t, 'THE WORD BEHIND SCHEDULED TASKS')
    big(d, t, [('YOUR COMPUTER', INK), ('IS FULL OF', INK), ('DAEMONS.', ACC)])
    para(d, t, 1.2, X0, 1040, 'And that’s a good thing. Here’s where the word comes from.', S(46, 800), INK, X1 - X0, 60)
    rise(d, t, 1.8, (X0, 1210), 'SAY IT: “DEE-mun” or “DAY-mun”', M(30, 800), DIM, dist=10)

def s_what(d, t):
    label(d, t, '01 / WHAT A DAEMON IS'); title(d, t, 'A HELPER IN THE BACKGROUND')
    para(d, t, 0.5, X0, 640, 'A program that runs on its own, without anyone asking it to.', S(42, 700), INK, X1 - X0, 56)
    # foreground vs background
    a = prog(t, 0.9)
    box(d, (X0, 800, X1, 900), a, fill=(238, 238, 252), outline=ACC)
    T(d, (X0 + 28, 850), 'YOU', M(26, 800), ACC, a, 'lm'); T(d, (X0 + 140, 850), 'the app you’re using', S(34, 600), INK, a, 'lm')
    T(d, (X0, 950), 'MEANWHILE, BEHIND IT:', M(24, 800), DIM, a)
    for i, (k, v) in enumerate([('cron', 'runs tasks on a schedule'), ('sshd', 'waits for remote logins'), ('syslogd', 'keeps the system’s log')]):
        y = 1000 + i * 108; box(d, (X0, y, X1, y + 90), a)
        T(d, (X0 + 28, y + 45), k, M(32, 800), ACC2, a, 'lm'); T(d, (X0 + 230, y + 45), v, S(32, 600), INK, a, 'lm')
    T(d, (X0, 1336), 'The “d” at the end of a name often means daemon.', S(28, 600), DIM, a)

def s_maxwell(d, t):
    label(d, t, '02 / IT STARTS IN PHYSICS'); title(d, t, 'MAXWELL’S DEMON')
    para(d, t, 0.5, X0, 640, 'A 19th-century thought experiment: an imaginary helper sorts fast and slow molecules between two rooms.', S(38, 700), INK, X1 - X0, 52)
    a = prog(t, 1.0); y0, y1 = 850, 1230; mid = (X0 + X1) / 2
    box(d, (X0, y0, mid - 30, y1), a, fill=(255, 255, 255), outline=LINE); box(d, (mid + 30, y0, X1, y1), a, fill=(255, 255, 255), outline=LINE)
    import random as _r
    rnd = _r.Random(3)
    for side, col in [(0, (70, 120, 220)), (1, ACC2)]:
        xa, xb = (X0 + 30, mid - 60) if side == 0 else (mid + 60, X1 - 30)
        for _ in range(11):
            x = rnd.uniform(xa, xb); y = rnd.uniform(y0 + 30, y1 - 30)
            if a > 0: d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=C(col, a))
    node(d, mid, (y0 + y1) / 2, 34, 'D', ACC, a, fill=ACC, f=D(40))
    T(d, ((X0 + mid - 30) / 2, y1 + 40), 'SLOW', M(26, 800), (70, 120, 220), a, 'mm')
    T(d, ((mid + 30 + X1) / 2, y1 + 40), 'FAST', M(26, 800), ACC2, a, 'mm')
    T(d, (mid, y1 + 90), 'It never stops working, and nobody sees it.', S(30, 600), DIM, a, 'mm')

def s_mit(d, t):
    label(d, t, '03 / MIT, 1963'); title(d, t, 'A PHYSICIST NAMES IT')
    para(d, t, 0.5, X0, 640, 'Fernando Corbató’s team at MIT’s Project MAC needed a name for programs that quietly do work in the background.', S(40, 700), INK, X1 - X0, 54)
    a = prog(t, 1.0)
    box(d, (X0, 900, X1, 1180), a, fill=(238, 238, 252), outline=ACC)
    T(d, (X0 + 36, 950), 'THEIR PICK', M(26, 800), ACC, a)
    para(d, t, 1.2, X0 + 36, 1000, 'Maxwell’s tireless background helper. They called theirs “daemons”.', S(42, 800), INK, X1 - X0 - 72, 56)
    T(d, (X0, 1250), 'Corbató had trained as a physicist.', S(32, 600), DIM, a)

def s_evil(d, t):
    label(d, t, '04 / MYTH VS FACT'); title(d, t, 'NOT EVIL. NOT AN ACRONYM.')
    rows = [('MYTH', 'Daemons are something sinister.', 'FACT', '“Daemon” is an older spelling of demon, from the Greek daimon: a guiding spirit, neither good nor bad.'),
            ('MYTH', 'It stands for “Disk And Execution MONitor”.', 'FACT', 'That came later. Corbató said the acronym was new to him.')]
    y = 640
    for i, (m, mt, f, ft) in enumerate(rows):
        a = prog(t, 0.6 + i * 0.5)
        box(d, (X0, y, X1, y + 96), a, fill=(255, 238, 238), outline=RED)
        T(d, (X0 + 24, y + 48), m, M(24, 800), RED, a, 'lm'); T(d, (X0 + 140, y + 48), mt, fit(lambda z: S(z, 600), mt, X1 - X0 - 170, 32), INK, a, 'lm')
        y += 112; ls = wrap(ft, S(32, 600), X1 - X0 - 170); hh = 40 + len(ls) * 42
        box(d, (X0, y, X1, y + hh), a, fill=(232, 247, 240), outline=GOOD)
        T(d, (X0 + 24, y + 38), f, M(24, 800), GOOD, a, 'lm')
        for k, ln in enumerate(ls): T(d, (X0 + 140, y + 20 + k * 42), ln, S(32, 600), INK, a)
        y += hh + 40

def s_close(d, t):
    label(d, t, '05 / WHY I LOOKED IT UP'); title(d, t, 'MY AI SYSTEM RUNS ON THEM')
    para(d, t, 0.5, X0, 640, 'My own AI system has daemons too: a scheduled task scans the news for new deals every weekday.', S(40, 700), INK, X1 - X0, 54)
    para(d, t, 1.0, X0, 860, 'I assumed they’d just be called scheduled tasks. The real name has a much better story.', S(40, 700), INK, X1 - X0, 54)
    a = prog(t, 1.4)
    box(d, (X0, 1110, X1, 1300), a, fill=ACC, outline=ACC)
    T(d, ((X0 + X1) / 2, 1170), 'SAVE THIS FOR YOUR NEXT TECH MEETING', fit(lambda z: M(z, 800), 'SAVE THIS FOR YOUR NEXT TECH MEETING', X1 - X0 - 60, 30), WHITE, a, 'mm')
    T(d, ((X0 + X1) / 2, 1240), 'Follow for more tech words, decoded', S(34, 700), WHITE, a, 'mm')

SLIDES = [s_cover, s_what, s_maxwell, s_mit, s_evil, s_close]
