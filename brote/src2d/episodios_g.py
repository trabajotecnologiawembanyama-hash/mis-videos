"""Serie interactiva «20 días» — Día 4: La feria (ganaron 1B y 2B del día 3)."""
import math, random, sys
import skia
from motor import *
import motor as Mo
import escenarios as E
import escenarios_d as ED
import episodios_d as D
import episodios_e as EE
import episodios_f as EF
import episodios_b as EB
import episodios_c as EC2
from escenarios import Cam, cam_move, draw_bg, BW, BH, particles

H_ = sys.modules["__main__"]
XYWH = skia.Rect.MakeXYWH
AMA, GREEN, RED = D.AMA, D.GREEN, D.RED

DON_CHELO = dict(hair="short", hair_col=(34, 26, 22), moustache=(34, 26, 22), shirt=(196, 64, 54), shirt2=(156, 48, 42), pants=(52, 52, 62),
                 shoe=(44, 32, 26), apron=(246, 242, 232), belly=1.4, h=1.32)


def A(s, n=0): return H_.at(s, n)
def stage(cv, cam, name): cv.save(); cam.apply(cv); draw_bg(cv, name)
def done(cv): cv.restore()
def ch(*a, **k): return H_.ch(*a, **k)


def cartel(cv, x, y, w, h, lines, col=(250, 246, 236), ink=(60, 36, 24), sizes=None, rot=0.0):
    cv.save(); cv.translate(x, y); cv.rotate(rot)
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-w / 2 + 6, -h / 2 + 8, w, h), 10, 10), fill((0, 0, 0), 0.3, blur=6))
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-w / 2, -h / 2, w, h), 10, 10), fill(col))
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-w / 2, -h / 2, w, h), 10, 10), stroke(ink, 4, 0.6))
    sizes = sizes or [h * 0.42] * len(lines)
    tot = sum(sizes) * 1.1; yy = -tot / 2
    for ln, sz in zip(lines, sizes):
        text_center(cv, ln, 0, yy + sz * 0.55, sz, ink, None, shadow_=False); yy += sz * 1.1
    cv.restore()


def canasto(cv, x, y, n=3, s=1.0):
    cv.drawOval(XYWH(x - 80 * s, y - 30 * s, 160 * s, 60 * s), fill((150, 104, 56)))
    for k in range(n): ED.marraqueta(cv, x - 44 * s + k * 44 * s, y - 26 * s - (k % 2) * 10 * s, 0.6 * s)
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(x - 84 * s, y - 6 * s, 168 * s, 40 * s), 18 * s, 18 * s), fill((176, 124, 68)))
    for k in range(5): cv.drawLine(x - 70 * s + k * 35 * s, y - 2 * s, x - 70 * s + k * 35 * s, y + 30 * s, stroke((130, 86, 44), 3))


def puesto_fondo(cv, x0, x1, top, col, letrero, big=False):
    for px in (x0 + 10, x1 - 26): cv.drawRect(XYWH(px, top - 600, 16, 620), fill((120, 88, 60)))
    y1 = top - 600
    cv.drawPath(path([(x0 - 30, y1 + 120), (x1 + 30, y1 + 120), (x1 - 10, y1), (x0 + 10, y1)]), fill(col))
    n = 10 if not big else 14
    for k in range(0, n, 2):
        w = (x1 - x0 + 60) / n; wa = (x1 - x0 - 20) / n
        cv.drawPath(path([(x0 - 30 + k * w, y1 + 120), (x0 - 30 + (k + 1) * w, y1 + 120), (x0 + 10 + (k + 1) * wa, y1), (x0 + 10 + k * wa, y1)]), fill((250, 246, 236)))
    for k in range(n):
        w = (x1 - x0 + 60) / n
        cv.drawCircle(x0 - 30 + (k + 0.5) * w, y1 + 122, w / 2, fill(col if k % 2 else (250, 246, 236)))
    if letrero: letrero(cv, (x0 + x1) / 2, y1 + 220)


def puesto_frente(cv, x0, x1, top, col, panes):
    rrect(cv, x0, top, x1 - x0, 30, 6, fill((130, 92, 60)))
    cv.drawRect(XYWH(x0 + 10, top + 26, x1 - x0 - 20, 1900 - top - 26), fill(tuple(int(v * 0.8) for v in col)))
    for px in (x0 + 24, x1 - 40): cv.drawRect(XYWH(px, 1880, 16, 40), fill((110, 80, 54)))
    for k in range(6): cv.drawLine(x0 + 40 + k * (x1 - x0 - 80) / 5, top + 34, x0 + 40 + k * (x1 - x0 - 80) / 5, top + 400, stroke((0, 0, 0), 3, 0.1))
    for (bx, n) in panes: canasto(cv, bx, top - 4, n, 1.0)


