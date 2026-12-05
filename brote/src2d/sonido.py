"""Banda sonora + efectos + voz de cada episodio de Brote. Uso: python3 sonido.py <epXX> <salida.wav>"""
import json, sys, wave, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import sintes as S
from sintes import place, piano, pluck, pad, thump, whistle, squeak, rip, coins, murmur, laughs, wind, reverb, midi, SR, NA

EP, OUT = sys.argv[1], sys.argv[2]
WORDS = json.load(open(f"/tmp/claude-0/brote/k_{EP}/palabras.json"))["words"]
DUR = float(os.environ.get("BROTE_DUR", "55"))


def at(seq, nth=0):
    toks = [x.strip(",.«»¿?¡!:…") for x in seq.lower().split()]; hits = []
    for i in range(len(WORDS) - len(toks) + 1):
        if all(WORDS[i + k]["w"].strip(",.«»¿?¡!:…").lower() == toks[k] for k in range(len(toks))):
            hits.append(WORDS[i]["t0"])
    return hits[nth] - 0.1


mus = np.zeros((NA, 2), np.float32); fx = np.zeros((NA, 2), np.float32)
HOPE = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]      # C Am F G
TENSE = [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]]     # Am F G Em
TRIUMPH = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]   # C G Am F


def groove(t0, t1, prog, bar=2.2, vol=0.18, keys=True, padv=0.10, bright=1500):
    t = t0
    while t < t1 - 0.3:
        ch = prog[int((t - t0) / bar) % 4]
        place(mus, pad([midi(m - 12) for m in ch], min(bar + 0.6, t1 - t + 0.4), 0.5, 0.6, padv, bright), t)
        for j, m in enumerate([ch[0], ch[2], ch[1] + 12, ch[2]]):
            if t + j * bar / 4 < t1: place(mus, pluck(midi(m), 1.1, vol), t + j * bar / 4, pan=(-0.3 if j % 2 else 0.3))
        if keys: place(mus, piano(midi(ch[0] + 12), 2.0, 0.14), t + bar / 2)
        t += bar


def sad(t0, t1, notes=(69, 67, 64, 62, 60, 64, 62, 57)):
    for k, m in enumerate(notes):
        if t0 + k * 1.15 < t1: place(mus, piano(midi(m), 2.6, 0.24), t0 + k * 1.15)
    place(mus, pad([midi(m) for m in (45, 52, 57, 60)], t1 - t0 + 1, 1.2, 2, 0.11, 800), t0)


def mystery(t0, t1=DUR):
    place(mus, pad([midi(m) for m in (38, 45, 50, 52)], t1 - t0, 0.5, 2.5, 0.17, 700), t0)
    place(mus, piano(midi(38), 6.0, 0.4), t0 + 0.1)
    place(mus, piano(midi(74), 3.0, 0.2), t0 + 2.6)


def dribbles(t0, t1, every=0.55, f=100, g=0.3):
    for tt in np.arange(t0, t1, every): place(fx, thump(f, 0.25, g), tt)


if EP == "ep01":
    groove(0.0, at("y no sabía"), HOPE)
    mystery(at("y no sabía"))
    dribbles(0.4, at("y un par"), 0.5); dribbles(at("cada") + 0.2, at("quería"), 0.5, 92, 0.22)
    for k in range(5): place(fx, S.coins(0.22), at("unas") + 0.3 + k * 0.6)
    place(fx, rip(0.45, 0.4), at("así que") + 0.5); place(fx, rip(0.35, 0.3), at("una y otra"))
    place(fx, thump(150, 0.15, 0.3), at("lanzó") + 2.1); place(fx, thump(110, 0.25, 0.3), at("lanzó") + 2.6)
    place(fx, wind(DUR - at("y no sabía"), 0.03), at("y no sabía"))
elif EP == "ep02":
    place(fx, murmur(at("en ese instante"), 0.04), 0.0)
    groove(0.0, at("en ese instante"), TENSE, 2.0)
    for tt in (1.2, 2.9, at("los otros") + 1.0, at("pedrito robó") + 0.4, at("pedrito robó") + 1.3): place(fx, squeak(0.08), tt)
    place(fx, whistle(0.9), at("silbato"))
    dribbles(at("pedrito robó") + 0.1, at("saltó"), 0.42, 115, 0.35)
    place(fx, rip(0.5, 0.55), at("la suela") + 0.1)
    place(fx, thump(70, 0.5, 0.9), at("pedrito cayó") + 0.25)
    for k, tt in enumerate((0.5, 1.1, 1.6, 1.95)): place(fx, thump(120, 0.2, 0.4 / (k + 1)), at("pedrito cayó") + tt)
    place(fx, laughs(3.0, 0.13), at("estalló") - 0.1)
    sad(at("pedrito cayó") + 1.0, at("y entonces"))
    place(fx, wind(DUR - at("se sentó"), 0.035), at("se sentó"))
    mystery(at("y entonces"))
elif EP == "ep03":
    mystery(0.0, at("se llamaba") + 1.0)
    groove(at("se llamaba"), at("desde esa"), HOPE, 2.4, 0.15, padv=0.09)
    place(fx, S.rip(0.6, 0.12), at("don lucho abrió") + 0.3)                     # chirrido del armario
    groove(at("desde esa"), at("y entonces"), TRIUMPH, 1.6, 0.22, padv=0.12, bright=2200)
    dribbles(at("desde esa") + 0.3, at("y entonces"), 0.4, 110, 0.28)
    for k in range(3): place(fx, thump(150, 0.15, 0.3), at("una semana") + 0.8 + k * 0.05)
    place(mus, pad([midi(m) for m in (48, 55, 60, 64, 67)], DUR - at("y entonces"), 0.3, 2.5, 0.16, 1600), at("y entonces"))
    place(mus, piano(midi(72), 3, 0.3), at("último cupo")); place(mus, piano(midi(79), 3, 0.25), at("último cupo") + 0.4)
elif EP == "ep04":
    place(mus, pad([midi(m) for m in (45, 52, 57, 60)], at("tomás") + 0.5, 1.0, 1.5, 0.12, 700), 0.0)
    for k, m in enumerate((57, 60, 64, 62, 60)): place(mus, piano(midi(m), 2.2, 0.22), 0.5 + k * 1.6)
    place(fx, S.coins(0.15), at("en su casa") + 0.4)
    place(mus, pad([midi(m) for m in (40, 47, 52, 55)], at("pedrito caminó") - at("tomás") + 0.5, 0.3, 0.8, 0.14, 600), at("tomás"))
    place(fx, laughs(1.4, 0.08), at("se burló"))
    sad(at("pedrito caminó"), at("en la mañana"))
    place(fx, thump(90, 0.3, 0.3), at("dejó su pelota") + 0.8)
    place(fx, wind(4, 0.03), at("esa noche"))
    groove(at("en la mañana"), at("pedrito la apretó"), HOPE, 2.2, 0.16)
    place(mus, pad([midi(m) for m in (48, 55, 60, 64, 67)], DUR - at("pedrito la apretó"), 0.4, 2.5, 0.17, 1500), at("pedrito la apretó"))
    place(mus, piano(midi(72), 3.0, 0.3), at("pedrito la apretó") + 0.3); place(mus, piano(midi(76), 3.0, 0.25), at("pedrito la apretó") + 1.0)
