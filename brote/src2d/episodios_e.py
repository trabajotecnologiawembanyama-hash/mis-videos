"""Serie interactiva «20 días» — Día 2: La primera horneada (ganaron 1A y 2A del día 1)."""
import math, random, sys
import skia
from motor import *
import motor as Mo
import escenarios as E
import escenarios_d as ED
import episodios_d as D
import episodios_c as EC2
from escenarios import Cam, cam_move, draw_bg, BW, BH, particles

H_ = sys.modules["__main__"]
XYWH = skia.Rect.MakeXYWH
AMA, GREEN, RED = D.AMA, D.GREEN, D.RED


def A(s, n=0): return H_.at(s, n)
def stage(cv, cam, name): cv.save(); cam.apply(cv); draw_bg(cv, name)
def done(cv): cv.restore()
def ch(*a, **k): return H_.ch(*a, **k)
def shade(*a, **k): return H_.shade(*a, **k)
def walker(*a, **k): return H_.walker(*a, **k)


def noche(cv, a=0.45):
    cv.drawRect(XYWH(0, 0, BW, BH), fill((16, 22, 60), a))


def reloj(cv, x, y, r, hora, T):
    cv.drawCircle(x, y + 6, r, fill((0, 0, 0), 0.3, blur=8))
    cv.drawCircle(x, y, r, fill((250, 246, 236))); cv.drawCircle(x, y, r, stroke((90, 60, 40), r * 0.12))
    for k in range(12):
        a = k * math.pi / 6
        cv.drawLine(x + math.sin(a) * r * 0.78, y - math.cos(a) * r * 0.78, x + math.sin(a) * r * 0.9, y - math.cos(a) * r * 0.9, stroke((60, 50, 44), r * 0.05))
    ah = hora / 12 * 2 * math.pi; am = (T * 0.6) % (2 * math.pi)
    cv.drawLine(x, y, x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5, stroke((30, 30, 34), r * 0.09))
    cv.drawLine(x, y, x + math.sin(am) * r * 0.75, y - math.cos(am) * r * 0.75, stroke((30, 30, 34), r * 0.06))
    cv.drawCircle(x, y, r * 0.08, fill((200, 40, 40)))


def bandeja(cv, x, y, quemado=0.0, n=4, s=1.0):
    rrect(cv, x - 150 * s, y, 300 * s, 22 * s, 6, fill((150, 150, 158)))
    for k in range(n):
        bx = x - 110 * s + k * 74 * s
        ED.marraqueta(cv, bx, y - 14 * s, 0.7 * s, tone=lerp(1.0, 0.18, quemado))


def humo(cv, x, y, T, a=1.0, n=10, spread=120):
    for k in range(n):
        age = (T * 0.6 + k / n) % 1
        cv.drawCircle(x + math.sin(k * 2.3 + T) * spread * age, y - age * 420, 30 + 70 * age, fill((60, 60, 66), a * (1 - age) * 0.7, blur=10))


def cara_roja(cv, info, a):
    hc, hr = info["head"], info["hr"]
    cv.drawCircle(hc[0], hc[1], hr * 0.98, fill((255, 60, 40), 0.55 * a))


def zzz(cv, x, y, T):
    for k in range(3):
        ph = (T * 0.5 + k / 3) % 1
        text_center(cv, "z", x + ph * 60, y - ph * 140, 34 + 26 * ph, (240, 240, 255), (20, 20, 40), 0.06, a=1 - ph, shadow_=False)