def puesto_mateo(cv, back, T=0.0):
    x0, x1, top = 150, 600, 1690
    if back:
        puesto_fondo(cv, x0, x1, top, (52, 168, 88), lambda c, x, y: cartel(c, x, y, 330, 110, ["LA ESPIGA", "pan de la abuela Rosa"], sizes=[46, 24]))
    else:
        puesto_frente(cv, x0, x1, top, (52, 168, 88), [(270, 3), (470, 3)])


def puesto_chelo(cv, back, T=0.0):
    x0, x1, top = 680, 1330, 1690
    if back:
        puesto_fondo(cv, x0, x1, top, (196, 64, 54), lambda c, x, y: cartel(c, x, y, 470, 130, ["DON CHELO", "EL REY DEL PAN · DESDE 1980"], col=(255, 214, 90), sizes=[60, 24]), big=True)
        for k in range(5):
            for j in range(3 - k % 2): ED.marraqueta(cv, 760 + k * 120 + j * 30, top - 260 - j * 26, 0.62)
        cv.drawRect(XYWH(720, top - 230, 580, 14), fill((120, 88, 60)))
    else:
        puesto_frente(cv, x0, x1, top, (196, 64, 54), [(780, 4), (960, 5), (1140, 4)])


def gota(cv, x, y, T, k=0):
    cv.drawOval(XYWH(x, y + ((T * 70 + k * 30) % 60), 12, 18), fill((140, 200, 255), 0.85))


def float_stat(cv, T, tt, txt, col, y, icon=None):
    u = T - tt
    if not (0 < u < 1.3): return
    a = min(1, u / 0.15) * clamp((1.3 - u) / 0.4)
    text_center(cv, txt, 600, y - 40 * u, 52, col, (17, 17, 17), 0.08, a=a, font="Inter-Black")
    if icon:
        ix = 600 + skia.Font(typeface("Inter-Black"), 52).measureText(txt) / 2 + 36
        if icon == "h": D.heart(cv, ix, y - 40 * u - 4, 22, (255, 70, 90), a)
        else: D.bolt(cv, ix, y - 40 * u, 28, AMA, a)


def resena(cv, x, y, a, T, t_star):
    if a <= 0: return
    cv.save(); cv.translate(x, y + (1 - ease_out(a)) * 200)
    w, h = 820, 330
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-w / 2 + 8, -h / 2 + 12, w, h), 34, 34), fill((0, 0, 0), 0.35 * a, blur=14))
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-w / 2, -h / 2, w, h), 34, 34), fill((255, 255, 255), a))
    cv.drawCircle(-w / 2 + 80, -h / 2 + 80, 44, fill((120, 170, 230), a))
    text_center(cv, "M", -w / 2 + 80, -h / 2 + 80, 50, (255, 255, 255), None, a=a, shadow_=False)
    cv.drawString("Marta, vecina", -w / 2 + 150, -h / 2 + 72, skia.Font(typeface("Inter-Black"), 40), fill((24, 24, 30), a))
    cv.drawString("Reseña de La Espiga", -w / 2 + 150, -h / 2 + 112, skia.Font(typeface("Inter-Bold"), 28), fill((120, 120, 130), a))
    for k in range(5):
        p = clamp((T - t_star - k * 0.16) / 0.2)
        EF.star5(cv, -w / 2 + 90 + k * 92, 20, 40 * (0.4 + 0.6 * ease_out(p)) * (1 + 0.25 * max(0, 1 - abs(p - 0.8) / 0.2)), a=a * p)
    text_center(cv, "«¡El mejor pan del barrio!»", 0, 112, 44, (40, 40, 48), None, font="Inter-Black", a=a, shadow_=False)
    cv.restore()


