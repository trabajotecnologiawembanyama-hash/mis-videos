"""Serie interactiva «20 días» — Día 6: El pedido del colegio (ganaron 1A y 2B del día 5)."""
import math, random, sys
import skia
from motor import *
import motor as Mo
import escenarios as E
import escenarios_d as ED
import episodios_d as D
import episodios_e as EE
import episodios_f as EF
import episodios_g as EG
import episodios_b as EB
import episodios_c as EC2
from escenarios import Cam, cam_move, draw_bg, BW, BH, particles

H_ = sys.modules["__main__"]
XYWH = skia.Rect.MakeXYWH
AMA, GREEN, RED = D.AMA, D.GREEN, D.RED

DIRECTORA = dict(hair="bun", hair_col=(52, 34, 26), glasses=(30, 30, 34), shirt=(122, 36, 58), shirt2=(96, 26, 44), pants=(46, 46, 58),
                 skirt=True, shoe=(32, 28, 28), h=1.3)


def A(s, n=0): return H_.at(s, n)
def stage(cv, cam, name): cv.save(); cam.apply(cv); draw_bg(cv, name)
def done(cv): cv.restore()
def ch(*a, **k): return H_.ch(*a, **k)


def papel_rebaja(cv, h, T=0.0, cross=1.0):
    cv.save(); cv.translate(h[0] + 10, h[1] - 90); cv.rotate(7)
    cv.drawRect(XYWH(-110 + 6, -120 + 8, 220, 250), fill((0, 0, 0), 0.3, blur=6))
    cv.drawRect(XYWH(-110, -120, 220, 250), fill((252, 250, 240)))
    cv.drawRect(XYWH(-110, -120, 220, 54), fill((40, 110, 70)))
    text_center(cv, "META", 0, -93, 36, (255, 255, 255), None, shadow_=False)
    text_center(cv, "$1.500.000", 0, -22, 34, (120, 120, 126), None, shadow_=False)
    if cross > 0: cv.drawLine(-92, -24, -92 + 184 * cross, -24, stroke((200, 40, 40), 6))
    text_center(cv, "$1.400.000", 0, 50, 38, (196, 30, 36), None, shadow_=False)
    cv.restore()


def libreta(cv, h):
    cv.save(); cv.translate(h[0] + 6, h[1] - 40); cv.rotate(-10)
    rrect(cv, -50, -60, 100, 130, 8, fill((40, 70, 140))); cv.drawRect(XYWH(-42, -52, 84, 114), fill((252, 250, 244)))
    for k in range(5): cv.drawLine(-32, -34 + k * 20, 32, -34 + k * 20, stroke((120, 140, 190), 2))
    cv.restore()


def lapiz(cv, h):
    cv.save(); cv.translate(h[0], h[1]); cv.rotate(-30)
    cv.drawRect(XYWH(-5, -70, 10, 70), fill((255, 200, 40))); cv.drawPath(path([(-5, 0), (5, 0), (0, 16)]), fill((60, 50, 40)))
    cv.restore()


def platos(cv, info, face, g):
    """Ojos como platos: dos platos blancos sobre la cara."""
    if g <= 0: return
    hc, hr = info["head"], info["hr"]
    for sx in (-1, 1):
        x = hc[0] + face * hr * 0.12 + sx * hr * 0.4; y = hc[1] - hr * 0.08; r = hr * (0.18 + 0.2 * g)
        cv.drawCircle(x + 4, y + 6, r, fill((0, 0, 0), 0.25, blur=4))
        cv.drawCircle(x, y, r, fill((252, 252, 250)))
        cv.drawCircle(x, y, r * 0.78, stroke((205, 210, 220), r * 0.08))
        cv.drawCircle(x, y, r, stroke((150, 156, 170), r * 0.07))
        cv.drawCircle(x + face * r * 0.12, y, r * 0.26, fill((24, 24, 30)))
        cv.drawCircle(x + face * r * 0.12 - r * 0.08, y - r * 0.1, r * 0.08, fill((255, 255, 255)))


