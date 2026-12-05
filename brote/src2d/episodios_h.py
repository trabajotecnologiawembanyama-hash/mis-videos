"""Serie interactiva «20 días» — Día 5: Visita sorpresa (ganaron 1A y 2A del día 4, sin votos)."""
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


def A(s, n=0): return H_.at(s, n)
def stage(cv, cam, name): cv.save(); cam.apply(cv); draw_bg(cv, name)
def done(cv): cv.restore()
def ch(*a, **k): return H_.ch(*a, **k)


def vapor(cv, x, y, T, a=1.0):
    for k in range(4):
        u = (T * 1.2 + k / 4) % 1
        cv.drawCircle(x + (k - 1.5) * 30 + math.sin(T * 5 + k) * 10, y - u * 120, 16 + 26 * u, fill((255, 255, 255), a * 0.7 * (1 - u), blur=4))


def sello(cv, x, y, txt, a, col=RED, rot=-12, size=80):
    if a <= 0: return
    cv.save(); cv.translate(x, y); cv.rotate(rot); s_ = 1.6 - 0.6 * ease_out(a); cv.scale(s_, s_)
    f = skia.Font(typeface("Inter-Black"), size); tw = f.measureText(txt)
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-tw / 2 - 26, -size * 0.75, tw + 52, size * 1.4), 14, 14), fill((255, 255, 255), 0.85 * a))
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-tw / 2 - 26, -size * 0.75, tw + 52, size * 1.4), 14, 14), stroke(col, 10, a))
    text_center(cv, txt, 0, -4, size, col, None, a=a, shadow_=False)
    cv.restore()


def papel_meta(cv, h, rot=8):
    cv.save(); cv.translate(h[0] + 10, h[1] - 90); cv.rotate(rot)
    cv.drawRect(XYWH(-100 + 6, -120 + 8, 200, 250), fill((0, 0, 0), 0.3, blur=6))
    cv.drawRect(XYWH(-100, -120, 200, 250), fill((252, 250, 240)))
    cv.drawRect(XYWH(-100, -120, 200, 54), fill((196, 30, 36)))
    text_center(cv, "DÍA 10", 0, -93, 36, (255, 255, 255), None, shadow_=False)
    text_center(cv, "$750.000", 0, -12, 40, (30, 30, 34), None, shadow_=False)
    text_center(cv, "LA MITAD", 0, 44, 30, (196, 30, 36), None, shadow_=False)
    cv.drawLine(-70, 92, 70, 92, stroke((60, 60, 70), 2))
    cv.restore()


def pincel(cv, h):
    cv.save(); cv.translate(h[0], h[1]); cv.rotate(-40)
    cv.drawRect(XYWH(-5, -70, 10, 70), fill((150, 100, 60))); cv.drawRect(XYWH(-8, -88, 16, 20), fill((190, 190, 196)))
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-8, -112, 16, 28), 6, 6), fill((220, 50, 50)))
    cv.restore()