# ============================================================ DÍA 4 — La feria
def ep14():
    H_.SUB_COLOR = AMA; H_.KEY_Y = 470; H_.FADE_IN = False
    S = []
    t_45 = A("cuarenta y cinco") + 0.3; t_est = A("cinco estrellas") + 0.2; t_20 = A("veinte mil") + 0.3; t_conf = A("confía más") + 0.1
    t_quien = A("y tú")

    def overlay(cv, T):
        st = D.STATE
        st["day"] = 4; st["goal"] = 1500000; st["energy"] = 5
        c = 170000 + 45000 * (ease_out((T - t_45) / 0.8) if T > t_45 else 0) - 20000 * (ease_out((T - t_20) / 0.6) if T > t_20 else 0)
        st["cash"] = c
        st["trust"] = 2 + (1 if T > t_est else 0) + (1 if T > t_conf else 0)
        D.hud(cv, T, flash_cash=clamp(1 - abs(T - t_20 - 0.4) / 0.5), pulse_trust=max(clamp(1 - abs(T - t_est - 0.5) / 0.6), clamp(1 - abs(T - t_conf - 0.5) / 0.6)))
        float_stat(cv, T, t_45, "+$45.000", GREEN, 180)
        float_stat(cv, T, t_est, "+1", GREEN, 250, "h")
        float_stat(cv, T, t_20, "−$20.000", RED, 180)
        float_stat(cv, T, t_conf, "+1", GREEN, 250, "h")
    H_.OVERLAY = overlay

    # 1. resultado del voto
    def s1(cv, lt, d, T):
        EE.resultado(cv, lt, d, T, [("1B", "SOLO 6,", "PERFECTOS"), ("2B", "PAGARLE", "A VALE")])
    S.append((0.0, s1))

    # 2. consecuencia 1B: seis entregas perfectas
    def s2(cv, lt, d, T):
        cam = cam_move(lt, d, (640, 1520, 1.45), (660, 1500, 1.7)); stage(cv, cam, "espiga_calle")
        give = ease((lt - 0.6) / 0.6)
        ch(cv, Mo.NEIGHBORS[2], dict(STAND, af=(lerp(20, 85, give), 30), ab=(30, 30), mood="happy", look=(-0.9, 0)), 900, 1880, S=590, face=-1, T=T, seed=161, persp_on=False)
        info = ch(cv, MATEO, dict(STAND, af=(85, 25), ab=(80, 30), mood="happy", look=(0.9, 0)), 520, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        h = info["hand_f"]
        EF.caja_pan(cv, lerp(h[0] + 40, 760, give), h[1] + 10, 0.9)
        for k in range(6):
            x, y = 220 + k * 80, 1880
            EF.caja_pan(cv, 260, 1880 - k * 64, 0.85) if k < 5 - int(lt * 1.2) else None
        # contador 6/6 con visto bueno
        n = min(6, 1 + int(lt * 1.6))
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(470, 1170, 340, 110), 55, 55), fill((14, 14, 20), 0.82))
        text_center(cv, f"{n}/6", 600, 1226, 62, (255, 255, 255), None, shadow_=False)
        cv.drawCircle(740, 1225, 34, fill(GREEN))
        cv.drawPath(path([(722, 1226), (736, 1242), (760, 1210)], False), stroke((255, 255, 255), 8))
        if T > t_45 - 0.3:
            for k in range(4):
                u = ((lt * 1.4) + k / 4) % 1
                D.coin(cv, lerp(860, 600, u), 1600 - 90 * math.sin(math.pi * u), 18)
        done(cv)
    S.append((A("mateo entregó"), s2))

    # 3. cinco estrellas
    def s3(cv, lt, d, T):
        cam = cam_move(lt, d, (700, 1520, 1.5), (700, 1500, 1.6)); stage(cv, cam, "espiga_calle")
        ch(cv, Mo.NEIGHBORS[2], dict(STAND, af=(110, -10), ab=(30, 30), mood="happy", look=(0.3, 0.4)), 700, 1880, S=600, face=1, T=T, seed=161, persp_on=False,
           ex=dict(hand_item=D.telefono))
        done(cv)
        cv.drawRect(XYWH(0, 0, W, H), fill((10, 10, 18), 0.35))
        resena(cv, W / 2, 1110, ease_out(lt / 0.3), T, t_est - 0.15)
    S.append((A("y una clienta"), s3))

    # 4. consecuencia 2B: Vale embala cajas como un rayo
    def s4(cv, lt, d, T):
        cam = cam_move(lt, d, (680, 1540, 1.45), (680, 1520, 1.65)); stage(cv, cam, "espiga_interior")
        pay = lt < (t_20 - A("además")) + 0.6
        w = math.sin(T * 16)
        ch(cv, Mo.VALE, dict(STAND, lean=10, af=(70 + 25 * w, 40), ab=(60 - 25 * w, 40), mood="happy", look=(0.6, 0.6)), 820, 1860, S=590, face=-1, T=T, seed=150, persp_on=False)
        info = ch(cv, MATEO, dict(STAND, af=(90 if pay else 40, 10 if pay else 120), mood="happy", look=(0.9, 0)), 420, 1860, S=600, face=1, T=T, seed=111, persp_on=False,
                  ex=dict(hand_item=(lambda c, h: D.billetes(c, h, 2, T)) if pay else None))
        ED.mostrador(cv, 620, 1150, 1700)
        nb = min(7, int(max(0, lt - 0.3) * 3.2))
        for k in range(nb): EF.caja_pan(cv, 1060, 1690 - k * 66, 0.9)
        u = (lt * 3.2) % 1
        EF.caja_pan(cv, lerp(760, 1060, u), 1690 - nb * 66 - 80 * math.sin(math.pi * u), 0.9)
        for k in range(5):
            yy = 1300 + k * 70; xx = 640 + ((T * 900 + k * 130) % 500)
            cv.drawLine(xx, yy, xx + 90, yy, stroke((255, 255, 255), 6, 0.6))
        if lt > (A("como un") - A("además")):
            text_center(cv, "¡ZAS!", 900, 1180, 70, AMA, (30, 30, 40), 0.08, a=clamp((lt - (A("como un") - A("además"))) / 0.2))
        done(cv)
    S.append((A("además"), s4))

    # 5. el barrio confía más
    def s5(cv, lt, d, T):
        cam = cam_move(lt, d, (675, 1500, 1.25), (675, 1480, 1.4)); stage(cv, cam, "espiga_calle")
        ch(cv, ABUELA, dict(STAND, af=(150, 10), mood="happy"), 560, 1860, S=580, face=1, T=T, seed=113, persp_on=False)
        ch(cv, MATEO, dict(STAND, af=(150, -10), mood="happy"), 760, 1870, S=600, face=-1, T=T, seed=111, persp_on=False)
        for k, x in enumerate((260, 1060, 1200)):
            wv = math.sin(T * 6 + k)
            ch(cv, Mo.NEIGHBORS[k], dict(STAND, af=(150 + 12 * wv, 10), mood="happy", look=(-0.8 if x > 700 else 0.8, 0)), x, 1900, S=560, face=-1 if x > 700 else 1, T=T, seed=180 + k, persp_on=False)
        for k in range(8):
            u = (T * 0.45 + k / 8) % 1
            D.heart(cv, 300 + k * 110 + math.sin(T * 2 + k) * 30, 1500 - u * 500, 18, (255, 80, 110), 1 - u)
        done(cv)
    S.append((A("ahora el barrio"), s5))

    # 6. domingo: feria libre
    def s6(cv, lt, d, T):
        cam = cam_move(lt, d, (675, 1350, 1.0), (675, 1400, 1.12)); stage(cv, cam, "feria")
        for k in range(4):
            x0 = -200 + k * 120; v = 170 + k * 25
            x = (x0 + lt * v) % 1700 - 150
            ch(cv, Mo.NEIGHBORS[(k + 1) % 5], H_.walker(T, 0, 0, 1, 10)[0] if False else dict(STAND, lb=(20 * math.sin(T * 8 + k), 0), lf=(-20 * math.sin(T * 8 + k), 0), mood="happy"),
               x, 1980 + (k % 2) * 60, S=560, face=1, T=T, seed=190 + k, persp_on=False)
        done(cv)
        a = ease_out((lt - 0.1) / 0.3)
        cv.save(); cv.translate(W / 2, 760); cv.rotate(-3); cv.scale(0.8 + 0.2 * a, 0.8 + 0.2 * a)
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-330, -100, 660, 200), 30, 30), fill((0, 0, 0), 0.35 * a, blur=12))
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-330, -110, 660, 200), 30, 30), fill((255, 255, 255), a))
        text_center(cv, "DOMINGO", 0, -50, 64, (220, 70, 60), None, a=a, shadow_=False)
        text_center(cv, "FERIA LIBRE", 0, 30, 80, (24, 24, 30), None, a=a, shadow_=False)
        cv.restore()
    S.append((A("domingo"), s6))

    # 7. Mateo arma su puesto junto a don Chelo
    def s7(cv, lt, d, T):
        cam = cam_move(lt, d, (700, 1500, 1.0), (720, 1480, 1.08)); stage(cv, cam, "feria")
        puesto_mateo(cv, True); puesto_chelo(cv, True)
        w = math.sin(T * 7)
        ch(cv, DON_CHELO, dict(STAND, ab=(25, 70), af=(20, 80), mood="smug", look=(-0.3, 0)), 1000, 1860, S=600, face=-1, T=T, seed=200, persp_on=False)
        ch(cv, MATEO, dict(STAND, lean=8, af=(80 + 20 * w, 30), ab=(70 - 20 * w, 40), mood="focused", look=(0.4, 0.6)), 380, 1860, S=600, face=1, T=T, seed=111, persp_on=False)
        puesto_mateo(cv, False); puesto_chelo(cv, False)
        # fila de clientes hacia don Chelo (primer plano, de espaldas = siluetas)
        H_.silhouette_begin(cv)
        for k in range(3): ch(cv, Mo.NEIGHBORS[k + 1], dict(STAND), 880 + k * 150, 2200, S=620, face=-1, T=T, seed=210 + k, persp_on=False)
        H_.silhouette_end(cv, (40, 30, 40), 0.75)
        done(cv)
    S.append((A("mateo arma"), s7))

    # 8. «¿Y tú quién eres?»
    def s8(cv, lt, d, T):
        cam = cam_move(lt, d, (720, 1440, 1.55), (740, 1460, 1.85)); stage(cv, cam, "feria")
        puesto_chelo(cv, True)
        cv.drawRect(XYWH(0, 0, BW, BH), fill((20, 20, 40), 0.25))
        sc = 0.5 + 0.5 * math.sin(lt * 2.6 - 1.2)
        ch(cv, DON_CHELO, dict(STAND, ab=(25, 70), af=(20, 80), head=lerp(-8, 16, sc), mood="smug", look=(-0.8, lerp(-0.3, 0.9, sc))), 960, 1880, S=640, face=-1, T=T, seed=200, persp_on=False)
        ch(cv, MATEO, dict(STAND, af=(20, 40), ab=(15, 40), head=-10, mood="worried", look=(0.8, -0.5)), 560, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        done(cv)
        tq = t_quien - A("don chelo lo")
        if lt > tq:
            EF.burbuja(cv, 720, 700, "¿Y TÚ QUIÉN ERES?", clamp((lt - tq) / 0.2), 1.25, col=(255, 255, 255), size=44)
    S.append((A("don chelo lo"), s8))

    # --- viñetas de decisión
    def v_precio(cv, T):
        puesto_chelo(cv, True)
        sh = math.sin(T * 10)
        ch(cv, DON_CHELO, dict(STAND, af=(150 + 10 * sh, 10), ab=(40, 30), mood="angry" if False else "smug", look=(-0.9, 0)), 980, 1860, S=600, face=-1, T=T, seed=200, persp_on=False)
        ch(cv, MATEO, dict(STAND, af=(150 - 10 * sh, 10), ab=(40, 30), mood="determined", look=(0.9, 0)), 520, 1860, S=600, face=1, T=T, seed=111, persp_on=False)
        cartel(cv, 520, 1180 + 6 * sh, 220, 110, ["$250"], col=(255, 214, 90), ink=(200, 40, 40), sizes=[64], rot=-6)
        cartel(cv, 980, 1180 - 6 * sh, 220, 110, ["$200"], col=(255, 214, 90), ink=(200, 40, 40), sizes=[64], rot=6)
        EC2.onomatopeya(cv, "¡OFERTA!", 740, 1080, (T * 0.8) % 1.2, 56)

    def v_juntos(cv, T):
        puesto_chelo(cv, True)
        sh = abs(math.sin(T * 6)) * 10
        ch(cv, DON_CHELO, dict(STAND, af=(80, 10), ab=(40, 30), mood="happy", look=(-0.9, 0)), 880, 1860, S=600, face=-1, T=T, seed=200, persp_on=False)
        ch(cv, MATEO, dict(STAND, af=(80, 10), ab=(40, 30), mood="happy", look=(0.9, 0)), 620, 1860, S=600, face=1, T=T, seed=111, persp_on=False)
        cv.drawCircle(750, 1500 + sh, 26, fill((240, 240, 236)))
        cartel(cv, 750, 1120, 520, 140, ["LA ESPIGA + DON CHELO", "¡pan del barrio!"], col=(255, 255, 255), ink=(46, 120, 60), sizes=[44, 30])
        for k in range(3): D.heart(cv, 650 + k * 100, 1260 - ((T * 60 + k * 40) % 120), 16, (255, 80, 110), 0.85)

    def v_banca(cv, T):
        EB.bench(cv, 680, 1900, 460)
        ch(cv, MATEO, dict(SIT_BENCH, ab=(30, 20), af=(40, 10), lean=-14, head=-20, mood="happy", blink=0.6 + 0.4 * abs(math.sin(T))), 640, 1790, S=600, face=1, T=T, seed=111, persp_on=False)
        cv.drawCircle(1150, 1000, 90, fill((255, 230, 140), 0.9, blur=10))
        D.bolt(cv, 820, 1380 - (T * 30) % 60, 34, AMA)

    def v_tarde(cv, T):
        cv.drawRect(XYWH(0, 0, BW, BH), lin((0, 700), (0, 2000), [(255, 120, 60, 0.30), (60, 30, 90, 0.35)]))
        ch(cv, MATEO, dict(STAND, lean=10, head=14, af=(80, 30), mood="worried", look=(0.9, 0.2)), 540, 1860, S=600, face=1, T=T, seed=111, persp_on=False,
           ex=dict(hand_item=lambda c, h: ED.marraqueta(c, h[0] + 30, h[1] - 10, 0.7)))
        ch(cv, Mo.NEIGHBORS[4], dict(STAND, af=(70, 30), mood="happy", look=(-0.9, 0)), 840, 1860, S=580, face=-1, T=T, seed=220, persp_on=False)
        for k in range(2): gota(cv, 480 + k * 40, 1300, T, k)

    D1 = [dict(key="1A", title=["BAJAR LOS", "PRECIOS"], fx=[("$", "+60.000", True), ("h", "−1", False)],
               bg="feria", center=(760, 1520), z=0.6, draw=v_precio),
          dict(key="1B", title=["VENDER", "JUNTOS"], fx=[("$", "+40.000", True), ("h", "+1", True)],
               bg="feria", center=(760, 1500), z=0.6, draw=v_juntos)]
    D2 = [dict(key="2A", title=["CERRAR Y", "DESCANSAR"], fx=[("e", "+1", True)],
               bg="feria", center=(690, 1650), z=0.66, draw=v_banca),
          dict(key="2B", title=["QUEDARSE", "HASTA LAS 20:00"], fx=[("$", "+50.000", True), ("e", "−2", False)],
               bg="feria", center=(690, 1560), z=0.66, draw=v_tarde)]

    def s9(cv, lt, d, T):
        t0 = A("primera decisión")
        D.decision(cv, lt, d, T, 1, "¿CÓMO TRATA A DON CHELO?", D1, A("1a") - t0, A("1b", 1) - t0, "feria")
    S.append((A("primera decisión"), s9))

    # 10. giro: las dos de la tarde
    def s10(cv, lt, d, T):
        cam = cam_move(lt, d, (520, 1480, 1.45), (500, 1460, 1.7)); stage(cv, cam, "feria")
        cv.drawRect(XYWH(0, 0, BW, BH), fill((255, 200, 120), 0.18))
        puesto_mateo(cv, True)
        ch(cv, MATEO, dict(STAND, af=(150, -110), ab=(30, 30), head=-8, mood="worried", look=(0.2, -0.3)), 380, 1860, S=600, face=1, T=T, seed=111, persp_on=False)
        puesto_mateo(cv, False)
        for k in range(3): gota(cv, 330 + k * 40, 1260, T, k)
        for k in range(6):
            y = 1150 + k * 60; ph = T * 3 + k
            cv.drawPath(path([(150 + j * 60, y + 10 * math.sin(ph + j)) for j in range(13)], False), stroke((255, 255, 255), 3, 0.12))
        EE.reloj(cv, 760, 1060, 90, 2, T * 3)
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(640, 1170, 240, 70), 14, 14), fill((14, 14, 20), 0.8))
        text_center(cv, "2:00 PM", 760, 1202, 44, AMA, None, shadow_=False)
        done(cv)
    S.append((A("segunda decisión"), s10))

    def s11(cv, lt, d, T):
        t0 = A("2a")
        D.decision(cv, lt, d, T, 2, "¿HASTA CUÁNDO SE QUEDA?", D2, 0.05, A("2b", 1) - t0, "feria")
    S.append((A("2a"), s11))

    def s12(cv, lt, d, T):
        EE.cta(cv, lt, d, T, bgname="feria", center=(700, 1500))
    S.append((A("comenta"), s12))
    texts = [("5 ESTRELLAS", t_est - 0.1, A("además") - 0.1)][:0] + [("¡EL BARRIO CONFÍA!", t_conf, A("domingo") - 0.1),
             ("DON CHELO", A("don chelo", 0) + 0.2, A("don chelo lo") - 0.1)]
    return S, texts