def corazones(cv, T, n_from, n_to, t_change, lt, a=1.0):
    """Panel grande de confianza: un corazón se rompe al cambiar."""
    if a <= 0: return
    x0, y0, w, h = 90, 760, W - 180, 330
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(x0, y0, w, h), 34, 34), fill((14, 14, 20), 0.88 * a))
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(x0, y0, w, h), 34, 34), stroke((255, 70, 90), 4, 0.8 * a))
    text_center(cv, "CONFIANZA", W / 2, y0 + 64, 52, (255, 255, 255), None, a=a, shadow_=False)
    u = lt - t_change
    for k in range(5):
        cx, cy = W / 2 + (k - 2) * 160, y0 + 200
        if k < n_to:
            D.heart(cv, cx, cy, 56, (255, 70, 90), a)
        elif k < n_from:
            if u < 0:
                D.heart(cv, cx + math.sin(T * 50) * 6 * clamp(1 + u / 0.6), cy, 56, (255, 70, 90), a)
            else:
                sp = ease_out(u / 0.6)
                for sx in (-1, 1):
                    cv.save(); cv.translate(cx + sx * 26 * sp, cy + 80 * sp * sp); cv.rotate(sx * 25 * sp)
                    cv.clipRect(XYWH(-80 if sx < 0 else 0, -80, 80, 170))
                    D.heart(cv, 0, 0, 56, (255, 70, 90), a * (1 - clamp((u - 0.5) / 0.6)))
                    cv.restore()
                D.heart(cv, cx, cy, 56, (0, 0, 0), a, outline=True)
        else:
            D.heart(cv, cx, cy, 56, (0, 0, 0), a, outline=True)


def saco_tag(cv, x, y, s, label, col, star=False):
    EF.saco(cv, x, y, s)
    cv.save(); cv.translate(x, y + 20 * s); cv.rotate(-6)
    f = skia.Font(typeface("Inter-Black"), 32 * s); tw = f.measureText(label)
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-tw / 2 - 16 * s, -26 * s, tw + 32 * s, 52 * s), 12 * s, 12 * s), fill(col))
    text_center(cv, label, 0, -2 * s, 32 * s, (255, 255, 255), None, shadow_=False)
    cv.restore()
    if star: EF.star5(cv, x + 70 * s, y - 120 * s, 30 * s)


def lluvia_panes(cv, T, t0, n=26, a=1.0):
    rnd = random.Random(16)
    for k in range(n):
        st = t0 + rnd.uniform(0, 1.2); u = T - st
        if u < 0: continue
        x = rnd.uniform(80, W - 80); y = -80 + u * rnd.uniform(700, 1000)
        if y > H + 80: continue
        ED.marraqueta(cv, x, y, rnd.uniform(0.8, 1.3), rot=u * rnd.uniform(-90, 90))


