"""Single-player vs multiplayer AI (AI). One slide per difference.
Source: Learn-and-Reflect research/ai/single-vs-multiplayer-agents.md. Every fact on screen comes from that note.
Render: python3 ../explainer_carousel.py multiplayer.py [--photo ... --scale 0.86 --alpha 150 --out out/multiplayer-sf]
"""
from explainer_carousel import *

META = {
    'series': 'AI, DECODED',
    'output': 'out/multiplayer',
}
SOLO = (70, 120, 220)   # single-player colour
TEAM = ACC              # multiplayer colour
ACADEMY = 'SOURCE: CLAUDE ACADEMY'
TAG = 'SOURCE: CLAUDE, “AGENT IDENTITY IN CLAUDE TAG”'

def person(d, cx, cy, s, col, a):
    if a <= 0: return
    d.ellipse((cx - 11 * s, cy - 30 * s, cx + 11 * s, cy - 8 * s), fill=C(col, a))
    d.rounded_rectangle((cx - 19 * s, cy - 2 * s, cx + 19 * s, cy + 26 * s), int(12 * s), fill=C(col, a))

def icon_solo(d, x, y, a, s=1.4): person(d, x, y, s, SOLO, a)
def icon_team(d, x, y, a, s=1.4):
    for dx in (-26, 26): person(d, x + dx * s, y + 4 * s, 0.8 * s, TEAM, a * 0.55)
    person(d, x, y, s, TEAM, a)

def compare(d, t, num, kicker, head, solo, team, src):
    label(d, t, f'{num:02d} / {kicker}'); title(d, t, head)
    f = S(44, 700); y = 650
    for i, (name, text, col, ic) in enumerate([('SINGLE-PLAYER', solo, SOLO, icon_solo), ('MULTIPLAYER', team, TEAM, icon_team)]):
        a = prog(t, 0.6 + i * 0.4); ls = wrap(text, f, X1 - X0 - 210); hh = max(230, 118 + len(ls) * 58)
        box(d, (X0, y, X1, y + hh), a, fill=(255, 255, 255), outline=col, width=5 if i else 4)
        ic(d, X0 + 82, y + 96, a)
        T(d, (X0 + 186, y + 34), name, M(30, 800), col, a)
        for k, ln in enumerate(ls): T(d, (X0 + 186, y + 82 + k * 58), ln, f, INK, a)
        assert y + hh < 1300, f'slide {num}: card runs into the source line'
        y += hh + 34
    rise(d, t, 1.4, (X0, 1316), src, fit(lambda z: M(z, 700), src, X1 - X0, 22), DIM, dist=8)

def s_cover(d, t):
    label(d, t, 'HOW AI JOINS A TEAM')
    for i, (ln, col) in enumerate([('IS YOUR AI', INK), ('SINGLE-PLAYER', SOLO), ('OR MULTIPLAYER?', TEAM)]):
        rise(d, t, 0.2 + i * 0.25, (X0, 520 + i * 160), ln, fit(D, ln, X1 - X0, 150), col)
    para(d, t, 1.2, X0, 1040, 'Six differences, one per swipe.', S(46, 800), INK, X1 - X0, 60)
    a = prog(t, 1.6); icon_solo(d, X0 + 50, 1240, a); icon_team(d, X0 + 290, 1240, a)
    T(d, (X0 + 150, 1244), 'vs', S(40, 700), DIM, a, 'mm')

def s_identity(d, t): compare(d, t, 1, 'IDENTITY', 'WHO IS IT?', 'An extension of you.', 'Operates as itself, with its own identity.', ACADEMY)
def s_creds(d, t): compare(d, t, 2, 'CREDENTIALS', 'WHOSE KEYS?', 'Signs in with your accounts: your Drive, your GitHub, your calendar.', 'Has its own accounts. It posts as the app, not as you.', TAG)
def s_context(d, t): compare(d, t, 3, 'ACCESS TO CONTEXT', 'WHAT DOES IT KNOW?', 'What you know, from your own accounts.', 'Context shared across the team. What it learns in a private channel stays there.', ACADEMY + ' · CLAUDE TAG')
def s_memory(d, t): compare(d, t, 4, 'MEMORY', 'WHO TEACHES IT?', 'Each person rebuilds the same context with their own AI.', 'Its memory builds up from everyone who works with it.', ACADEMY + ' · THOUGHTSPOT')
def s_access(d, t): compare(d, t, 5, 'WHO DECIDES ACCESS', 'WHAT CAN IT DO?', 'Whatever you can do.', 'What the team decides: read-only in one channel, write access in another.', ACADEMY + ' · CLAUDE TAG')
def s_logs(d, t): compare(d, t, 6, 'LOGS AND OFF SWITCH', 'WHO DID THAT?', 'It acts with your access, on your behalf.', 'Every action is logged under its own name. Revoke its identity and its access ends everywhere.', TAG)

def s_close(d, t):
    label(d, t, '07 / YOUR TURN'); title(d, t, 'WHICH ONE IS YOURS?')
    para(d, t, 0.5, X0, 640, 'Most AI starts single-player: one person typing alone into a chat window.', S(42, 700), INK, X1 - X0, 56)
    para(d, t, 0.9, X0, 830, 'Multiplayer is when the agent joins the team, with its own keys, shared context and a memory everyone builds.', S(42, 700), INK, X1 - X0, 56)
    a = prog(t, 1.4)
    box(d, (X0, 1110, X1, 1290), a, fill=ACC, outline=ACC)
    T(d, ((X0 + X1) / 2, 1168), 'COMMENT: SINGLE-PLAYER OR MULTIPLAYER?', fit(lambda z: M(z, 800), 'COMMENT: SINGLE-PLAYER OR MULTIPLAYER?', X1 - X0 - 60, 30), WHITE, a, 'mm')
    T(d, ((X0 + X1) / 2, 1234), 'Save this for your next AI rollout', S(34, 700), WHITE, a, 'mm')
    rise(d, t, 1.6, (X0, 1316), 'SOURCE: ATLASSIAN, “THE END OF SINGLE-PLAYER AI”', fit(lambda z: M(z, 700), 'SOURCE: ATLASSIAN, “THE END OF SINGLE-PLAYER AI”', X1 - X0, 22), DIM, dist=8)

SLIDES = [s_cover, s_identity, s_creds, s_context, s_memory, s_access, s_logs, s_close]