elif EP == "ep05":
    place(fx, murmur(at("la pelota dio"), 0.06), 0.0)
    place(mus, pad([midi(m) for m in (45, 52, 57)], at("la pelota dio"), 0.2, 0.3, 0.16, 900), 0.0)
    for tt in np.arange(0.3, at("la pelota dio"), 0.6): place(fx, thump(60, 0.3, 0.35), tt)       # latido de tensión
    place(fx, thump(115, 0.22, 0.4), at("el balón llegó") + 0.4)
    place(mus, pad([midi(m) for m in (50, 57, 62)], 3.0, 0.1, 1.0, 0.18, 600), at("la pelota dio"))
    place(fx, thump(160, 0.15, 0.5), at("sonaron") + 0.1)
    for k in range(4): place(fx, S.coins(0.12), at("sonaron") + 0.15 + k * 0.08)
    place(fx, laughs(4.0, 0.2), at("canasta")); place(fx, murmur(5.0, 0.16), at("canasta"))
    groove(at("canasta"), at("la próxima"), TRIUMPH, 1.8, 0.24, padv=0.13, bright=2600)
    place(mus, pad([midi(m) for m in (48, 55, 60, 64, 67, 72)], at("la próxima") - at("canasta"), 0.05, 1.5, 0.12, 2400), at("canasta"))
    mystery(at("la próxima"))

elif EP in ("ep06", "ep07", "ep08", "ep09", "ep10"):
    rng = S.rng

    def rainfx(d, g=0.05):
        return (S.bp(rng.normal(0, 1, (int(d * SR), 2)), 1500, 7000) * g).astype(np.float32)

    def thunder(d=3.2, g=0.7):
        n = int(d * SR); t = np.arange(n) / SR
        x = S.lp(rng.normal(0, 1, n), 110) * 6 * np.exp(-t * 1.1) * (0.6 + 0.4 * np.sin(t * 9) ** 2)
        x[:int(0.25 * SR)] += S.bp(rng.normal(0, 1, int(0.25 * SR)), 300, 2500) * np.exp(-np.arange(int(0.25 * SR)) / SR * 14) * 1.5
        return (x * g).astype(np.float32)

    def zap(g=0.5):
        n = int(0.45 * SR); t = np.arange(n) / SR
        x = S.bp(rng.normal(0, 1, n), 1800, 9000) * np.exp(-t * 9) * (rng.random(n) < 0.35) * 3 + np.sign(np.sin(2 * np.pi * 95 * t)) * np.exp(-t * 12) * 0.5
        return (x * g).astype(np.float32)

    def beep(f1=880, f2=1320, g=0.2):
        n = int(0.12 * SR); t = np.arange(n) / SR; e = np.sin(np.pi * t / 0.12)
        return (np.concatenate([np.sin(2 * np.pi * f1 * t) * e, np.sin(2 * np.pi * f2 * t) * e]) * g).astype(np.float32)

    def servo(d=1.0, f0=220, f1=520, g=0.12):
        n = int(d * SR); t = np.arange(n) / SR
        f = f0 + (f1 - f0) * t / d
        x = np.sin(2 * np.pi * np.cumsum(f) / SR + 2.0 * np.sin(2 * np.pi * 38 * t)) * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.1)
        return (x * g).astype(np.float32)

    def tac(g=0.25, f=900): return thump(f, 0.05, g)

    def clank(g=0.3):
        n = int(0.18 * SR); t = np.arange(n) / SR
        x = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 28) for f in (410, 987, 1730, 2590)) / 4 + S.bp(rng.normal(0, 1, n), 800, 5000) * np.exp(-t * 60) * 0.4
        return (x * g).astype(np.float32)

    def applause(d, g=0.12):
        n = int(d * SR); x = S.bp(rng.normal(0, 1, (n, 2)), 900, 6500)
        m = np.abs(S.lp(rng.normal(0, 1, (n, 2)), 28)); m = m / (m.max() + 1e-9)
        t = np.arange(n) / SR; e = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.8)
        return (x * (0.35 + 2.2 * m) * e[:, None] * g).astype(np.float32)

    def sparkle(t0, base=84, n=4, g=0.16):
        for k in range(n): place(mus, piano(midi(base + (0, 4, 7, 12)[k % 4]), 1.6, g), t0 + k * 0.09, pan=(-0.4 + 0.25 * k))

    def tinker(t0, t1, every=0.45, g=0.14):
        for k, tt in enumerate(np.arange(t0, t1, every)): place(fx, tac(g, 700 + 260 * (k % 3)), tt, pan=(-0.3 if k % 2 else 0.3))

    def minor(t0, t1, g=0.12): place(mus, pad([midi(m) for m in (45, 52, 57, 60)], t1 - t0 + 0.6, 0.6, 1.0, g, 800), t0)

    if EP == "ep06":
        place(fx, murmur(at("camila de trece") + 0.4, 0.05), 0.0); place(fx, murmur(at("su sueño") - at("cada domingo") + 0.4, 0.05), at("cada domingo"))
        groove(0.0, at("pero un robot"), HOPE, 2.2, 0.17)
        tinker(at("camila de trece") + 0.3, at("cada domingo"))
        sparkle(at("su sueño") + 0.5); sparkle(at("construir") + 0.2, 79)
        minor(at("pero un robot"), at("con una caja")); place(fx, coins(0.2), at("pero un robot") + 1.6)
        groove(at("con una caja"), at("cuando terminó"), TRIUMPH, 1.8, 0.2, padv=0.11, bright=2000)
        tinker(at("empezó a armar"), at("latas"), 0.4)
        for w_ in ("latas", "tuercas", "un colador"): place(fx, clank(0.35), at(w_) + 0.15); place(fx, thump(300, 0.12, 0.3), at(w_) + 0.15)
        tinker(at("cuando terminó") + 0.1, at("el robot quedó"), 0.28, 0.18)
        mystery(at("el robot quedó"))
        for k in range(4): place(fx, thump(58, 0.3, 0.3), at("necesitas") + 0.2 + k * 0.85); place(fx, thump(52, 0.3, 0.2), at("necesitas") + 0.48 + k * 0.85)
        place(fx, wind(DUR - at("le faltaba"), 0.025), at("le faltaba"))
    elif EP == "ep07":
        place(fx, beep(), 0.25); place(fx, servo(1.1), 0.6)
        groove(0.0, at("un chispazo"), HOPE, 2.0, 0.18)
        tinker(at("camila había") + 0.4, at("las tapas"), 0.5)
        place(fx, beep(), at("las tapas") + 0.1); place(fx, servo(0.9), at("el brazo"))
        place(fx, zap(0.7), at("un chispazo") + 0.1); place(fx, thump(60, 0.6, 0.8), at("un chispazo") + 0.15)
        place(fx, S.bp(rng.normal(0, 1, int(2.5 * SR)), 300, 1500).astype(np.float32) * 0.03, at("el motor echó"))       # humo siseando
        place(fx, laughs(2.6, 0.13), at("se rieron") - 0.2); place(fx, laughs(1.6, 0.09), at("tu robot") + 0.6)
        minor(at("sus compañeros"), at("ella no"), 0.1)
        sad(at("ella no"), at("entonces"))
        place(fx, clank(0.3), at("dejó el destornillador") + 0.4); place(fx, clank(0.15), at("dejó el destornillador") + 0.62)
        place(fx, thump(200, 0.1, 0.3), at("cuatro días")); place(fx, wind(DUR - at("ya no había"), 0.03), at("ya no había"))
        mystery(at("entonces"))
        place(fx, rip(0.7, 0.1), at("se escuchó") - 0.1)
        for k in range(3): place(fx, tac(0.5, 620), at("tac", k) + 0.12); place(fx, tac(0.3, 1200), at("tac", k) + 0.16)
        sparkle(at("mijita") + 0.2, 72, 3, 0.14)
    elif EP == "ep08":
        mystery(0.0, at("abuela rosa") + 0.8)
        groove(at("abuela rosa"), at("en un rincón"), HOPE, 2.4, 0.14, padv=0.09)
        for tt in np.arange(0.3, at("en un rincón"), 0.11): place(fx, tac(0.07, 1100), tt, pan=-0.2)                # máquina de coser
        minor(at("en un rincón"), at("esa ya"), 0.1); place(fx, wind(at("esa ya") - at("en un rincón"), 0.02), at("en un rincón"))
        groove(at("esa ya"), at("camila conectó"), HOPE, 2.2, 0.16)
        sparkle(at("camila abrió") + 0.2); tinker(at("juntas") + 0.2, at("las cosas buenas"), 0.3, 0.16)
        sparkle(at("las cosas buenas") + 0.6, 79, 4, 0.18); place(mus, pad([midi(m) for m in (60, 67, 72, 76)], 3.5, 0.4, 1.5, 0.1, 2400), at("las cosas buenas") + 0.4)
        groove(at("camila conectó"), at("pero la abuela"), TRIUMPH, 1.8, 0.21, padv=0.12, bright=2200)
        tinker(at("camila conectó") + 0.3, at("las tapas"), 0.4)
        place(fx, beep(), at("las tapas") + 0.3); place(fx, servo(1.0), at("y el robot") + 0.1)
        sparkle(at("camila gritó") + 0.3, 84, 4, 0.2); place(fx, applause(1.6, 0.05), at("camila gritó") + 0.4)
        mystery(at("pero la abuela"))
        place(fx, clank(0.2), at("y de dónde") + 0.2)
    elif EP == "ep09":
        tr = at("camila respiró")
        r = rainfx(tr + 3.0, 0.06); n_ = len(r); r[-int(3 * SR):] *= np.linspace(1, 0, int(3 * SR))[:, None]; place(fx, r, 0.0)
        for tt in (0.5, 2.3, at("pero un trueno") + 0.3, at("corrió") + 1.6, at("el robot estaba") + 0.9): place(fx, thunder(), tt)
        minor(0.0, at("corrió"), 0.13)
        groove(at("corrió"), at("el robot estaba"), TENSE, 1.5, 0.2)
        for tt in np.arange(at("corrió") + 0.1, at("corrió") + 2.0, 0.26): place(fx, thump(140, 0.1, 0.22), tt)            # pasos en el agua
        sad(at("el robot estaba"), at("la abuela le puso"))
        for tt in np.arange(at("intentó") + 0.3, at("aún faltaban"), 0.35): place(fx, S.bp(rng.normal(0, 1, int(0.2 * SR)), 500, 3000).astype(np.float32) * 0.05, tt)
        place(mus, pad([midi(m) for m in (53, 60, 65, 69)], tr - at("la abuela le puso") + 0.5, 1.0, 1.5, 0.13, 1500), at("la abuela le puso"))
        for k, m in enumerate((65, 69, 72, 77, 76, 72)): place(mus, piano(midi(m), 2.6, 0.2), at("la abuela le puso") + 0.6 + k * 1.3)
        groove(tr, at("cuando amaneció"), HOPE, 2.0, 0.18); tinker(tr + 0.8, at("cuando amaneció"), 0.4)
        for k in range(6): place(fx, tac(0.12, 2200 + 300 * (k % 3)), at("cuando amaneció") + 0.2 + k * 0.33)        # pájaros
        for k in range(3): place(fx, thump(170, 0.12, 0.6), at("alguien tocó") + 0.5 + k * 0.22)
        groove(at("era todo"), DUR - 0.5, TRIUMPH, 1.8, 0.24, padv=0.13, bright=2600)
        place(fx, applause(DUR - at("era todo") - 0.6, 0.07), at("era todo") + 0.5); sparkle(at("era todo") + 0.3, 84, 4, 0.2)
    else:
        place(fx, murmur(at("respiró"), 0.05), 0.0)
        place(fx, beep(), 0.1); place(fx, servo(0.7), 0.3); place(fx, laughs(0.01, 0.0), 0.0)
        groove(0.0, at("en una esquina"), HOPE, 2.2, 0.17)
        minor(at("en una esquina"), at("las tapas"), 0.14)
        for tt in np.arange(at("en una esquina") + 0.3, at("apretó"), 0.62): place(fx, thump(58, 0.3, 0.32), tt); place(fx, thump(52, 0.3, 0.2), tt + 0.26)
        place(fx, thump(240, 0.08, 0.6), at("apretó") + 0.35); place(fx, tac(0.4, 1500), at("apretó") + 0.37)
        place(fx, beep(), at("las tapas") + 0.15)
        groove(at("las tapas"), at("al final"), HOPE, 2.0, 0.19, padv=0.11, bright=1900)
        for k in range(3): place(fx, clank(0.22), at("el robot dio") + 0.25 + k * 0.42); place(fx, thump(110, 0.12, 0.3), at("el robot dio") + 0.25 + k * 0.42)
        place(fx, servo(0.5, 300, 420), at("tomó") + 0.1); place(fx, servo(0.5, 420, 300), at("y la dejó"))
        for k in range(3): place(fx, thump(260, 0.07, 0.35 / (k + 1)), max(at("y la dejó") + 0.3, at("tomó") + 1.6) + 0.35 + k * 0.3)
        place(fx, servo(0.7, 260, 560), at("luego levantó") + 0.1); sparkle(at("y saludó") + 0.2)
        place(fx, murmur(2.0, 0.07), at("y saludó") + 0.3)
        sparkle(at("de chatarra") + 0.1, 79, 2); sparkle(at("de pilas") + 0.1, 81, 2); sparkle(at("y del motor") + 0.1, 84, 2)
        ta = at("al final"); tc = at("camila subió")
        for k, tt in enumerate(np.arange(ta + 0.3, tc - 0.2, 0.055)): place(fx, thump(180, 0.05, 0.08 + 0.2 * k * 0.055 / max(0.5, tc - ta)), tt)       # redoble
        place(fx, S.bp(rng.normal(0, 1, int(1.6 * SR)), 3000, 11000).astype(np.float32) * np.exp(-np.arange(int(1.6 * SR)) / SR * 2.5).astype(np.float32) * 0.25, tc - 0.2)
        groove(tc, at("la próxima"), TRIUMPH, 1.8, 0.25, padv=0.14, bright=2800)
        place(fx, applause(at("la próxima") - tc + 0.5, 0.12), tc)
        sparkle(at("y levantó") + 0.4, 84, 4, 0.22)
        mystery(at("la próxima"))