def resultado(cv, lt, d, T, ganadoras, sub="¡TÚ DECIDISTE!"):
    """Primeros segundos: resultado del voto de ayer (sin animación de entrada para que el primer fotograma ya lo muestre)."""
    cv.save(); Cam(675, 1500, 1.15).apply(cv); draw_bg(cv, "espiga_calle"); cv.restore()
    cv.drawRect(XYWH(0, 0, W, H), fill((10, 10, 18), 0.6))
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(60, 390, W - 120, 120), 24, 24), fill(AMA))
    text_center(cv, "RESULTADO DEL VOTO", W / 2, 426, 36, (40, 30, 10), None, shadow_=False)
    text_center(cv, sub, W / 2, 474, 50, (20, 20, 24), None, shadow_=False)
    for i, (k, t1, t2) in enumerate(ganadoras):
        ty = 560 + i * 330
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(56, ty + 8, W - 112, 290), 30, 30), fill((0, 0, 0), 0.4, blur=14))
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(50, ty, W - 100, 290), 30, 30), fill((250, 248, 242)))
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(50, ty, W - 100, 290), 30, 30), stroke(GREEN, 8))
        kc = (40, 110, 220) if k.endswith("A") else (220, 70, 60)
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(90, ty + 50, 200, 190), 30, 30), fill(kc))
        text_center(cv, k, 190, ty + 140, 104, (255, 255, 255), None, shadow_=False)
        f = skia.Font(typeface("Inter-Black"), 50)
        for j, ln in enumerate((t1, t2)):
            fit = min(1, 560 / f.measureText(ln))
            cv.drawString(ln, 330, ty + 120 + j * 62, skia.Font(typeface("Inter-Black"), 50 * fit), fill((24, 24, 30)))
        # sello GANÓ
        st = ease_out((lt - 0.12 - i * 0.35) / 0.18)
        if st > 0:
            cv.save(); cv.translate(W - 190, ty + 70); cv.rotate(-14); s_ = 1.6 - 0.6 * st; cv.scale(s_, s_)
            cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-110, -40, 220, 80), 12, 12), stroke(GREEN, 9, st))
            text_center(cv, "GANÓ", 0, -4, 56, GREEN, None, a=st, shadow_=False)
            cv.restore()
    D_conf = random.Random(4)
    for k in range(50):
        x = D_conf.uniform(60, W - 60) + math.sin(T * 3 + k) * 20; y = 330 + ((T * D_conf.uniform(200, 360)) + D_conf.uniform(0, 1500)) % 1500
        cv.save(); cv.translate(x, y); cv.rotate(T * 200 + k * 30)
        cv.drawRect(XYWH(-9, -5, 18, 10), fill([AMA, GREEN, (255, 255, 255), RED, (70, 130, 220)][k % 5]))
        cv.restore()


def cta(cv, lt, d, T, bgname="espiga_interior", center=(760, 1500)):
    cam = cam_move(lt, d, (center[0], center[1], 1.35), (center[0], center[1] + 20, 1.45)); stage(cv, cam, bgname)
    wv = math.sin(T * 8)
    ch(cv, ABUELA, dict(STAND, af=(150 + 15 * wv, 10), mood="happy"), 560, 1860, S=560, face=1, T=T, seed=113, persp_on=False)
    ch(cv, MATEO, dict(STAND, af=(160 - 15 * wv, 0), mood="happy", look=(0, 0)), 820, 1870, S=560, face=-1, T=T, seed=111, persp_on=False)
    done(cv)
    cv.drawRect(XYWH(0, 0, W, H), fill((10, 10, 18), 0.55 * ease_out(lt / 0.3)))
    a = ease_out((lt - 0.1) / 0.35)
    cv.save(); cv.translate(W / 2, 760); cv.scale(0.85 + 0.15 * a, 0.85 + 0.15 * a)
    text_center(cv, "¿QUÉ HACE MATEO?", 0, -150, 76, AMA, (17, 17, 17), 0.08, a=a)
    text_center(cv, "COMENTA TU VOTO", 0, -60, 54, (255, 255, 255), (17, 17, 17), 0.08, a=a)
    for i, (k1, k2) in enumerate((("1A", "1B"), ("2A", "2B"))):
        y = 40 + i * 140
        for j, k in enumerate((k1, k2)):
            pulse = 1 + 0.06 * max(0, math.sin(T * 6 + i * 1.5 + j * 0.8))
            x = -150 + j * 300
            kc = (40, 110, 220) if k.endswith("A") else (220, 70, 60)
            cv.save(); cv.translate(x, y); cv.scale(pulse, pulse)
            cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-120, -55, 240, 110), 26, 26), fill(kc, a))
            text_center(cv, k, 0, -4, 80, (255, 255, 255), None, a=a, shadow_=False)
            cv.restore()
        text_center(cv, "o", 0, y - 4, 44, (255, 255, 255), None, a=a)
    text_center(cv, "Si nadie vota, gana la A", 0, 350, 38, (230, 230, 240), (17, 17, 17), 0.06, a=a)
    text_center(cv, "MAÑANA: EL RESULTADO", 0, 420, 44, AMA, (17, 17, 17), 0.08, a=a)
    cv.restore()
    bob = 18 * math.sin(T * 7)
    cv.save(); cv.translate(930, 1250 + bob); cv.rotate(20)
    cv.drawPath(path([(-22, -90), (22, -90), (22, 0), (56, 0), (0, 70), (-56, 0), (-22, 0)]), fill(AMA, a))
    cv.restore()