# ============================================================ DÍA 6 — El pedido del colegio
def ep16():
    H_.SUB_COLOR = AMA; H_.KEY_Y = 470; H_.FADE_IN = False
    S = []
    t_meta = A("la meta") + 0.3; t_ng = A("no le gustó") + 0.2; t_70 = A("setenta mil") + 0.3; t_uno = A("quedó en uno") + 0.3

    def overlay(cv, T):
        st = D.STATE
        st["day"] = 6; st["energy"] = 5
        st["goal"] = 1500000 - 100000 * (ease_out((T - t_meta) / 0.8) if T > t_meta else 0)
        st["cash"] = 255000 + 70000 * (ease_out((T - t_70) / 0.8) if T > t_70 else 0)
        st["trust"] = 3 if T < t_ng else (2 if T < t_uno else 1)
        pul = max(clamp(1 - abs(T - t_ng - 0.5) / 0.6), clamp(1 - abs(T - t_uno - 0.5) / 0.6))
        D.hud(cv, T, pulse_trust=pul)
        u = T - t_meta
        if 0 < u < 1.6:
            a = min(1, u / 0.15) * clamp((1.6 - u) / 0.4)
            text_center(cv, "NUEVA META", 790, 150 - 30 * u, 34, (255, 255, 255), (17, 17, 17), 0.08, a=a, font="Inter-Black")
            text_center(cv, "$1.400.000", 790, 205 - 30 * u, 56, GREEN, (17, 17, 17), 0.08, a=a, font="Inter-Black")
        EG.float_stat(cv, T, t_ng, "−1", RED, 250, "h")
        EG.float_stat(cv, T, t_70, "+$70.000", GREEN, 180)
        EG.float_stat(cv, T, t_uno, "−1", RED, 250, "h")
    H_.OVERLAY = overlay

    # 1. resultado
    def s1(cv, lt, d, T):
        EE.resultado(cv, lt, d, T, [("1A", "PEDIR UNA", "REBAJA"), ("2B", "OFERTA 2x1", "SOLO HOY")])
    S.append((0.0, s1))

    # 2. 1A: la rebaja — Barros se acomoda los lentes y acepta
    t_ok = A("aceptó") - A("mateo pidió")
    def s2(cv, lt, d, T):
        cam = cam_move(lt, d, (700, 1460, 1.5), (720, 1430, 1.7)); stage(cv, cam, "espiga_calle")
        ok = lt > t_ok
        if not ok:
            adj = abs(math.sin(lt * 2.2))
            pb = dict(STAND, af=(lerp(120, 165, adj), lerp(-60, -150, adj)), ab=(10, 0), mood="neutral", look=(-0.9, 0))
            ex = None
        else:
            nod = 6 * math.sin(clamp((lt - t_ok) / 0.8) * math.pi * 3)
            pb = dict(STAND, af=(100, 10), ab=(10, 0), head=nod, mood="smug", look=(-0.9, 0))
            ex = dict(hand_item=lambda c, h: papel_rebaja(c, h, T, clamp((lt - t_ok - 0.9) / 0.5)))
        ch(cv, BARROS, pb, 900, 1880, S=620, face=-1, T=T, seed=250, persp_on=False, ex=ex)
        ch(cv, MATEO, dict(HOLD, ab=(60, 70), af=(70, 60), head=8, mood="happy" if ok else "worried", look=(0.9, -0.3)), 500, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        if not ok: EF.burbuja(cv, 500, 1210, "¿Una rebajita?", clamp(lt / 0.3), 0.95, size=36)
        else:
            for k in range(2): EG.gota(cv, 460 + k * 40, 1300, T, k)
        done(cv)
    S.append((A("mateo pidió"), s2))

    # 3. pero no le gustó nada
    def s3(cv, lt, d, T):
        z = ease(lt / max(0.3, d))
        cam = Cam(lerp(900, 880, z), lerp(1420, 1360, z), lerp(1.9, 2.3, z)); stage(cv, cam, "espiga_calle")
        cv.drawRect(XYWH(0, 0, BW, BH), fill((20, 20, 40), 0.3))
        info = ch(cv, BARROS, dict(CROSS, mood="angry", look=(-0.9, 0.2), head=-4), 900, 1880, S=620, face=-1, T=T, seed=250, persp_on=False)
        hc = info["head"]
        EC2.onomatopeya(cv, "HMPF", hc[0] - 230, hc[1] - 60, lt % 1.6, 64)
        done(cv)
        cv.drawRect(XYWH(0, 0, W, H), rad((W / 2, H / 2), 1100, [(0, 0, 0, 0.0), (60, 0, 0, 0.4)]))
    S.append((A("pero no le"), s3))

    # 4. 2B: el 2x1, fila hasta la esquina
    def s4(cv, lt, d, T):
        cam = cam_move(lt, d, (930, 1520, 1.55), (430, 1540, 1.35)); stage(cv, cam, "espiga_calle")
        EG.cartel(cv, 1080, 1320, 230, 150, ["2x1"], col=(255, 214, 90), ink=(200, 40, 40), sizes=[100], rot=-8)
        ch(cv, MATEO, dict(STAND, af=(150 + 10 * math.sin(T * 9), 0), ab=(40, 40), mood="happy", look=(-0.9, 0)), 1050, 1880, S=600, face=-1, T=T, seed=111, persp_on=False)
        rnd = random.Random(4)
        for k in range(10):
            j = abs(math.sin(T * 4 + k)) * 6
            ch(cv, Mo.NEIGHBORS[k % 5], dict(STAND, mood=rnd.choice(["happy", "neutral", "happy"]), look=(0.9, 0), af=(rnd.uniform(0, 30), 20)),
               880 - k * 118, 1910 - j, S=560 * rnd.uniform(0.92, 1.05), face=1, T=T, seed=300 + k, persp_on=False)
        if T > t_70 - 0.4:
            for k in range(4):
                u = ((lt * 1.4) + k / 4) % 1
                D.coin(cv, lerp(880, 1060, u), 1520 - 90 * math.sin(math.pi * u), 18)
        done(cv)
    S.append((A("luego"), s4))

    # 5. ¿Mañana también?
    def s5(cv, lt, d, T):
        cam = cam_move(lt, d, (680, 1480, 1.45), (680, 1460, 1.6)); stage(cv, cam, "espiga_calle")
        ch(cv, MATEO, dict(STAND, af=(30, 50), ab=(20, 40), lean=-4, mood="worried", look=(-0.9, -0.1)), 1000, 1880, S=600, face=-1, T=T, seed=111, persp_on=False)
        for k in range(2): EG.gota(cv, 960 + k * 40, 1290, T, k)
        for k, x in enumerate((430, 620)):
            j = abs(math.sin(T * 5 + k)) * 8
            ch(cv, Mo.NEIGHBORS[(k + 1) % 5], dict(STAND, af=(95, 0) if k else (60, 30), mood="smug", look=(0.9, 0)), x, 1910 - j, S=580, face=1, T=T, seed=320 + k, persp_on=False)
        EF.burbuja(cv, 560, 1200, "¿Mañana también?", clamp(lt / 0.3), 0.95, size=36)
        EF.burbuja(cv, 760, 1060, "¿Y pasado 2x1?", clamp((lt - 0.7) / 0.3), 0.85, size=34)
        done(cv)
    S.append((A("y ahora"), s5))

    # 6. la confianza quedó en uno
    def s6(cv, lt, d, T):
        cam = cam_move(lt, d, (680, 1420, 1.35), (680, 1440, 1.5)); stage(cv, cam, "espiga_interior")
        ch(cv, MATEO, dict(SAD_STAND), 680, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        done(cv)
        cv.drawRect(XYWH(0, 0, W, H), fill((10, 10, 30), 0.45))
        corazones(cv, T, 2, 1, t_uno - A("la confianza"), lt, ease_out(lt / 0.3))
    S.append((A("la confianza"), s6))

    # 7. martes: entra la directora
    t_entra = A("entra") - A("martes")
    def s7(cv, lt, d, T):
        cam = cam_move(lt, d, (700, 1500, 1.35), (760, 1490, 1.5)); stage(cv, cam, "espiga_interior")
        turn = lt > t_entra + 0.2
        ch(cv, ABUELA, dict(STAND, af=(40, 60), ab=(30, 60), mood="surprised" if turn else "kind", look=(0.9, 0)), 420, 1840, S=600, face=1, T=T, seed=113, persp_on=False)
        ch(cv, MATEO, dict(STAND, af=(40, 60), ab=(30, 60), mood="surprised" if turn else "happy", look=(0.9, 0)), 680, 1850, S=600, face=1, T=T, seed=111, persp_on=False)
        ED.mostrador(cv, 280, 860, 1700)
        x, ph, mv = H_.walker(lt, t_entra - 0.2, 1450, 1080, 1.3, 1.4)
        ch(cv, DIRECTORA, H_.walk(ph, base=dict(STAND, mood="kind", look=(-0.9, 0))) if mv else dict(STAND, ab=(25, 80), mood="kind", look=(-0.9, 0)),
           x, 1860, S=620, face=-1, T=T, seed=330, persp_on=False, ex=dict(back_hand_item=D.carpeta))
        done(cv)
        a = clamp(lt / 0.25) * clamp((t_entra - lt) / 0.25 + 1)
        if a > 0:
            cv.drawRRect(skia.RRect.MakeRectXY(XYWH(W / 2 - 220, 640, 440, 120), 30, 30), fill((255, 255, 255), a))
            text_center(cv, "MARTES", W / 2, 700, 76, (24, 24, 30), None, a=a, shadow_=False)
    S.append((A("martes"), s7))

    # 8. «Necesito trescientos panes para el acto del viernes»
    t_300 = A("trescientos") - A("necesito")
    def s8(cv, lt, d, T):
        cam = cam_move(lt, d, (870, 1440, 1.5), (880, 1420, 1.62)); stage(cv, cam, "espiga_interior")
        ch(cv, MATEO, dict(STAND, af=(40, 60), ab=(30, 60), mood="surprised", look=(0.9, -0.2)), 680, 1850, S=600, face=1, T=T, seed=111, persp_on=False)
        ED.mostrador(cv, 280, 860, 1700)
        ch(cv, DIRECTORA, dict(STAND, af=(150, -40) if lt > t_300 else (90, 10), ab=(25, 80), mood="happy", look=(-0.9, -0.1)), 1080, 1860, S=620, face=-1, T=T,
           seed=330, persp_on=False, ex=dict(back_hand_item=D.carpeta))
        done(cv)
        lluvia_panes(cv, lt, t_300, 22)
        u = lt - t_300
        if u > 0:
            s_ = 0.6 + 0.4 * ease_out(u / 0.35) + 0.05 * math.sin(lt * 8)
            cv.save(); cv.translate(W / 2, 740); cv.scale(s_, s_); cv.rotate(-4)
            cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-260, -130, 520, 250), 40, 40), fill((0, 0, 0), 0.35, blur=12))
            cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-260, -140, 520, 250), 40, 40), fill(AMA))
            text_center(cv, str(int(300 * ease_out(u / 0.7))), 0, -40, 150, (30, 20, 10), None, shadow_=False)
            text_center(cv, "PANES", 0, 70, 56, (30, 20, 10), None, shadow_=False)
            cv.restore()
    S.append((A("necesito"), s8))

    # 9. la abuela abre los ojos como platos
    t_pl = A("como platos") - A("la abuela rosa")
    def s9(cv, lt, d, T):
        z = ease(lt / max(0.3, d - 0.3))
        cam = Cam(lerp(520, 470, z), lerp(1440, 1330, z), lerp(1.7, 2.4, z)); stage(cv, cam, "espiga_interior")
        info = ch(cv, ABUELA, dict(ARMS_UP if lt > t_pl else STAND, mood="surprised", look=(0.9, -0.1)), 460, 1860, S=620, face=1, T=T, seed=113, persp_on=False)
        platos(cv, info, 1, ease_out((lt - t_pl) / 0.3) if lt > t_pl else 0)
        if lt > t_pl:
            EC2.sparkles(cv, T, [(info["head"][0] - 160, info["head"][1] - 120), (info["head"][0] + 170, info["head"][1] - 90)], 26)
        done(cv)
    S.append((A("la abuela rosa"), s9))

    # --- viñetas
    def v_completo(cv, T):
        ED.mostrador(cv, 160, 1240, 1640)
        for k in range(7):
            D.masa(cv, 230 + k * 150, 1630 - (k % 2) * 30, T + k * 0.3, 0.6)
        w = math.sin(T * 10)
        ch(cv, MATEO, dict(STAND, af=(70 + 20 * w, 50), ab=(60 - 20 * w, 50), lean=10, head=10, mood="worried", look=(0.6, 0.6)), 700, 1840, S=600, face=1, T=T, seed=111, persp_on=False)
        for k in range(3): EG.gota(cv, 660 + k * 40, 1250, T, k)

    def v_mitad(cv, T):
        ch(cv, DIRECTORA, dict(STAND, af=(80, 90), ab=(70, 80), mood="kind", look=(0.4, 0.6), head=8), 880, 1880, S=620, face=-1, T=T, seed=330, persp_on=False,
           ex=dict(hand_item=libreta, back_hand_item=lapiz))
        ch(cv, MATEO, dict(STAND, af=(80, 10), ab=(15, 30), mood="happy", look=(0.9, -0.2)), 520, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        EF.burbuja(cv, 520, 1230, "¿La mitad hoy?", 1.0, 0.9, size=34)

    def v_barata(cv, T):
        ED.mostrador(cv, 160, 1240, 1640)
        ED.marraqueta(cv, 760, 1600, 2.2, rot=-4, tone=0.8)
        k_ = abs(math.sin(T * 6))
        ch(cv, MATEO, dict(STAND, af=(lerp(60, 110, k_), lerp(60, 20, k_)), ab=(20, 30), mood="worried", look=(0.8, 0.5)), 470, 1840, S=600, face=1, T=T, seed=111, persp_on=False)
        EC2.onomatopeya(cv, "TOC TOC", 820, 1360, T % 1.2, 70)

    def v_buena(cv, T):
        ED.mostrador(cv, 160, 1240, 1640)
        u = (T * 0.8) % 1.6; sp = ease_out(min(1, u / 0.3)) * 40
        for sx in (-1, 1):
            cv.save(); cv.translate(760 + sx * sp, 1600); cv.rotate(sx * sp * 0.3)
            cv.clipRect(XYWH(-200 if sx < 0 else 0, -200, 200, 400)); ED.marraqueta(cv, 0, 0, 2.2, tone=1.0); cv.restore()
        rnd = random.Random(int(T / 1.6))
        for k in range(10):
            a_ = rnd.uniform(0, 2 * math.pi); r_ = 40 + 160 * min(1, u / 0.6)
            cv.drawCircle(760 + math.cos(a_) * r_, 1560 + math.sin(a_) * r_ * 0.6, rnd.uniform(5, 10), fill((222, 170, 100), max(0, 1 - u)))
        ch(cv, MATEO, dict(STAND, af=(110, 10), ab=(40, 40), mood="happy", look=(0.8, 0.4)), 470, 1840, S=600, face=1, T=T, seed=111, persp_on=False)
        EC2.onomatopeya(cv, "CRUNCH", 800, 1340, u, 66)

    D1 = [dict(key="1A", title=["ACEPTAR", "LOS 300"], fx=[("$", "+120.000", True), ("e", "−2", False)],
               bg="espiga_interior", center=(700, 1560), z=0.6, draw=v_completo),
          dict(key="1B", title=["MITAD DE", "ADELANTO"], fx=[("$", "+60.000", True), ("h", "+1", True)],
               bg="espiga_interior", center=(700, 1560), z=0.62, draw=v_mitad)]
    D2 = [dict(key="2A", title=["HARINA", "BARATA"], fx=[("$", "+30.000", True), ("h", "−1", False)],
               bg="espiga_interior", center=(680, 1560), z=0.6, draw=v_barata),
          dict(key="2B", title=["HARINA", "BUENA"], fx=[("h", "+1", True)],
               bg="espiga_interior", center=(680, 1560), z=0.6, draw=v_buena)]

    def s10(cv, lt, d, T):
        t0 = A("primera decisión")
        D.decision(cv, lt, d, T, 1, "¿CÓMO ACEPTA EL PEDIDO?", D1, A("1a", 1) - t0, A("1b") - t0, "espiga_interior")
    S.append((A("primera decisión"), s10))

    # 11. ¿con qué harina?
    def s11(cv, lt, d, T):
        cam = cam_move(lt, d, (675, 1640, 1.3), (675, 1620, 1.42)); stage(cv, cam, "espiga_interior")
        saco_tag(cv, 470, 1860, 1.1, "BARATA", (110, 110, 120))
        saco_tag(cv, 900, 1860, 1.1, "BUENA", (40, 140, 80), star=True)
        ch(cv, MATEO, dict(STAND, af=(150, -120), ab=(20, 20), head=-6, mood="focused", look=(0.3 * math.sin(T * 2), -0.6)), 680, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        for k in range(3):
            u = (T * 0.6 + k / 3) % 1
            text_center(cv, "?", 600 + k * 90, 1250 - u * 160, 70 + 20 * u, AMA, (30, 30, 40), 0.08, a=1 - u)
        done(cv)
    S.append((A("segunda decisión"), s11))

    def s12(cv, lt, d, T):
        t0 = A("2a")
        D.decision(cv, lt, d, T, 2, "¿CON QUÉ HARINA?", D2, 0.05, A("2b", 1) - t0, "espiga_interior")
    S.append((A("2a"), s12))

    def s13(cv, lt, d, T):
        EE.cta(cv, lt, d, T)
    S.append((A("comenta"), s13))
    texts = [("¡FILA HASTA LA ESQUINA!", A("fila") + 0.05, A("y ahora") - 0.1),
             ("DIRECTORA DEL COLEGIO", A("directora") - 0.1, A("necesito") - 0.1),
             ("¡ACTO DEL VIERNES!", A("acto"), A("la abuela rosa") - 0.1)]
    return S, texts