elif EP == "ep11":
    rng = S.rng

    def tick(g=0.18):
        n = int(0.05 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 120) * g).astype(np.float32)

    def slap(g=0.8):
        n = int(0.3 * SR); t = np.arange(n) / SR
        x = S.bp(rng.normal(0, 1, n), 400, 5000) * np.exp(-t * 30) * 1.2 + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14)
        return (x * g).astype(np.float32)

    def ding(g=0.35):
        n = int(1.2 * SR); t = np.arange(n) / SR
        return ((np.sin(2 * np.pi * 2093 * t) + 0.5 * np.sin(2 * np.pi * 4186 * t)) * np.exp(-t * 4) * g).astype(np.float32)

    def drawer(g=0.4):
        n = int(0.35 * SR); t = np.arange(n) / SR
        return (S.bp(rng.normal(0, 1, n), 200, 2500) * np.exp(-t * 9) * g + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 25) * g).astype(np.float32)

    def whoosh(d=0.45, g=0.18):
        n = int(d * SR); t = np.arange(n) / SR
        e = np.sin(np.pi * t / d) ** 2
        return (S.bp(rng.normal(0, 1, n), 600, 5000) * e * g).astype(np.float32)

    def riser(d, g=0.12):
        n = int(d * SR); t = np.arange(n) / SR
        f = 200 + 600 * (t / d) ** 2
        return ((np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + S.bp(rng.normal(0, 1, n), 2000, 8000) * 0.6) * (t / d) ** 2 * g).astype(np.float32)

    def pop(g=0.25):
        n = int(0.12 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * (900 - 2400 * t) * t) * np.exp(-t * 30) * g).astype(np.float32)

    def sparkle(t0, base=84, n=4, g=0.16):
        for k in range(n): place(mus, piano(midi(base + (0, 4, 7, 12)[k % 4]), 1.6, g), t0 + k * 0.09, pan=(-0.4 + 0.25 * k))

    # gancho: golpe del aviso + acorde de tensión
    place(fx, slap(0.9), 0.05); place(fx, thump(55, 0.6, 0.8), 0.05)
    place(mus, pad([midi(m) for m in (38, 45, 50, 53)], A_ := at("esta mañana") + 0.2, 0.05, 0.8, 0.2, 800), 0.0)
    place(fx, whoosh(), at("y tú") - 0.15); sparkle(at("decidir"), 79)
    # calle y aviso: tensión
    place(fx, murmur(at("la abuela rosa") - at("esta mañana"), 0.03), at("esta mañana"))
    for tt in np.arange(at("esta mañana") + 0.3, at("un millón"), 0.48): place(fx, thump(150, 0.08, 0.15), tt)        # pasos
    place(mus, pad([midi(m) for m in (40, 47, 52, 55)], at("la abuela rosa") - at("esta mañana") + 0.3, 0.4, 0.6, 0.15, 700), at("esta mañana"))
    for tt in np.arange(at("un millón"), at("o la"), 0.5): place(fx, thump(60, 0.3, 0.32), tt)
    place(fx, slap(0.6), at("cierra") + 0.05); place(fx, thump(48, 0.8, 0.9), at("cierra") + 0.05)
    # abuela: piano cálido
    for k, m in enumerate((64, 67, 72, 71, 67)): place(mus, piano(midi(m), 2.4, 0.22), at("la abuela rosa") + 0.1 + k * 0.55)
    place(mus, pad([midi(m) for m in (48, 55, 60, 64)], at("mateo abrió") - at("la abuela rosa") + 0.4, 0.4, 0.5, 0.1, 1400), at("la abuela rosa"))
    # caja vacía
    place(fx, drawer(0.5), at("abrió") + 0.25); place(fx, ding(0.3), at("abrió") + 0.35)
    place(fx, pop(0.3), at("cero pesos") + 0.05); place(mus, piano(midi(40), 2.5, 0.35), at("cero pesos")); place(mus, piano(midi(39), 2.5, 0.3), at("cero pesos") + 0.25)
    # esperanza y llamado al jugador
    groove(at("pero tiene"), at("primera decisión"), HOPE, 1.4, 0.2, padv=0.11, bright=2200)
    sparkle(at("a ti"), 84, 4, 0.2)
    # decisiones: pulso de juego + tic-tac que acelera + música que sube
    for (ta, tb) in ((at("primera decisión"), at("segunda decisión")), (at("2a"), at("comenta"))):
        place(fx, whoosh(0.5, 0.25), ta - 0.1); place(fx, riser(0.6, 0.1), ta - 0.6)
        groove(ta, tb, TENSE, 1.6, 0.2, padv=0.12, bright=1800)
        n = 0
        for tt in np.arange(ta + 0.3, tb - 0.1, 0.5):
            place(fx, tick(0.12 + 0.1 * (tt - ta) / (tb - ta)), tt); n += 1
        for key in (("1a", "1b") if ta == at("primera decisión") else ("2a", "2b")):
            place(fx, pop(0.28), at(key) + 0.05); place(fx, whoosh(0.35, 0.14), at(key) - 0.1)
    # tío Lucho: secreto
    place(mus, pad([midi(m) for m in (38, 44, 50)], at("2a") - at("segunda decisión") + 0.3, 0.3, 0.6, 0.17, 600), at("segunda decisión"))
    place(fx, coins(0.2), at("cien mil") + 0.2); place(mus, piano(midi(75), 2, 0.18), at("te presto") + 0.2); place(mus, piano(midi(74), 2.2, 0.16), at("tu abuela") + 0.3)
    # llamada a votar: final animado
    groove(at("comenta"), DUR - 0.4, TRIUMPH, 1.4, 0.24, padv=0.13, bright=2600)
    sparkle(at("comenta") + 0.1, 84, 4, 0.22)
    for k in ("1a", "1b", "2a", "2b"): place(fx, pop(0.2), at(k, 1) + 0.05)