# ============================================================ DÍA 2 — La primera horneada
def ep12():
    H_.SUB_COLOR = AMA; H_.KEY_Y = 470; H_.FADE_IN = False
    S = []
    t_col, t_lucho = A("mateo vendió"), A("y aceptó")
    t_30 = A("treinta mil") + 0.2; t_agot = A("agotado"); t_100 = A("cien mil") + 0.2

    def overlay(cv, T):
        st = D.STATE
        st["day"] = 2; st["goal"] = 1500000
        c1 = ease_out((T - t_30) / 0.8) if T > t_30 else 0
        c2 = ease_out((T - t_100) / 0.8) if T > t_100 else 0
        st["cash"] = 30000 * c1 + 100000 * c2
        st["energy"] = 4 if T > t_agot else 5
        st["trust"] = 2 if T > t_100 + 0.3 else 3
        f_cash = clamp(1 - abs(T - t_100 - 0.5) / 0.8) * 0  # sin destello rojo: es ingreso
        D.hud(cv, T, flash_cash=0.0, pulse_trust=clamp(1 - abs(T - t_100 - 0.6) / 0.7))
        # destellos de cambio de estadística
        for tt, txt, col, y in ((t_30, "+$30.000", GREEN, 180), (t_agot, "−1 ⚡", RED, 300), (t_100, "+$100.000", GREEN, 180), (t_100 + 0.3, "−1 ❤", RED, 250)):
            u = T - tt
            if 0 < u < 1.3:
                a = min(1, u / 0.15) * clamp((1.3 - u) / 0.4)
                text_center(cv, txt, 600, y - 40 * u, 52, col, (17, 17, 17), 0.08, a=a, font="Inter-Black")
    H_.OVERLAY = overlay

    # 1. resultado del voto
    def s1(cv, lt, d, T):
        resultado(cv, lt, d, T, [("1A", "PUERTA DEL", "COLEGIO"), ("2A", "PRÉSTAMO DEL", "TÍO LUCHO")])
    S.append((0.0, s1))

    # 2. consecuencia 1A: recreo, fila de estudiantes; Mateo termina agotado
    def s2(cv, lt, d, T):
        ta = t_agot - t_col
        cam = cam_move(lt, d, (720, 1600, 1.45), (760, 1640, 1.75)); stage(cv, cam, "colegio_puerta")
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(520, 1720, 300, 26), 6, 6), fill((150, 104, 66)))
        for px in (540, 790): cv.drawRect(XYWH(px, 1744, 16, 160), fill((120, 82, 50)))
        n_left = max(0, 6 - int(lt * 2.2))
        for k in range(n_left): ED.marraqueta(cv, 560 + (k % 3) * 70, 1704 - (k // 3) * 26, 0.6)
        for k in range(4):
            x = 920 + k * 130 - min(lt * 60, 120)
            j = abs(math.sin(T * 4 + k)) * 6
            ch(cv, Mo.KIDS[k % 5], dict(STAND, af=(80 if k == 0 else 10, 30), mood="happy", look=(-0.9, 0)), x, 1920 - j, S=540, face=-1, T=T, seed=120 + k, persp_on=False)
        tired = lt > ta
        p = dict(STAND, af=(80, 30), mood="happy", look=(0.9, 0)) if not tired else dict(SAD_STAND, lean=18, head=22, mood="worried", look=(0.4, 0.8))
        ch(cv, MATEO, p, 440, 1920, S=560, face=1, T=T, seed=111, persp_on=False)
        if not tired:
            for k in range(3):
                u = ((lt * 1.6) + k / 3) % 1
                D.coin(cv, lerp(900, 640, u), 1500 - 120 * math.sin(math.pi * u), 16)
        else:
            text_center(cv, "UF...", 430, 1330, 60, (255, 255, 255), (30, 30, 40), 0.08, a=clamp((lt - ta) / 0.3))
            for k in range(3): cv.drawOval(XYWH(380 + k * 40, 1400 + ((T * 70 + k * 30) % 60), 12, 18), fill((140, 200, 255), 0.85))
        done(cv)
    S.append((t_col, s2))

    # 3. consecuencia 2A: el préstamo del tío Lucho, escondido en la mochila
    def s3(cv, lt, d, T):
        cam = cam_move(lt, d, (600, 1500, 1.5), (560, 1480, 1.7)); stage(cv, cam, "espiga_calle")
        cv.save(); cv.clipRect(XYWH(300, 1250, 420, 300))
        H_.silhouette_begin(cv); ch(cv, ABUELA, dict(STAND, mood="kind"), 420, 1640, S=420, face=1, T=T, seed=113, persp_on=False); H_.silhouette_end(cv, (90, 60, 40), 0.55)
        cv.restore()
        give = lt < d * 0.45
        ch(cv, TIO_LUCHO, dict(STAND, af=(95 if give else 30, 20 if give else 150), mood="smug", look=(0.9, 0)), 330, 1860, S=540, face=1, T=T, seed=140, persp_on=False,
           ex=dict(hand_item=(lambda c, h: D.billetes(c, h, 4, T)) if give else None))
        hide = ease((lt - d * 0.45) / 0.6)
        p = dict(STAND, af=(70, 40), look=(-0.9, 0), mood="surprised") if give else dict(STAND, af=(lerp(70, -40, hide), lerp(40, 70, hide)), head=-6, look=(-0.6, -0.5), mood="worried")
        info = ch(cv, MATEO, p, 640, 1870, S=560, face=-1, T=T, seed=111, persp_on=False)
        if not give and hide < 0.9: D.billetes(cv, info["hand_f"], 3, T)
        if not give:
            text_center(cv, "¡SHH!", 330, 1240, 64, (255, 255, 255), (30, 30, 40), 0.08, a=clamp((lt - d * 0.5) / 0.3))
        done(cv)
    S.append((t_lucho, s3))

    # 4. ciento treinta mil... y un secreto
    def s4(cv, lt, d, T):
        cam = cam_move(lt, d, (640, 1440, 1.9), (660, 1420, 2.3)); stage(cv, cam, "espiga_interior")
        noche(cv, 0.35)
        ch(cv, ABUELA, dict(STAND, lean=14, af=(70 + 10 * math.sin(T * 6), 30), ab=(60, 40), head=10, look=(-0.6, 0.8), mood="kind"), 320, 1830, S=600, face=1, T=T, seed=113, persp_on=False)
        ED.mostrador(cv, 60, 560, 1700)
        info = ch(cv, MATEO, dict(STAND, lean=10, af=(60, 70), ab=(50, 60), head=16, look=(0.5, 0.9), mood="worried"), 820, 1860, S=600, face=-1, T=T, seed=111, persp_on=False)
        h = info["hand_f"]
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(h[0] - 70, h[1] - 10, 140, 110), 26, 26), fill((140, 144, 152)))     # mochila abierta
        D.billetes(cv, (h[0] - 10, h[1] + 10), 3, T)
        done(cv)
    S.append((A("ahora tiene"), s4))

    # 5. cuatro de la mañana: 200 panes
    def s5(cv, lt, d, T):
        cam = cam_move(lt, d, (640, 1460, 1.25), (640, 1440, 1.45)); stage(cv, cam, "espiga_interior")
        noche(cv, 0.42)
        cv.drawCircle(1040, 1450, 500, rad((1040, 1450), 500, [(255, 160, 70, 0.35), (255, 160, 70, 0.0)]))
        reloj(cv, 930, 800, 80, 4, T)
        w1, w2 = math.sin(T * 6), math.sin(T * 6 + 1.5)
        ch(cv, ABUELA, dict(STAND, lean=14, af=(70 + 12 * w1, 30), ab=(60 - 12 * w1, 40), head=10, look=(0.6, 0.8), mood="kind"), 300, 1830, S=600, face=1, T=T, seed=113, persp_on=False)
        ch(cv, MATEO, dict(STAND, lean=14, af=(70 + 12 * w2, 30), ab=(60 - 12 * w2, 40), head=10, look=(-0.6, 0.8), mood="focused"), 760, 1840, S=600, face=-1, T=T, seed=111, persp_on=False)
        ED.mostrador(cv, 60, 1000, 1700)
        D.masa(cv, 420, 1676, T); D.masa(cv, 640, 1676, T)
        bandeja(cv, 860, 1650, 0.0, 3, 0.8)
        particles(cv, T, 50, 11, (255, 252, 244), (100, 1200, 1100, 500), 25, (2, 5), 0.7)
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(810, 900, 240, 70), 14, 14), fill((14, 14, 20), 0.8))
        text_center(cv, "4:00 AM", 930, 932, 44, AMA, None, shadow_=False)
        done(cv)
    S.append((A("cuatro de"), s5))

    # 6. huele a quemado: una bandeja negra
    def s6(cv, lt, d, T):
        sh = 10 * max(0, 1 - lt / 0.5)
        cam = cam_move(lt, d, (980, 1480, 1.7), (940, 1500, 1.9)); cam.cx += math.sin(T * 60) * sh
        stage(cv, cam, "espiga_interior")
        noche(cv, 0.35)
        humo(cv, 1040, 1420, T, 1.0)
        pull = ease_out((lt - 0.5) / 0.6)
        info = ch(cv, MATEO, dict(STAND, lean=-8, af=(95, 0), ab=(80, 10), head=-4, look=(0.8, 0.0), mood="surprised"), lerp(840, 760, pull), 1860, S=600, face=1, T=T, seed=111, persp_on=False)
        bx = info["hand_f"][0] + 120
        bandeja(cv, bx, info["hand_f"][1] - 10, 1.0, 4, 0.9)
        humo(cv, bx, info["hand_f"][1] - 30, T * 1.3, 0.8, 6, 50)
        done(cv)
    S.append((A("de pronto"), s6))

    # 7. la abuela se ríe: «así aprendemos»
    def s7(cv, lt, d, T):
        cam = cam_move(lt, d, (560, 1460, 1.6), (580, 1440, 1.85)); stage(cv, cam, "espiga_interior")
        noche(cv, 0.3)
        j = math.sin(T * 12)
        ch(cv, ABUELA, dict(STAND, lean=-6 + 5 * j, ab=(60, 70), af=(55, 75), head=-12, mood="happy", look=(0.8, -0.2)), 420, 1840, S=600, face=1, T=T, seed=113, persp_on=False)
        sm = lt > d * 0.35
        info = ch(cv, MATEO, dict(STAND, af=(70, 30), ab=(60, 30), look=(-0.8, 0), mood="happy" if sm else "worried"), 780, 1850, S=600, face=-1, T=T, seed=111, persp_on=False,
                  ex=dict(blush=sm))
        bandeja(cv, info["hand_f"][0] - 60, info["hand_f"][1] - 6, 1.0, 4, 0.8)
        for k in range(3): EC2.onomatopeya(cv, "JA", 300 + k * 70, 1240 - k * 40, (lt - 0.2 - k * 0.3) % 1.2, 64)
        particles(cv, T, 30, 13, (255, 252, 244), (200, 1200, 900, 500), 25, (2, 5), 0.6)
        done(cv)
    S.append((A("pero la abuela"), s7))

    # --- viñetas
    def v_clasica(cv, T):
        ch(cv, MATEO, dict(HOLD, mood="happy", look=(0.9, 0)), 520, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        ED.mostrador(cv, 380, 900, 1700); bandeja(cv, 720, 1676, 0.0, 4, 0.9)
        for k in range(3):
            r = 18 * max(0, math.sin(T * 5 + k * 2)); x, y = 640 + k * 80, 1580
            cv.drawLine(x - r, y, x + r, y, stroke((255, 255, 255), 5)); cv.drawLine(x, y - r, x, y + r, stroke((255, 255, 255), 5))

    def v_merken(cv, T):
        info = ch(cv, Mo.NEIGHBORS[4], dict(STAND, af=(150, 20), ab=(120, 30), lean=-6, mood="surprised", look=(0, -0.3)), 640, 1880, S=600, face=1, T=T, seed=160, persp_on=False)
        cara_roja(cv, info, 0.6 + 0.4 * abs(math.sin(T * 3)))
        hc = info["head"]
        for k in range(4):
            age = (T * 0.8 + k / 4) % 1
            cv.drawCircle(hc[0] - 60 + k * 40, hc[1] - 100 - age * 160, 14 + 20 * age, fill((255, 255, 255), 0.6 * (1 - age), blur=6))
        ED.marraqueta(cv, info["hand_f"][0] + 20, info["hand_f"][1] - 10, 0.8, tone=0.85)
        for k in range(6): cv.drawCircle(info["hand_f"][0] + 10 + (k % 3) * 12, info["hand_f"][1] - 18 + (k // 3) * 8, 3, fill((200, 30, 20)))

    def v_dormir(cv, T):
        for k, (sx, sy) in enumerate(((560, 1800), (700, 1820))):
            rrect(cv, sx - 90, sy - 120, 180, 160, 50, lin((0, sy - 120), (0, sy + 40), [(246, 240, 226), (214, 206, 190)]))
        cv.save(); cv.translate(560, 1690); cv.rotate(-80)
        Mo.draw_char(cv, MATEO, dict(STAND, blink=1, mood="neutral", ab=(20, 30), af=(30, 20)), 0, 0, 560, 1, T)
        cv.restore()
        zzz(cv, 500, 1450, T)

    def v_amasar(cv, T):
        w = math.sin(T * 7)
        ch(cv, MATEO, dict(STAND, lean=14, af=(70 + 12 * w, 30), ab=(60 - 12 * w, 40), head=10, look=(0.6, 0.8), mood="determined"), 560, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        ED.mostrador(cv, 380, 960, 1720); D.masa(cv, 760, 1696, T)
        reloj(cv, 820, 1360, 70, 3, T)
        cv.drawRect(XYWH(0, 0, BW, BH), fill((16, 22, 60), 0.3))

    D1 = [dict(key="1A", title=["MARRAQUETA", "CLÁSICA"], fx=[("$", "+40.000", True), ("e", "−1", False)],
               bg="espiga_interior", center=(640, 1640), z=0.75, draw=v_clasica),
          dict(key="1B", title=["PAN CON", "MERKÉN"], fx=[("$", "+70.000", True), ("e", "−2", False)],
               bg="espiga_calle", center=(640, 1520), z=0.75, draw=v_merken)]
    D2 = [dict(key="2A", title=["DORMIR", "5 HORAS"], fx=[("e", "+2", True)],
               bg="espiga_interior", center=(620, 1680), z=0.75, draw=v_dormir),
          dict(key="2B", title=["SEGUIR", "AMASANDO"], fx=[("$", "+30.000", True), ("e", "−2", False)],
               bg="espiga_interior", center=(640, 1640), z=0.75, draw=v_amasar)]

    def s8(cv, lt, d, T):
        t0 = A("primera decisión")
        D.decision(cv, lt, d, T, 1, "¿QUÉ PAN VENDEN HOY?", D1, A("1a", 1) - t0, A("1b") - t0, "espiga_interior")
    S.append((A("primera decisión"), s8))

    # 9. giro: ya son las 3 a.m.
    def s9(cv, lt, d, T):
        cam = cam_move(lt, d, (640, 1400, 1.5), (640, 1340, 1.9)); stage(cv, cam, "espiga_interior")
        noche(cv, 0.5)
        reloj(cv, 640, 980, 140, 3, T * 4)
        yawn = abs(math.sin(T * 1.6))
        ch(cv, MATEO, dict(STAND, lean=16, head=24 * yawn, af=(60, 70), ab=(50, 60), look=(0.4, 0.8), mood="worried"), 620, 1860, S=600, face=1, T=T, seed=111, persp_on=False,
           ex=dict(blink=yawn))
        ED.mostrador(cv, 260, 1000, 1720); D.masa(cv, 820, 1696, T, 0)
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(520, 1170, 240, 70), 14, 14), fill((14, 14, 20), 0.8))
        text_center(cv, "3:00 AM", 640, 1202, 44, RED, None, shadow_=False)
        done(cv)
    S.append((A("segunda decisión"), s9))

    def s10(cv, lt, d, T):
        t0 = A("2a", 1)
        D.decision(cv, lt, d, T, 2, "¿CUÁNTO DESCANSA?", D2, 0.05, A("2b") - t0, "espiga_interior")
    S.append((A("2a", 1), s10))

    def s11(cv, lt, d, T):
        cta(cv, lt, d, T)
    S.append((A("comenta"), s11))
    texts = [("UN SECRETO", A("y un secreto"), A("cuatro de") - 0.1), ("¡QUEMADO!", A("huele"), A("pero la abuela") - 0.1),
             ("«ASÍ APRENDEMOS»", A("así aprendemos"), A("primera decisión") - 0.1)]
    return S, texts