# ============================================================ DÍA 5 — Visita sorpresa
def ep15():
    H_.SUB_COLOR = AMA; H_.KEY_Y = 470; H_.FADE_IN = False
    S = []
    t_60 = A("sesenta mil") + 0.3; t_eno = A("se enojó") + 0.2; t_desc = A("descansó") + 0.2

    def overlay(cv, T):
        st = D.STATE
        st["day"] = 5; st["goal"] = 1500000; st["energy"] = 5
        st["cash"] = 195000 + 60000 * (ease_out((T - t_60) / 0.8) if T > t_60 else 0)
        st["trust"] = 3 if T > t_eno else 4
        D.hud(cv, T, pulse_trust=clamp(1 - abs(T - t_eno - 0.5) / 0.6))
        EG.float_stat(cv, T, t_60, "+$60.000", GREEN, 180)
        EG.float_stat(cv, T, t_eno, "−1", RED, 250, "h")
        EG.float_stat(cv, T, t_desc, "MÁX", GREEN, 300, "e")
    H_.OVERLAY = overlay

    # 1. resultado
    def s1(cv, lt, d, T):
        EE.resultado(cv, lt, d, T, [("1A", "BAJAR LOS", "PRECIOS"), ("2A", "CERRAR Y", "DESCANSAR")], sub="¡GANARON LAS A!")
    S.append((0.0, s1))

    # 2. consecuencia 1A: vendió todo
    def s2(cv, lt, d, T):
        cam = cam_move(lt, d, (520, 1480, 1.3), (500, 1460, 1.5)); stage(cv, cam, "feria")
        EG.puesto_mateo(cv, True)
        sh = math.sin(T * 9)
        ch(cv, MATEO, dict(STAND, af=(150 + 10 * sh, 0), ab=(40, 40), mood="happy", look=(0.8, 0)), 380, 1860, S=600, face=1, T=T, seed=111, persp_on=False)
        n = max(0, 3 - int(lt * 1.1))
        EG.puesto_frente(cv, 150, 600, 1690, (52, 168, 88), [(270, n), (470, n)])
        EG.cartel(cv, 380, 1150 + 6 * sh, 220, 110, ["$200"], col=(255, 214, 90), ink=(200, 40, 40), sizes=[64], rot=-6)
        for k in range(3):
            j = abs(math.sin(T * 5 + k)) * 8
            ch(cv, Mo.NEIGHBORS[k], dict(STAND, af=(90 if k == 0 else 20, 30), mood="happy", look=(-0.9, 0)), 760 + k * 150, 1980 - j, S=600, face=-1, T=T, seed=230 + k, persp_on=False)
        if T > t_60 - 0.3:
            for k in range(4):
                u = ((lt * 1.4) + k / 4) % 1
                D.coin(cv, lerp(760, 420, u), 1560 - 100 * math.sin(math.pi * u), 18)
        sello(cv, 380, 1560, "¡AGOTADO!", clamp((lt - 2.6) / 0.25), RED, -10, 62)
        done(cv)
    S.append((A("mateo bajó"), s2))

    # 3. don Chelo se enojó, y algunos vecinos
    def s3(cv, lt, d, T):
        cam = cam_move(lt, d, (960, 1460, 1.45), (960, 1440, 1.65)); stage(cv, cam, "feria")
        EG.puesto_chelo(cv, True)
        info = ch(cv, EG.DON_CHELO, dict(CROSS, mood="angry", look=(-0.9, 0), head=-4), 1000, 1860, S=620, face=-1, T=T, seed=200, persp_on=False)
        EG.puesto_chelo(cv, False)
        for k, x in enumerate((700, 560)):
            ch(cv, Mo.NEIGHBORS[(k + 2) % 5], dict(CROSS, mood="angry", look=(-0.9 if k else 0.9, 0)), x, 2000, S=600, face=-1 if k else 1, T=T, seed=240 + k, persp_on=False)
        hc = info["head"]
        vapor(cv, hc[0] - 50, hc[1] - 80, T); vapor(cv, hc[0] + 50, hc[1] - 80, T + 0.4)
        EC2.onomatopeya(cv, "GRRR", hc[0] - 180, hc[1] - 40, (lt - 0.2) % 1.4, 70)
        done(cv)
    S.append((A("pero don chelo"), s3))

    # 4. consecuencia 2A: descanso en la banca
    def s4(cv, lt, d, T):
        cam = cam_move(lt, d, (680, 1560, 1.45), (680, 1600, 1.7)); stage(cv, cam, "feria")
        cv.drawRect(XYWH(0, 0, BW, BH), fill((255, 210, 140), 0.15))
        EB.bench(cv, 680, 1900, 460)
        ch(cv, MATEO, dict(SIT_BENCH, ab=(30, 20), af=(40, 10), lean=-14, head=-20, mood="happy", blink=0.7 + 0.3 * abs(math.sin(T))), 640, 1905, S=600, face=1, T=T, seed=111, persp_on=False)
        EE.zzz(cv, 700, 1300, T)
        particles(cv, T, 20, 31, (255, 250, 220), (300, 1000, 800, 600), 10, (2, 5), 0.5)
        done(cv)
    S.append((A("a las dos"), s4))

    # 5. lunes: tocan la puerta
    def s5(cv, lt, d, T):
        cam = cam_move(lt, d, (640, 1500, 1.4), (620, 1480, 1.6)); stage(cv, cam, "espiga_interior")
        turn = lt > (A("alguien") - A("lunes")) + 0.4
        ch(cv, ABUELA, dict(STAND, af=(40, 60), ab=(30, 60), mood="surprised" if turn else "kind", look=(-0.9, 0) if turn else (0.6, 0.6)), 560, 1840, S=600, face=-1 if turn else 1, T=T, seed=113, persp_on=False)
        ch(cv, MATEO, dict(STAND, af=(40, 60), ab=(30, 60), mood="surprised" if turn else "happy", look=(-0.9, 0) if turn else (-0.6, 0.6)), 860, 1850, S=600, face=-1, T=T, seed=111, persp_on=False)
        ED.mostrador(cv, 420, 1150, 1700)
        ta = A("golpea") - A("lunes")
        for k in range(2):
            EC2.onomatopeya(cv, "TOC", 260 + k * 30, 1200 + k * 90, lt - ta - k * 0.3, 80)
        done(cv)
        a = clamp(lt / 0.25) * clamp((A("alguien") - A("lunes") - lt) / 0.25 + 1)
        if a > 0:
            cv.drawRRect(skia.RRect.MakeRectXY(XYWH(W / 2 - 200, 640, 400, 120), 30, 30), fill((255, 255, 255), a))
            text_center(cv, "LUNES", W / 2, 700, 76, (24, 24, 30), None, a=a, shadow_=False)
    S.append((A("lunes"), s5))

    # 6. es el Sr. Barros
    def s6(cv, lt, d, T):
        z = ease(lt / max(0.3, d - 0.2))
        cam = Cam(lerp(675, 600, z), lerp(1500, 1320, z), lerp(1.2, 2.2, z)); stage(cv, cam, "espiga_calle")
        cv.drawRect(XYWH(0, 0, BW, BH), fill((20, 20, 40), 0.35))
        ch(cv, BARROS, dict(STAND, ab=(10, 0), af=(10, 0), mood="frio" if False else "neutral", look=(0.5, 0.2)), 600, 1880, S=620, face=1, T=T, seed=250, persp_on=False)
        done(cv)
        fl = max(0, 1 - lt / 0.25)
        if fl > 0: cv.drawRect(XYWH(0, 0, W, H), fill((255, 255, 255), 0.6 * fl))
        cv.drawRect(XYWH(0, 0, W, H), rad((W / 2, H / 2), 1100, [(0, 0, 0, 0.0), (90, 0, 0, 0.45)]))
    S.append((A("es el"), s6))

    # 7. «El día diez quiero ver la mitad»
    def s7(cv, lt, d, T):
        cam = cam_move(lt, d, (680, 1480, 1.45), (680, 1460, 1.7)); stage(cv, cam, "espiga_calle")
        show = lt > (A("setecientos") - A("el día diez")) - 0.6
        ch(cv, BARROS, dict(STAND, af=(100, 10) if show else (95, 0), ab=(10, 0), mood="neutral", look=(0.9, 0)), 460, 1880, S=620, face=1, T=T, seed=250, persp_on=False,
           ex=dict(hand_item=papel_meta if show else None))
        ch(cv, MATEO, dict(STAND, af=(20, 40), ab=(15, 40), lean=-4, mood="worried", look=(-0.9, -0.2)), 900, 1880, S=600, face=-1, T=T, seed=111, persp_on=False)
        for k in range(2): EG.gota(cv, 860 + k * 40, 1300, T, k)
        done(cv)
    S.append((A("el día diez"), s7))

    # 8. y Mateo tiene $255.000: barra de progreso
    def s8(cv, lt, d, T):
        cam = cam_move(lt, d, (680, 1400, 1.4), (690, 1420, 1.5)); stage(cv, cam, "espiga_interior")
        ch(cv, MATEO, dict(SAD_STAND), 960, 1880, S=600, face=-1, T=T, seed=111, persp_on=False)
        done(cv)
        cv.drawRect(XYWH(0, 0, W, H), fill((10, 10, 30), 0.35))
        a = ease_out(lt / 0.3)
        x0, y0, bw = 110, 560, W - 220
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(x0 - 30, y0 - 130, bw + 60, 300), 30, 30), fill((14, 14, 20), 0.85 * a))
        text_center(cv, "META DEL DÍA 10", W / 2, y0 - 80, 44, AMA, None, a=a, shadow_=False)
        cv.drawRRect(skia.RRect.MakeRectXY(XYWH(x0, y0 - 20, bw, 56), 28, 28), fill((255, 255, 255), 0.15 * a))
        p = 255000 / 750000 * ease_out((lt - 0.4) / 1.2)
        if p > 0: cv.drawRRect(skia.RRect.MakeRectXY(XYWH(x0, y0 - 20, bw * p, 56), 28, 28), fill(RED, a))
        cv.drawString(D.money(255000 * ease_out((lt - 0.4) / 1.2)), x0, y0 + 100, skia.Font(typeface("Inter-Black"), 48), fill((255, 255, 255), a))
        f = skia.Font(typeface("Inter-Black"), 48); tw = f.measureText("$750.000")
        cv.drawString("$750.000", x0 + bw - tw, y0 + 100, f, fill(AMA, a))
        text_center(cv, "FALTAN $495.000", 420, y0 + 270, 58, (255, 255, 255), (30, 30, 40), 0.08, a=clamp((lt - 1.8) / 0.3))
    S.append((A("y mateo tiene"), s8))

    # --- viñetas
    def v_rebaja(cv, T):
        adj = abs(math.sin(T * 1.5))
        ch(cv, BARROS, dict(STAND, af=(lerp(120, 165, adj), lerp(-60, -150, adj)), ab=(10, 0), mood="neutral", look=(-0.9, 0)), 880, 1880, S=620, face=-1, T=T, seed=250, persp_on=False)
        ch(cv, MATEO, dict(HOLD, ab=(60, 70), af=(70, 60), head=8, mood="worried", look=(0.9, -0.3)), 520, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        EF.burbuja(cv, 520, 1200, "¿Una rebajita?", 1.0, 0.9, size=34)

    def v_promesa(cv, T):
        tr = math.sin(T * 40) * 4
        ch(cv, BARROS, dict(STAND, af=(80, 10), ab=(10, 0), mood="neutral", look=(-0.9, 0)), 840, 1880, S=620, face=-1, T=T, seed=250, persp_on=False)
        ch(cv, MATEO, dict(STAND, af=(80, 10), ab=(15, 30), mood="determined", look=(0.9, -0.2)), 560 + tr, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        for k in range(3): EG.gota(cv, 500 + k * 40, 1290, T, k)
        cv.drawCircle(700, 1530, 24, fill((240, 240, 236)))

    def v_cartel(cv, T):
        cv.save(); cv.translate(820, 1560); cv.rotate(-3)
        cv.drawRect(XYWH(-200, -150, 400, 260), fill((120, 88, 60)))
        cv.drawRect(XYWH(-185, -135, 370, 230), fill((250, 246, 236)))
        txt = "PAN CALIENTE"; k = int((T * 4) % (len(txt) + 6))
        text_center(cv, txt[:min(k, len(txt))], 0, -50, 46, (196, 64, 54), None, shadow_=False)
        text_center(cv, "de la abuela Rosa", 0, 20, 30, (60, 120, 60), None, shadow_=False)
        cv.restore()
        for px in (680, 950): cv.drawLine(px, 1660, px - 20, 1880, stroke((110, 80, 54), 10))
        w = math.sin(T * 8)
        ch(cv, MATEO, dict(STAND, af=(110 + 12 * w, 20), ab=(30, 30), mood="focused", look=(0.9, -0.2)), 470, 1880, S=600, face=1, T=T, seed=111, persp_on=False,
           ex=dict(hand_item=pincel))

    def v_2x1(cv, T):
        for k in range(6):
            j = abs(math.sin(T * 4 + k)) * 6
            ch(cv, Mo.NEIGHBORS[k % 5], dict(STAND, mood="happy", look=(-0.9, 0)), 520 + k * 120, 1900 - j, S=560, face=-1, T=T, seed=260 + k, persp_on=False)
        EG.cartel(cv, 380, 1250, 240, 150, ["2x1"], col=(255, 214, 90), ink=(200, 40, 40), sizes=[100], rot=-8)

    D1 = [dict(key="1A", title=["PEDIR UNA", "REBAJA"], fx=[("$", "META 1,4M", True), ("h", "−1", False)],
               bg="espiga_calle", center=(700, 1560), z=0.62, draw=v_rebaja),
          dict(key="1B", title=["PROMETER", "CUMPLIR"], fx=[("h", "+1", True)],
               bg="espiga_calle", center=(700, 1560), z=0.62, draw=v_promesa)]
    D2 = [dict(key="2A", title=["CARTEL", "NUEVO"], fx=[("$", "−30.000", False), ("h", "+1", True)],
               bg="espiga_calle", center=(680, 1600), z=0.66, draw=v_cartel),
          dict(key="2B", title=["OFERTA 2x1", "SOLO HOY"], fx=[("$", "+70.000", True), ("h", "−1", False)],
               bg="espiga_calle", center=(820, 1580), z=0.58, draw=v_2x1)]

    def s9(cv, lt, d, T):
        t0 = A("primera decisión")
        D.decision(cv, lt, d, T, 1, "¿QUÉ LE DICE MATEO?", D1, A("1a", 1) - t0, A("1b") - t0, "espiga_calle")
    S.append((A("primera decisión"), s9))

    # 10. giro: ¿cómo vender más hoy?
    def s10(cv, lt, d, T):
        cam = cam_move(lt, d, (675, 1500, 1.3), (675, 1480, 1.5)); stage(cv, cam, "espiga_calle")
        ch(cv, MATEO, dict(STAND, af=(150, -120), ab=(20, 20), head=-6, mood="focused", look=(0.3, -0.6)), 640, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        for k in range(3):
            u = (T * 0.6 + k / 3) % 1
            text_center(cv, "?", 560 + k * 90, 1250 - u * 160, 70 + 20 * u, AMA, (30, 30, 40), 0.08, a=1 - u)
        done(cv)
    S.append((A("segunda decisión"), s10))

    def s11(cv, lt, d, T):
        t0 = A("2a", 1)
        D.decision(cv, lt, d, T, 2, "¿CÓMO VENDER MÁS HOY?", D2, 0.05, A("2b") - t0, "espiga_calle")
    S.append((A("2a", 1), s11))

    def s12(cv, lt, d, T):
        EE.cta(cv, lt, d, T)
    S.append((A("comenta"), s12))
    texts = [("¡VENDIÓ TODO!", A("vendió todo") + 0.1, A("pero don chelo") - 0.1),
             ("SR. BARROS", A("barros") - 0.1, A("el día diez") - 0.1),
             ("DÍA 10: $750.000", A("setecientos"), A("y mateo tiene") - 0.1)]
    return S, texts