elif EP == "ep12":
    rng = S.rng

    def tick(g=0.18):
        n = int(0.05 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 120) * g).astype(np.float32)

    def slap(g=0.8):
        n = int(0.3 * SR); t = np.arange(n) / SR
        x = S.bp(rng.normal(0, 1, n), 400, 5000) * np.exp(-t * 30) * 1.2 + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14)
        return (x * g).astype(np.float32)

    def ding(g=0.35):
        n = int(1.2 * SR); t = np.arange(n) / SR
        return ((np.sin(2 * np.pi * 2093 * t) + 0.5 * np.sin(2 * np.pi * 4186 * t)) * np.exp(-t * 4) * g).astype(np.float32)

    def drawer(g=0.4):
        n = int(0.35 * SR); t = np.arange(n) / SR
        return (S.bp(rng.normal(0, 1, n), 200, 2500) * np.exp(-t * 9) * g + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 25) * g).astype(np.float32)

    def whoosh(d=0.45, g=0.18):
        n = int(d * SR); t = np.arange(n) / SR
        e = np.sin(np.pi * t / d) ** 2
        return (S.bp(rng.normal(0, 1, n), 600, 5000) * e * g).astype(np.float32)

    def riser(d, g=0.12):
        n = int(d * SR); t = np.arange(n) / SR
        f = 200 + 600 * (t / d) ** 2
        return ((np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + S.bp(rng.normal(0, 1, n), 2000, 8000) * 0.6) * (t / d) ** 2 * g).astype(np.float32)

    def pop(g=0.25):
        n = int(0.12 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * (900 - 2400 * t) * t) * np.exp(-t * 30) * g).astype(np.float32)

    def sparkle(t0, base=84, n=4, g=0.16):
        for k in range(n): place(mus, piano(midi(base + (0, 4, 7, 12)[k % 4]), 1.6, g), t0 + k * 0.09, pan=(-0.4 + 0.25 * k))

    # resultado del voto: golpe + celebración
    place(fx, slap(0.7), 0.1); place(fx, slap(0.6), 0.45); sparkle(0.2, 84, 4, 0.22)
    place(fx, applause(1.0, 0.0) if False else S.laughs(0.01, 0.0), 0.0)
    groove(0.0, at("y aceptó"), TRIUMPH, 1.4, 0.22, padv=0.12, bright=2400)
    place(fx, murmur(at("y aceptó") - at("mateo vendió"), 0.05), at("mateo vendió"))
    for k in range(5): place(fx, coins(0.18), at("mateo vendió") + 0.4 + k * 0.45)
    place(fx, thump(70, 0.4, 0.4), at("agotado")); place(mus, piano(midi(48), 2.0, 0.25), at("agotado"))
    # préstamo y secreto: tensión
    place(mus, pad([midi(m) for m in (38, 44, 50)], at("cuatro de") - at("y aceptó") + 0.3, 0.3, 0.6, 0.17, 600), at("y aceptó"))
    place(fx, coins(0.2), at("cien mil") + 0.2); place(fx, whoosh(0.4, 0.18), at("cien mil") + 1.2)
    place(mus, piano(midi(75), 2, 0.18), at("un secreto")); place(mus, piano(midi(74), 2.2, 0.16), at("su abuela") + 0.2)
    # 4 a.m.: calma de madrugada
    for k in range(4): place(fx, tick(0.12), at("cuatro de") + k * 0.5)
    for k, m in enumerate((60, 64, 67, 72, 67)): place(mus, piano(midi(m), 2.4, 0.2), at("mateo y la abuela") + 0.1 + k * 0.6)
    place(mus, pad([midi(m) for m in (48, 55, 60, 64)], at("de pronto") - at("cuatro de") + 0.3, 0.6, 0.5, 0.1, 1200), at("cuatro de"))
    # quemado
    place(fx, slap(0.5), at("huele") - 0.05); place(fx, thump(52, 0.7, 0.8), at("huele"))
    place(fx, S.bp(rng.normal(0, 1, int(2.6 * SR)), 300, 1500).astype(np.float32) * 0.05, at("de pronto"))
    place(mus, piano(midi(40), 2.5, 0.32), at("una bandeja")); place(mus, piano(midi(39), 2.5, 0.28), at("una bandeja") + 0.3)
    # la abuela se ríe
    place(fx, S.laughs(1.4, 0.09), at("pero la abuela") + 0.5)
    groove(at("pero la abuela"), at("primera decisión"), HOPE, 1.2, 0.2, padv=0.1, bright=2200); sparkle(at("aprendemos"), 79)
    # decisiones
    for (ta, tb, ka, kb) in ((at("primera decisión"), at("segunda decisión"), at("1a", 1), at("1b")), (at("2a", 1), at("comenta"), at("2a", 1), at("2b"))):
        place(fx, whoosh(0.5, 0.25), ta - 0.1); place(fx, riser(0.6, 0.1), ta - 0.6)
        groove(ta, tb, TENSE, 1.6, 0.2, padv=0.12, bright=1800)
        for tt in np.arange(ta + 0.3, tb - 0.1, 0.5): place(fx, tick(0.12 + 0.1 * (tt - ta) / (tb - ta)), tt)
        for kk in (ka, kb): place(fx, pop(0.28), kk + 0.05); place(fx, whoosh(0.35, 0.14), kk - 0.1)
    # giro 3 a.m.
    place(mus, pad([midi(m) for m in (38, 45, 50, 53)], at("2a", 1) - at("segunda decisión") + 0.3, 0.2, 0.5, 0.17, 700), at("segunda decisión"))
    for k in range(6): place(fx, tick(0.2), at("segunda decisión") + 0.2 + k * 0.5)
    place(mus, piano(midi(38), 3.0, 0.35), at("las tres"))
    # llamada a votar
    groove(at("comenta"), DUR - 0.4, TRIUMPH, 1.4, 0.24, padv=0.13, bright=2600)
    sparkle(at("comenta") + 0.1, 84, 4, 0.22)
    for k in ("1a", "1b", "2a", "2b"): place(fx, pop(0.2), at(k, 2 if k in ("1a", "2a") else 1) + 0.05)

elif EP == "ep13":
    rng = S.rng

    def tick(g=0.18):
        n = int(0.05 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 120) * g).astype(np.float32)

    def slap(g=0.8):
        n = int(0.3 * SR); t = np.arange(n) / SR
        x = S.bp(rng.normal(0, 1, n), 400, 5000) * np.exp(-t * 30) * 1.2 + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14)
        return (x * g).astype(np.float32)

    def ding(g=0.35, f=2093):
        n = int(1.2 * SR); t = np.arange(n) / SR
        return ((np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 4) * g).astype(np.float32)

    def whoosh(d=0.45, g=0.18):
        n = int(d * SR); t = np.arange(n) / SR
        e = np.sin(np.pi * t / d) ** 2
        return (S.bp(rng.normal(0, 1, n), 600, 5000) * e * g).astype(np.float32)

    def riser(d, g=0.12):
        n = int(d * SR); t = np.arange(n) / SR
        f = 200 + 600 * (t / d) ** 2
        return ((np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + S.bp(rng.normal(0, 1, n), 2000, 8000) * 0.6) * (t / d) ** 2 * g).astype(np.float32)

    def pop(g=0.25):
        n = int(0.12 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * (900 - 2400 * t) * t) * np.exp(-t * 30) * g).astype(np.float32)

    def ring(d=0.9, g=0.16):
        n = int(d * SR); t = np.arange(n) / SR
        x = (np.sin(2 * np.pi * 1320 * t) + np.sin(2 * np.pi * 1660 * t)) * (np.sin(2 * np.pi * 22 * t) > 0)
        return (x * np.minimum(1, (d - t) / 0.05) * g).astype(np.float32)

    def notif_snd(g=0.22):
        a_ = ding(g, 1568)[: int(0.3 * SR)]; b_ = ding(g, 2093)
        return np.concatenate([a_, b_]).astype(np.float32)

    def sparkle(t0, base=84, n=4, g=0.16):
        for k in range(n): place(mus, piano(midi(base + (0, 4, 7, 12)[k % 4]), 1.6, g), t0 + k * 0.09, pan=(-0.4 + 0.25 * k))

    # resultado del voto
    place(fx, slap(0.7), 0.1); place(fx, slap(0.6), 0.45); sparkle(0.2, 84, 4, 0.22)
    groove(0.0, at("y mateo durmió"), TRIUMPH, 1.4, 0.22, padv=0.12, bright=2400)
    # marraquetas perfectas
    sparkle(at("perfectas"), 88, 4, 0.2)
    for k in range(5): place(fx, coins(0.18), at("cuarenta mil") + 0.3 + k * 0.4)
    place(fx, thump(70, 0.3, 0.3), at("pesos más") + 0.4)
    # duerme: canción de cuna y despertar
    for k, m in enumerate((72, 67, 64, 67, 72, 71)): place(mus, piano(midi(m), 2.4, 0.16), at("y mateo durmió") + k * 0.55)
    place(mus, pad([midi(m) for m in (48, 55, 60, 64)], at("energía al") - at("y mateo durmió"), 0.5, 0.4, 0.1, 1000), at("y mateo durmió"))
    place(fx, riser(0.8, 0.14), at("energía al") - 0.7); place(fx, slap(0.5), at("energía al") + 0.1)
    groove(at("energía al"), at("pero entonces"), HOPE, 1.2, 0.2, padv=0.1, bright=2400); sparkle(at("máximo"), 84, 4, 0.22)
    # Vale graba: misterio y subida
    place(mus, pad([midi(m) for m in (45, 52, 57, 60)], at("cuarenta vistas") - at("pero entonces") + 0.3, 0.4, 0.5, 0.14, 900), at("pero entonces"))
    for k in range(6): place(fx, tick(0.1), at("pero entonces") + 0.4 + k * 0.5)
    place(fx, whoosh(0.6, 0.2), at("sube un") + 0.1); place(fx, ding(0.25), at("sube un") + 1.5)
    # contador viral
    place(fx, whoosh(0.5, 0.25), at("cuarenta vistas") - 0.15)
    groove(at("cuarenta vistas"), at("primera decisión"), TRIUMPH, 1.0, 0.22, padv=0.12, bright=2800)
    for tt in np.arange(at("mil", 1), at("mil", 1) + 0.6, 0.05): place(fx, tick(0.08), tt)
    for tt in np.arange(at("ocho mil"), at("ocho mil") + 0.9, 0.035): place(fx, tick(0.09), tt)
    place(fx, slap(0.55), at("ocho mil") + 0.9); sparkle(at("ocho mil") + 0.9, 84, 4, 0.24)
    place(fx, murmur(1.6, 0.05), at("ocho mil") + 0.9)
    # el teléfono suena
    for k, tt in enumerate((at("y suena"), at("y otra", 0), at("y otra", 1))):
        place(fx, ring(0.9, 0.13 + 0.03 * k), tt + 0.15); place(fx, notif_snd(0.2), tt + 0.3)
    # doce pedidos
    place(fx, slap(0.7), at("doce pedidos")); place(fx, thump(55, 0.5, 0.7), at("doce pedidos"))
    for k in range(12): place(fx, pop(0.14), at("doce pedidos") + k * 0.08)
    place(fx, S.laughs(1.2, 0.06), at("la abuela rosa") + 0.4); sparkle(at("creer"), 79)
    # decisiones
    for (ta, tb, ka, kb) in ((at("primera decisión"), at("segunda decisión"), at("1a", 1), at("1b")), (at("2a", 1), at("comenta"), at("2a", 1), at("2b"))):
        place(fx, whoosh(0.5, 0.25), ta - 0.1); place(fx, riser(0.6, 0.1), ta - 0.6)
        groove(ta, tb, TENSE, 1.6, 0.2, padv=0.12, bright=1800)
        for tt in np.arange(ta + 0.3, tb - 0.1, 0.5): place(fx, tick(0.12 + 0.1 * (tt - ta) / (tb - ta)), tt)
        for kk in (ka, kb): place(fx, pop(0.28), kk + 0.05); place(fx, whoosh(0.35, 0.14), kk - 0.1)
    # giro: 20.000 vistas y comentarios
    place(mus, pad([midi(m) for m in (45, 52, 57, 61)], at("2a", 1) - at("segunda decisión") + 0.3, 0.2, 0.5, 0.15, 900), at("segunda decisión"))
    for tt in np.arange(at("veinte mil"), at("veinte mil") + 0.9, 0.035): place(fx, tick(0.09), tt)
    for k in range(5): place(fx, pop(0.18), at("segunda decisión") + 0.25 + k * 0.45)
    # llamada a votar
    groove(at("comenta"), DUR - 0.4, TRIUMPH, 1.4, 0.24, padv=0.13, bright=2600)
    sparkle(at("comenta") + 0.1, 84, 4, 0.22)
    for k in ("1a", "1b", "2a", "2b"): place(fx, pop(0.2), at(k, 2 if k in ("1a", "2a") else 1) + 0.05)

elif EP == "ep14":
    rng = S.rng

    def tick(g=0.18):
        n = int(0.05 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 120) * g).astype(np.float32)

    def slap(g=0.8):
        n = int(0.3 * SR); t = np.arange(n) / SR
        x = S.bp(rng.normal(0, 1, n), 400, 5000) * np.exp(-t * 30) * 1.2 + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14)
        return (x * g).astype(np.float32)

    def ding(g=0.35, f=2093):
        n = int(1.2 * SR); t = np.arange(n) / SR
        return ((np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 4) * g).astype(np.float32)

    def whoosh(d=0.45, g=0.18):
        n = int(d * SR); t = np.arange(n) / SR
        e = np.sin(np.pi * t / d) ** 2
        return (S.bp(rng.normal(0, 1, n), 600, 5000) * e * g).astype(np.float32)

    def riser(d, g=0.12):
        n = int(d * SR); t = np.arange(n) / SR
        f = 200 + 600 * (t / d) ** 2
        return ((np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + S.bp(rng.normal(0, 1, n), 2000, 8000) * 0.6) * (t / d) ** 2 * g).astype(np.float32)

    def pop(g=0.25):
        n = int(0.12 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * (900 - 2400 * t) * t) * np.exp(-t * 30) * g).astype(np.float32)

    def ring(d=0.9, g=0.16):
        n = int(d * SR); t = np.arange(n) / SR
        x = (np.sin(2 * np.pi * 1320 * t) + np.sin(2 * np.pi * 1660 * t)) * (np.sin(2 * np.pi * 22 * t) > 0)
        return (x * np.minimum(1, (d - t) / 0.05) * g).astype(np.float32)

    def notif_snd(g=0.22):
        a_ = ding(g, 1568)[: int(0.3 * SR)]; b_ = ding(g, 2093)
        return np.concatenate([a_, b_]).astype(np.float32)

    def sparkle(t0, base=84, n=4, g=0.16):
        for k in range(n): place(mus, piano(midi(base + (0, 4, 7, 12)[k % 4]), 1.6, g), t0 + k * 0.09, pan=(-0.4 + 0.25 * k))

    # resultado del voto
    place(fx, slap(0.7), 0.1); place(fx, slap(0.6), 0.45); sparkle(0.2, 84, 4, 0.22)
    groove(0.0, at("ahora el barrio"), TRIUMPH, 1.4, 0.22, padv=0.12, bright=2400)
    # seis entregas perfectas
    for k in range(6): place(fx, pop(0.16), at("mateo entregó") + 0.3 + k * 0.62)
    for k in range(5): place(fx, coins(0.18), at("cuarenta y cinco") + 0.3 + k * 0.4)
    # cinco estrellas
    for k in range(5): place(mus, piano(midi((76, 79, 81, 84, 88)[k]), 1.6, 0.2), at("cinco estrellas") + 0.05 + k * 0.16)
    place(fx, ding(0.25), at("cinco estrellas") + 0.9)
    # Vale embala
    place(fx, coins(0.14), at("veinte mil") + 0.3)
    for k in range(9): place(fx, whoosh(0.2, 0.12), at("vale que") + 0.1 + k * 0.31 if False else at("veinte mil") + 0.6 + k * 0.31)
    place(fx, slap(0.45), at("como un") + 0.1)
    # el barrio confía
    place(fx, murmur(2.2, 0.05), at("ahora el barrio")); sparkle(at("confía"), 79)
    # feria
    place(mus, pad([midi(m) for m in (50, 57, 62, 66)], at("mateo arma") - at("domingo") + 0.3, 0.3, 0.5, 0.12, 1500), at("domingo"))
    place(fx, murmur(at("primera decisión") - at("domingo"), 0.06), at("domingo"))
    place(fx, slap(0.5), at("domingo") + 0.05)
    groove(at("domingo") + 1.0, at("don chelo lo"), HOPE, 1.3, 0.18, padv=0.1, bright=2200)
    # don Chelo: tensión
    place(mus, pad([midi(m) for m in (38, 44, 50, 53)], at("primera decisión") - at("don chelo lo") + 0.3, 0.3, 0.6, 0.18, 600), at("don chelo lo"))
    for k in range(3): place(mus, piano(midi((45, 44, 43)[k]), 1.4, 0.24), at("don chelo lo") + 0.2 + k * 0.6)
    place(fx, thump(55, 0.5, 0.6), at("y tú")); place(fx, whoosh(0.4, 0.16), at("y tú") - 0.2)
    # decisiones
    for (ta, tb, ka, kb) in ((at("primera decisión"), at("segunda decisión"), at("1a"), at("1b", 1)), (at("2a"), at("comenta"), at("2a"), at("2b", 1))):
        place(fx, whoosh(0.5, 0.25), ta - 0.1); place(fx, riser(0.6, 0.1), ta - 0.6)
        groove(ta, tb, TENSE, 1.6, 0.2, padv=0.12, bright=1800)
        for tt in np.arange(ta + 0.3, tb - 0.1, 0.5): place(fx, tick(0.12 + 0.1 * (tt - ta) / (tb - ta)), tt)
        for kk in (ka, kb): place(fx, pop(0.28), kk + 0.05); place(fx, whoosh(0.35, 0.14), kk - 0.1)
    # giro: las dos de la tarde, calor
    place(mus, pad([midi(m) for m in (45, 52, 57, 60)], at("2a") - at("segunda decisión") + 0.3, 0.2, 0.5, 0.15, 900), at("segunda decisión"))
    for k in range(5): place(fx, tick(0.2), at("segunda decisión") + 0.2 + k * 0.5)
    place(mus, piano(midi(40), 2.6, 0.3), at("las dos"))
    # llamada a votar
    groove(at("comenta"), DUR - 0.4, TRIUMPH, 1.4, 0.24, padv=0.13, bright=2600)
    sparkle(at("comenta") + 0.1, 84, 4, 0.22)
    for k, n in (("1a", 1), ("1b", 2), ("2a", 1), ("2b", 2)): place(fx, pop(0.2), at(k, n) + 0.05)

elif EP == "ep15":
    rng = S.rng

    def tick(g=0.18):
        n = int(0.05 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 120) * g).astype(np.float32)

    def slap(g=0.8):
        n = int(0.3 * SR); t = np.arange(n) / SR
        x = S.bp(rng.normal(0, 1, n), 400, 5000) * np.exp(-t * 30) * 1.2 + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14)
        return (x * g).astype(np.float32)

    def ding(g=0.35, f=2093):
        n = int(1.2 * SR); t = np.arange(n) / SR
        return ((np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 4) * g).astype(np.float32)

    def whoosh(d=0.45, g=0.18):
        n = int(d * SR); t = np.arange(n) / SR
        e = np.sin(np.pi * t / d) ** 2
        return (S.bp(rng.normal(0, 1, n), 600, 5000) * e * g).astype(np.float32)

    def riser(d, g=0.12):
        n = int(d * SR); t = np.arange(n) / SR
        f = 200 + 600 * (t / d) ** 2
        return ((np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + S.bp(rng.normal(0, 1, n), 2000, 8000) * 0.6) * (t / d) ** 2 * g).astype(np.float32)

    def pop(g=0.25):
        n = int(0.12 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * (900 - 2400 * t) * t) * np.exp(-t * 30) * g).astype(np.float32)

    def ring(d=0.9, g=0.16):
        n = int(d * SR); t = np.arange(n) / SR
        x = (np.sin(2 * np.pi * 1320 * t) + np.sin(2 * np.pi * 1660 * t)) * (np.sin(2 * np.pi * 22 * t) > 0)
        return (x * np.minimum(1, (d - t) / 0.05) * g).astype(np.float32)

    def notif_snd(g=0.22):
        a_ = ding(g, 1568)[: int(0.3 * SR)]; b_ = ding(g, 2093)
        return np.concatenate([a_, b_]).astype(np.float32)

    def sparkle(t0, base=84, n=4, g=0.16):
        for k in range(n): place(mus, piano(midi(base + (0, 4, 7, 12)[k % 4]), 1.6, g), t0 + k * 0.09, pan=(-0.4 + 0.25 * k))

    # resultado del voto
    place(fx, slap(0.7), 0.1); place(fx, slap(0.6), 0.45); sparkle(0.2, 84, 4, 0.22)
    groove(0.0, at("pero don chelo"), TRIUMPH, 1.4, 0.22, padv=0.12, bright=2400)
    # vendió todo
    place(fx, murmur(at("pero don chelo") - at("mateo bajó"), 0.06), at("mateo bajó"))
    for k in range(5): place(fx, coins(0.18), at("sesenta mil") + 0.3 + k * 0.4)
    place(fx, slap(0.5), at("mateo bajó") + 2.65)
    # don Chelo enojado
    place(mus, pad([midi(m) for m in (38, 44, 50)], at("a las dos") - at("pero don chelo") + 0.3, 0.2, 0.5, 0.18, 600), at("pero don chelo"))
    place(fx, thump(60, 0.5, 0.6), at("se enojó")); place(mus, piano(midi(40), 2.0, 0.3), at("se enojó"))
    # descanso
    for k, m in enumerate((72, 67, 64, 67, 72)): place(mus, piano(midi(m), 2.4, 0.15), at("a las dos") + 0.2 + k * 0.55)
    place(mus, pad([midi(m) for m in (48, 55, 60, 64)], at("lunes") - at("a las dos"), 0.5, 0.4, 0.1, 1000), at("a las dos"))
    # lunes: toc toc
    for k, dt in enumerate((0.0, 0.3)): place(fx, thump(120, 0.12, 0.55), at("golpea") + dt); place(fx, slap(0.25), at("golpea") + dt)
    place(mus, pad([midi(m) for m in (38, 45, 50, 53)], at("primera decisión") - at("lunes") + 0.3, 0.3, 0.6, 0.18, 700), at("lunes"))
    # Barros: golpe dramático
    place(fx, slap(0.8), at("barros") - 0.05); place(fx, thump(45, 0.9, 1.0), at("barros") - 0.05)
    place(mus, piano(midi(38), 3.0, 0.35), at("barros")); place(mus, piano(midi(37), 3.0, 0.3), at("barros") + 0.3)
    place(fx, slap(0.5), at("setecientos")); place(fx, thump(55, 0.6, 0.7), at("setecientos"))
    # barra de progreso
    for tt in np.arange(at("y mateo tiene") + 0.4, at("y mateo tiene") + 1.6, 0.06): place(fx, tick(0.07), tt)
    place(mus, piano(midi(45), 2.5, 0.28), at("doscientos")); place(mus, piano(midi(44), 2.5, 0.25), at("doscientos") + 0.4)
    # decisiones
    for (ta, tb, ka, kb) in ((at("primera decisión"), at("segunda decisión"), at("1a", 1), at("1b")), (at("2a", 1), at("comenta"), at("2a", 1), at("2b"))):
        place(fx, whoosh(0.5, 0.25), ta - 0.1); place(fx, riser(0.6, 0.1), ta - 0.6)
        groove(ta, tb, TENSE, 1.6, 0.2, padv=0.12, bright=1800)
        for tt in np.arange(ta + 0.3, tb - 0.1, 0.5): place(fx, tick(0.12 + 0.1 * (tt - ta) / (tb - ta)), tt)
        for kk in (ka, kb): place(fx, pop(0.28), kk + 0.05); place(fx, whoosh(0.35, 0.14), kk - 0.1)
    # giro
    place(mus, pad([midi(m) for m in (45, 52, 57, 60)], at("2a", 1) - at("segunda decisión") + 0.3, 0.2, 0.5, 0.15, 900), at("segunda decisión"))
    for k in range(3): place(fx, pop(0.15), at("segunda decisión") + 0.3 + k * 0.5)
    # llamada a votar
    groove(at("comenta"), DUR - 0.4, TRIUMPH, 1.4, 0.24, padv=0.13, bright=2600)
    sparkle(at("comenta") + 0.1, 84, 4, 0.22)
    for k, n in (("1a", 2), ("1b", 1), ("2a", 2), ("2b", 1)): place(fx, pop(0.2), at(k, n) + 0.05)

elif EP == "ep16":
    rng = S.rng

    def tick(g=0.18):
        n = int(0.05 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 120) * g).astype(np.float32)

    def slap(g=0.8):
        n = int(0.3 * SR); t = np.arange(n) / SR
        x = S.bp(rng.normal(0, 1, n), 400, 5000) * np.exp(-t * 30) * 1.2 + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14)
        return (x * g).astype(np.float32)

    def ding(g=0.35, f=2093):
        n = int(1.2 * SR); t = np.arange(n) / SR
        return ((np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 4) * g).astype(np.float32)

    def whoosh(d=0.45, g=0.18):
        n = int(d * SR); t = np.arange(n) / SR
        e = np.sin(np.pi * t / d) ** 2
        return (S.bp(rng.normal(0, 1, n), 600, 5000) * e * g).astype(np.float32)

    def riser(d, g=0.12):
        n = int(d * SR); t = np.arange(n) / SR
        f = 200 + 600 * (t / d) ** 2
        return ((np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + S.bp(rng.normal(0, 1, n), 2000, 8000) * 0.6) * (t / d) ** 2 * g).astype(np.float32)

    def pop(g=0.25):
        n = int(0.12 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * (900 - 2400 * t) * t) * np.exp(-t * 30) * g).astype(np.float32)

    def ring(d=0.9, g=0.16):
        n = int(d * SR); t = np.arange(n) / SR
        x = (np.sin(2 * np.pi * 1320 * t) + np.sin(2 * np.pi * 1660 * t)) * (np.sin(2 * np.pi * 22 * t) > 0)
        return (x * np.minimum(1, (d - t) / 0.05) * g).astype(np.float32)

    def notif_snd(g=0.22):
        a_ = ding(g, 1568)[: int(0.3 * SR)]; b_ = ding(g, 2093)
        return np.concatenate([a_, b_]).astype(np.float32)

    def sparkle(t0, base=84, n=4, g=0.16):
        for k in range(n): place(mus, piano(midi(base + (0, 4, 7, 12)[k % 4]), 1.6, g), t0 + k * 0.09, pan=(-0.4 + 0.25 * k))

    # resultado del voto
    place(fx, slap(0.7), 0.1); place(fx, slap(0.6), 0.45); sparkle(0.2, 84, 4, 0.22)
    groove(0.0, at("mateo pidió"), TRIUMPH, 1.4, 0.22, padv=0.12, bright=2400)
    # la rebaja: tensión y alivio
    place(mus, pad([midi(m) for m in (45, 52, 57, 60)], at("aceptó") - at("mateo pidió") + 0.3, 0.3, 0.5, 0.15, 900), at("mateo pidió"))
    for k in range(4): place(fx, tick(0.14), at("mateo pidió") + 0.6 + k * 0.5)
    place(fx, ding(0.28), at("aceptó")); sparkle(at("la meta") + 0.2, 79, 4, 0.18)
    place(mus, pad([midi(m) for m in (48, 55, 60, 64)], at("pero no le") - at("aceptó"), 0.3, 0.4, 0.12, 1400), at("aceptó"))
    place(fx, whoosh(0.4, 0.16), at("la meta") + 1.2)
    # no le gustó nada
    place(fx, thump(55, 0.6, 0.7), at("no le gustó")); place(mus, piano(midi(38), 2.0, 0.32), at("no le gustó"))
    place(fx, slap(0.35), at("nada"))
    # 2x1: fila hasta la esquina
    groove(at("luego"), at("y ahora"), HOPE, 1.3, 0.2, padv=0.1, bright=2300)
    place(fx, murmur(at("y ahora") - at("luego") + 0.4, 0.07), at("luego"))
    place(fx, slap(0.5), at("2x1")); place(fx, whoosh(0.6, 0.14), at("fila"))
    for k in range(5): place(fx, coins(0.18), at("setenta mil") + 0.3 + k * 0.4)
    # ¿mañana también?
    place(mus, pad([midi(m) for m in (40, 47, 52, 55)], at("martes") - at("y ahora"), 0.3, 0.6, 0.16, 700), at("y ahora"))
    place(fx, pop(0.2), at("mañana")); place(fx, pop(0.18), at("mañana") + 0.7)
    # confianza en uno: corazón roto
    for k, m in enumerate((64, 62, 60, 55)): place(mus, piano(midi(m), 2.2, 0.22), at("la confianza") + 0.1 + k * 0.4)
    place(fx, slap(0.45), at("quedó en uno") + 0.3); place(fx, thump(48, 0.7, 0.8), at("quedó en uno") + 0.3)
    # martes: entra la directora
    place(fx, ding(0.3, 2637), at("entra")); place(fx, ding(0.22, 2093), at("entra") + 0.25)
    for k in range(4): place(fx, tick(0.12), at("entra") + 0.5 + k * 0.32)
    place(mus, pad([midi(m) for m in (50, 57, 62, 66)], at("la abuela rosa") - at("martes"), 0.3, 0.5, 0.12, 1500), at("martes"))
    # trescientos panes
    place(fx, slap(0.8), at("trescientos") - 0.05); place(fx, thump(50, 0.8, 0.9), at("trescientos") - 0.05)
    for k in range(10): place(fx, pop(0.12), at("trescientos") + 0.2 + k * 0.11)
    place(fx, riser(0.9, 0.1), at("acto") - 0.4)
    # ojos como platos
    groove(at("la abuela rosa"), at("primera decisión"), TRIUMPH, 1.4, 0.2, padv=0.12, bright=2400)
    place(fx, whoosh(0.3, 0.16), at("como platos") - 0.1); place(fx, ding(0.3, 3136), at("como platos") + 0.05); sparkle(at("como platos") + 0.1, 88, 4, 0.2)
    # decisiones
    for (ta, tb, ka, kb) in ((at("primera decisión"), at("segunda decisión"), at("1a", 1), at("1b")), (at("2a"), at("comenta"), at("2a"), at("2b", 1))):
        place(fx, whoosh(0.5, 0.25), ta - 0.1); place(fx, riser(0.6, 0.1), ta - 0.6)
        groove(ta, tb, TENSE, 1.6, 0.2, padv=0.12, bright=1800)
        for tt in np.arange(ta + 0.3, tb - 0.1, 0.5): place(fx, tick(0.12 + 0.1 * (tt - ta) / (tb - ta)), tt)
        for kk in (ka, kb): place(fx, pop(0.28), kk + 0.05); place(fx, whoosh(0.35, 0.14), kk - 0.1)
    # giro: ¿con qué harina?
    place(mus, pad([midi(m) for m in (45, 52, 57, 60)], at("2a") - at("segunda decisión") + 0.3, 0.2, 0.5, 0.15, 900), at("segunda decisión"))
    for k in range(3): place(fx, pop(0.15), at("segunda decisión") + 0.3 + k * 0.5)
    # llamada a votar
    groove(at("comenta"), DUR - 0.4, TRIUMPH, 1.4, 0.24, padv=0.13, bright=2600)
    sparkle(at("comenta") + 0.1, 84, 4, 0.22)
    for k, n in (("1a", 2), ("1b", 1), ("2a", 1), ("2b", 2)): place(fx, pop(0.2), at(k, n) + 0.05)

mus = reverb(mus, 2.4, 0.3); fx = reverb(fx, 1.2, 0.18)
w = wave.open(f"/tmp/claude-0/brote/k_{EP}/voz.wav"); v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
v = np.pad(v[:NA], (0, max(0, NA - len(v))))
e = np.sqrt(np.convolve(v ** 2, np.ones(4800) / 4800, "same")); e = np.clip(e / 0.04, 0, 1)
e = np.convolve(e, np.ones(9600) / 9600, "same")
mix = mus * (0.55 * (1 - 0.5 * e))[:, None] + fx * 0.8 + np.stack([v, v], 1) * 0.95
fo = int(0.6 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix * 1.05); mix = mix / np.abs(mix).max() * 0.95
o = wave.open(OUT, "wb"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix * 32767).astype(np.int16).tobytes()); o.close()
print("ok", OUT)
