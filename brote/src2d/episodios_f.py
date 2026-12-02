"""Serie interactiva «20 días» — Día 3: El video (ganaron 1A y 2A del día 2)."""
import math, random, sys
import skia
from motor import *
import motor as Mo
import escenarios as E
import escenarios_d as ED
import episodios_d as D
import episodios_e as EE
import episodios_c as EC2
from escenarios import Cam, cam_move, draw_bg, BW, BH, particles

H_ = sys.modules["__main__"]
XYWH = skia.Rect.MakeXYWH
AMA, GREEN, RED = D.AMA, D.GREEN, D.RED


def A(s, n=0): return H_.at(s, n)
def stage(cv, cam, name): cv.save(); cam.apply(cv); draw_bg(cv, name)
def done(cv): cv.restore()
def ch(*a, **k): return H_.ch(*a, **k)


def fmt(n): return f"{int(round(n)):,}".replace(",", ".")


def star5(cv, x, y, r, col=(255, 200, 40), a=1.0):
    pts = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    cv.drawPath(path(pts), fill(col, a))
    cv.drawPath(path(pts), stroke((150, 100, 10), max(1.5, r * 0.08), a))


def ojo(cv, x, y, r, col=(255, 255, 255)):
    cv.drawOval(XYWH(x - r, y - r * 0.6, 2 * r, 1.2 * r), stroke(col, r * 0.18))
    cv.drawCircle(x, y, r * 0.35, fill(col))


def saco(cv, x, y, s=1.0):
    rrect(cv, x - 90 * s, y - 120 * s, 180 * s, 160 * s, 50 * s, lin((0, y - 120 * s), (0, y + 40 * s), [(246, 240, 226), (214, 206, 190)]))
    text_center(cv, "HARINA", x, y - 30 * s, 30 * s, (150, 110, 70), None, shadow_=False)


def camara_foto(cv, h):
    cv.save(); cv.translate(h[0], h[1] - 20)
    rrect(cv, -40, -30, 92, 60, 10, fill((30, 30, 36))); rrect(cv, -22, -42, 34, 16, 4, fill((30, 30, 36)))
    cv.drawCircle(8, 0, 20, fill((70, 80, 100))); cv.drawCircle(8, 0, 12, fill((20, 24, 40)))
    cv.restore()


def caja_pan(cv, x, y, s=1.0, cerrada=1.0):
    rrect(cv, x - 70 * s, y - 70 * s, 140 * s, 70 * s, 6 * s, fill((196, 146, 90)))
    cv.drawRect(XYWH(x - 70 * s, y - 70 * s, 140 * s, 12 * s), fill((170, 120, 70)))
    if cerrada > 0.5: cv.drawRect(XYWH(x - 12 * s, y - 70 * s, 24 * s, 70 * s), fill((230, 210, 160)))
    text_center(cv, "LA ESPIGA", x, y - 30 * s, 16 * s, (120, 70, 40), None, shadow_=False)


def ticket(cv, x, y, rot, s=1.0, a=1.0, n=1):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    cv.drawRect(XYWH(-62, -82, 128, 168), fill((0, 0, 0), 0.25 * a, blur=6))
    cv.drawRect(XYWH(-66, -86, 128, 168), fill((255, 252, 240), a))
    cv.drawRect(XYWH(-66, -86, 128, 34), fill((52, 168, 88), a))
    text_center(cv, "PEDIDO", -2, -70, 22, (255, 255, 255), None, a=a, shadow_=False)
    text_center(cv, f"#{n}", -2, -18, 40, (30, 30, 34), None, a=a, shadow_=False)
    for k in range(3): cv.drawLine(-46, 22 + k * 18, 40 - (k % 2) * 24, 22 + k * 18, stroke((140, 140, 150), 3, 0.8 * a))
    cv.restore()


def burbuja(cv, x, y, txt, a=1.0, s=1.0, col=(255, 255, 255), tcol=(30, 30, 34), size=34):
    if a <= 0: return
    f = skia.Font(typeface("Inter-Black"), size); tw = f.measureText(txt)
    cv.save(); cv.translate(x, y); sc = s * (0.7 + 0.3 * ease_out(a)); cv.scale(sc, sc)
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-tw / 2 - 28, -34 + 5, tw + 56, 70), 35, 35), fill((0, 0, 0), 0.3 * a, blur=8))
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-tw / 2 - 28, -34, tw + 56, 70), 35, 35), fill(col, a))
    cv.drawString(txt, -tw / 2, size * 0.36, f, fill(tcol, a))
    cv.restore()


def notif(cv, x, y, a, num):
    """Notificación de pedido nuevo (estilo app de mensajería)."""
    if a <= 0: return
    cv.save(); cv.translate(x + (1 - ease_out(a)) * 300, y)
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-260, -52 + 6, 520, 104), 26, 26), fill((0, 0, 0), 0.3 * a, blur=10))
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(-260, -52, 520, 104), 26, 26), fill((255, 255, 255), a))
    cv.drawCircle(-200, 0, 34, fill((52, 168, 88), a)); ED.marraqueta(cv, -200, 6, 0.42)
    cv.drawString("Pedido nuevo", -150, -8, skia.Font(typeface("Inter-Black"), 34), fill((24, 24, 30), a))
    cv.drawString(f"{num} docenas de marraquetas", -150, 32, skia.Font(typeface("Inter-Bold"), 26), fill((110, 110, 120), a))
    cv.restore()


def celular(cv, cx, cy, s, T, views, likes, draw_scene, center=(700, 1520), z=0.62, pulse=0.0):
    w, h = 540 * s, 960 * s; x0, y0 = cx - w / 2, cy - h / 2
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(x0 + 10, y0 + 18, w, h), 66 * s, 66 * s), fill((0, 0, 0), 0.45, blur=22))
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(x0, y0, w, h), 66 * s, 66 * s), fill((22, 22, 28)))
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(x0, y0, w, h), 66 * s, 66 * s), stroke((90, 90, 100), 4))
    sx, sy, sw, sh = x0 + 18 * s, y0 + 18 * s, w - 36 * s, h - 36 * s
    D.vineta(cv, (sx, sy, sw, sh), "espiga_interior", center, z * s, draw_scene, T)
    cv.save(); cv.clipRRect(skia.RRect.MakeRectXY(XYWH(sx, sy, sw, sh), 22, 22), skia.ClipOp.kIntersect, True)
    cv.drawRect(XYWH(sx, sy + sh * 0.62, sw, sh * 0.38), lin((0, sy + sh * 0.62), (0, sy + sh), [(0, 0, 0, 0.0), (0, 0, 0, 0.7)]))
    cv.restore()
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(cx - 70 * s, y0 + 30 * s, 140 * s, 30 * s), 15 * s, 15 * s), fill((10, 10, 12)))
    # contador de vistas
    vs = 1 + 0.18 * pulse
    cv.save(); cv.translate(sx + 30 * s, sy + 70 * s); cv.scale(vs, vs)
    txt = fmt(views); f = skia.Font(typeface("Inter-Black"), 58 * s); tw = f.measureText(txt)
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(0, -42 * s, tw + 110 * s, 84 * s), 42 * s, 42 * s), fill((220, 40, 60), 0.95))
    ojo(cv, 46 * s, 0, 22 * s)
    cv.drawString(txt, 82 * s, 20 * s, f, fill((255, 255, 255)))
    cv.restore()
    cv.drawString("VISTAS", sx + 40 * s, sy + 150 * s, skia.Font(typeface("Inter-Black"), 30 * s), fill((255, 255, 255)))
    # columna derecha: me gusta, comentarios, compartir
    rx = sx + sw - 60 * s
    D.heart(cv, rx, sy + sh * 0.56, 34 * s, (255, 60, 90))
    text_center(cv, fmt(likes), rx, sy + sh * 0.56 + 64 * s, 28 * s, (255, 255, 255), (0, 0, 0), 0.08)
    cv.drawRRect(skia.RRect.MakeRectXY(XYWH(rx - 32 * s, sy + sh * 0.68 - 26 * s, 64 * s, 50 * s), 18 * s, 18 * s), fill((255, 255, 255)))
    cv.drawPath(path([(rx - 10 * s, sy + sh * 0.68 + 20 * s), (rx - 24 * s, sy + sh * 0.68 + 40 * s), (rx + 6 * s, sy + sh * 0.68 + 22 * s)]), fill((255, 255, 255)))
    cv.drawPath(path([(rx - 30 * s, sy + sh * 0.8 + 20 * s), (rx + 4 * s, sy + sh * 0.8 - 14 * s), (rx + 4 * s, sy + sh * 0.8 + 2 * s),
                      (rx + 30 * s, sy + sh * 0.8 - 22 * s), (rx + 4 * s, sy + sh * 0.8 - 46 * s), (rx + 4 * s, sy + sh * 0.8 - 30 * s)]), fill((255, 255, 255)))
    cv.drawString("@vale.graba", sx + 30 * s, sy + sh - 90 * s, skia.Font(typeface("Inter-Black"), 34 * s), fill((255, 255, 255)))
    cv.drawString("La panadería de la abuela Rosa", sx + 30 * s, sy + sh - 46 * s, skia.Font(typeface("Inter-Bold"), 26 * s), fill((235, 235, 240)))
    # barra de reproducción
    cv.drawRect(XYWH(sx, sy + sh - 14 * s, sw, 6 * s), fill((255, 255, 255), 0.3))
    cv.drawRect(XYWH(sx, sy + sh - 14 * s, sw * ((T * 0.13) % 1), 6 * s), fill((255, 255, 255)))


def escena_video(cv, T):
    """Lo que se ve dentro del video de Vale: Mateo y la abuela amasando, pan saliendo del horno."""
    w1, w2 = math.sin(T * 6), math.sin(T * 6 + 1.5)
    ch(cv, ABUELA, dict(STAND, lean=12, af=(70 + 12 * w1, 30), ab=(60 - 12 * w1, 40), head=8, look=(0.6, 0.6), mood="happy"), 470, 1830, S=600, face=1, T=T, seed=113, persp_on=False)
    ch(cv, MATEO, dict(STAND, lean=12, af=(70 + 12 * w2, 30), ab=(60 - 12 * w2, 40), head=8, look=(-0.6, 0.6), mood="happy"), 900, 1840, S=600, face=-1, T=T, seed=111, persp_on=False)
    ED.mostrador(cv, 260, 1150, 1700)
    D.masa(cv, 600, 1676, T); EE.bandeja(cv, 820, 1660, 0.0, 4, 0.8)
    particles(cv, T, 40, 21, (255, 252, 244), (300, 1200, 900, 500), 25, (2, 5), 0.6)


# ============================================================ DÍA 3 — El video
def ep13():
    H_.SUB_COLOR = AMA; H_.KEY_Y = 470; H_.FADE_IN = False
    S = []
    t_40 = A("cuarenta mil") + 0.25; t_mas = A("pesos más") + 0.4; t_max = A("energía al")
    t_v40 = A("cuarenta vistas"); t_mil = A("mil", 1); t_ocho = A("ocho mil"); t_veinte = A("veinte mil")
    t_ring = [A("y suena"), A("y otra", 0), A("y otra", 1)]
    t_doce = A("doce pedidos")

    def overlay(cv, T):
        st = D.STATE
        st["day"] = 3; st["goal"] = 1500000; st["trust"] = 2
        st["cash"] = 130000 + 40000 * (ease_out((T - t_40) / 0.8) if T > t_40 else 0)
        st["energy"] = 5 if T > t_max + 0.2 else (3 if T > t_mas else 4)
        D.hud(cv, T)
        for tt, txt, col, y, ic in ((t_40, "+$40.000", GREEN, 180, None), (t_mas, "−1", RED, 300, "e"), (t_max + 0.2, "+2", GREEN, 300, "e")):
            u = T - tt
            if 0 < u < 1.3:
                a = min(1, u / 0.15) * clamp((1.3 - u) / 0.4)
                text_center(cv, txt, 600, y - 40 * u, 52, col, (17, 17, 17), 0.08, a=a, font="Inter-Black")
                if ic: D.bolt(cv, 600 + skia.Font(typeface("Inter-Black"), 52).measureText(txt) / 2 + 34, y - 40 * u, 28, AMA, a)
    H_.OVERLAY = overlay

    # 1. resultado del voto
    def s1(cv, lt, d, T):
        EE.resultado(cv, lt, d, T, [("1A", "MARRAQUETA", "CLÁSICA"), ("2A", "DORMIR", "5 HORAS")], sub="¡GANARON LAS A!")
    S.append((0.0, s1))

    # 2. consecuencia 1A: marraquetas perfectas, +$40.000
    def s2(cv, lt, d, T):
        cam = cam_move(lt, d, (720, 1540, 1.5), (740, 1520, 1.8)); stage(cv, cam, "espiga_interior")
        ch(cv, MATEO, dict(STAND, af=(150, -10) if lt > 0.6 else (90, 30), ab=(40, 40), mood="happy", look=(0.7, -0.2)), 520, 1840, S=600, face=1, T=T, seed=111, persp_on=False)
        give = clamp((lt - 1.2) / 0.5)
        ch(cv, Mo.NEIGHBORS[2], dict(STAND, af=(lerp(20, 80, give), 30), mood="happy", look=(-0.9, 0)), 1000, 1860, S=580, face=-1, T=T, seed=161, persp_on=False)
        ED.mostrador(cv, 300, 900, 1700)
        EE.bandeja(cv, 600, 1676, 0.0, 4, 1.0)
        for k in range(4):
            r = 22 * max(0, math.sin(T * 5 + k * 1.7)); x, y = 470 + k * 90, 1590 - (k % 2) * 30
            cv.drawLine(x - r, y, x + r, y, stroke((255, 255, 255), 6)); cv.drawLine(x, y - r, x, y + r, stroke((255, 255, 255), 6))
        if T > t_40 - 0.3:
            for k in range(4):
                u = ((lt * 1.4) + k / 4) % 1
                D.coin(cv, lerp(900, 720, u), 1640 - 90 * math.sin(math.pi * u), 18)
        text_center(cv, "¡PERFECTAS!", 640, 1300, 64, AMA, (30, 30, 40), 0.08, a=clamp((lt - 0.4) / 0.3), scale=0.9 + 0.1 * ease_out((lt - 0.4) / 0.3))
        done(cv)
    S.append((A("marraquetas clásicas"), s2))

    # 3. consecuencia 2A: duerme sobre la harina y despierta con energía al máximo
    def s3(cv, lt, d, T):
        tw = t_max - A("y mateo durmió")
        wake = lt > tw
        cam = cam_move(lt, d, (640, 1560, 1.7), (640, 1520, 1.9)); stage(cv, cam, "espiga_interior")
        if not wake:
            saco(cv, 560, 1800); saco(cv, 740, 1820)
            br = 1 + 0.02 * math.sin(T * 2.2)
            cv.save(); cv.translate(300, 1700); cv.rotate(84); cv.scale(1, br)
            Mo.draw_char(cv, MATEO, dict(STAND, blink=1, mood="neutral", ab=(20, 30), af=(30, 20)), 0, 0, 560, 1, T)
            cv.restore()
            EE.zzz(cv, 820, 1560, T)
            EE.noche(cv, 0.45)
            EE.reloj(cv, 900, 1180, 70, 9 + 5 * clamp(lt / max(0.1, tw)), T * 6)
        else:
            u = lt - tw
            j = abs(math.sin(u * 7)) * 60 * max(0, 1 - u / 1.2)
            saco(cv, 380, 1800); saco(cv, 520, 1820)
            ch(cv, MATEO, dict(ARMS_UP, mood="happy"), 760, 1860 - j, S=600, face=1, T=T, seed=111, persp_on=False)
            cv.drawCircle(640, 1400, 520, rad((640, 1400), 520, [(255, 220, 120, 0.35), (255, 220, 120, 0.0)]))
            for k in range(8):
                ang = k * math.pi / 4 + u * 0.8; r = 160 + 260 * min(1, u / 0.6)
                D.bolt(cv, 640 + math.cos(ang) * r, 1450 + math.sin(ang) * r * 0.8, 34, AMA, clamp(1.6 - u))
        done(cv)
    S.append((A("y mateo durmió"), s3))

    # 4. Vale graba y sube el video
    def s4(cv, lt, d, T):
        tsube = A("sube un") - A("pero entonces")
        cam = cam_move(lt, d, (640, 1520, 1.45), (600, 1500, 1.7)); stage(cv, cam, "espiga_interior")
        w2 = math.sin(T * 6)
        ch(cv, MATEO, dict(STAND, lean=12, af=(70 + 12 * w2, 30), ab=(60 - 12 * w2, 40), head=8, look=(-0.6, 0.6), mood="happy"), 860, 1840, S=600, face=-1, T=T, seed=111, persp_on=False)
        ED.mostrador(cv, 640, 1150, 1700); D.masa(cv, 800, 1676, T)
        info = ch(cv, Mo.VALE, dict(STAND, af=(95, 0), ab=(40, 30), mood="happy", look=(0.9, 0)), 420, 1860, S=580, face=1, T=T, seed=150, persp_on=False,
                  ex=dict(hand_item=D.telefono))
        h = info["hand_f"]
        cv.drawCircle(h[0] - 60, h[1] - 170, 14, fill((255, 50, 50), 0.6 + 0.4 * math.sin(T * 8)))
        text_center(cv, "REC", h[0], h[1] - 170, 30, (255, 255, 255), (30, 30, 40), 0.08)
        if lt > tsube:
            u = clamp((lt - tsube) / 1.4)
            bx, by = 420, 1240
            cv.drawRRect(skia.RRect.MakeRectXY(XYWH(bx - 170, by - 60, 340, 120), 30, 30), fill((255, 255, 255)))
            cv.drawPath(path([(bx - 120, by - 6), (bx - 96, by - 40), (bx - 72, by - 6)]), fill((220, 40, 60)))
            cv.drawRect(XYWH(bx - 104, by - 8, 16, 34), fill((220, 40, 60)))
            cv.drawString("SUBIENDO" if u < 1 else "¡PUBLICADO!", bx - 50, by - 6, skia.Font(typeface("Inter-Black"), 30), fill((30, 30, 34)))
            cv.drawRRect(skia.RRect.MakeRectXY(XYWH(bx - 50, by + 14, 190, 14), 7, 7), fill((220, 220, 226)))
            cv.drawRRect(skia.RRect.MakeRectXY(XYWH(bx - 50, by + 14, 190 * u, 14), 7, 7), fill(GREEN if u >= 1 else (220, 40, 60)))
        done(cv)
    S.append((A("pero entonces"), s4))

    # 5. el contador explota: 40 → 1.000 → 8.000
    def views_at(T):
        v = 40 + 6 * max(0, T - t_v40)
        if T > t_mil: v = lerp(v, 1000, ease_out((T - t_mil) / 0.6))
        if T > t_ocho: v = lerp(1000, 8000, ease_out((T - t_ocho) / 0.9)) + 40 * max(0, T - t_ocho - 0.9)
        return v

    def s5(cv, lt, d, T):
        cv.save(); Cam(675, 1500, 1.2).apply(cv); draw_bg(cv, "espiga_interior"); cv.restore()
        cv.drawRect(XYWH(0, 0, W, H), fill((12, 10, 24), 0.7))
        tg = T
        pulse = max(clamp(1 - abs(tg - t_mil - 0.3) / 0.35), clamp(1 - abs(tg - t_ocho - 0.5) / 0.45))
        v = views_at(tg)
        a = ease_out(lt / 0.3)
        celular(cv, W / 2, 930 + (1 - a) * 400, 0.95, T, v, v * 0.09, escena_video, pulse=pulse)
        # corazones que suben
        n = 4 + int(v / 600)
        R = random.Random(9)
        for k in range(min(n, 26)):
            sp = R.uniform(0.5, 1.0); ph = R.uniform(0, 1)
            u = (T * sp * 0.6 + ph) % 1
            D.heart(cv, 860 + R.uniform(-60, 120) + math.sin(T * 3 + k) * 20, 1340 - u * 700, 18 + 10 * R.random(), (255, 60 + int(R.random() * 60), 100), 1 - u)
        if T > t_ocho + 0.6:
            EC2.confetti(cv, T, t_ocho + 0.6, 50, (120, 980))
    S.append((t_v40, s5))

    # 6. suena el teléfono... y otra vez... y otra vez
    def s6(cv, lt, d, T):
        t0 = t_ring[0]
        rings = sum(1 for tr in t_ring if T > tr + 0.15)
        sh = 6 * sum(max(0, 1 - (T - tr - 0.15) / 0.8) for tr in t_ring if T > tr + 0.15)
        cam = cam_move(lt, d, (680, 1560, 1.6), (680, 1520, 1.8)); cam.cx += math.sin(T * 50) * sh
        stage(cv, cam, "espiga_interior")
        ch(cv, MATEO, dict(STAND, af=(110, 30), ab=(60, 40), lean=-4, mood="surprised", look=(0.6, 0.5)), 560, 1840, S=600, face=1, T=T, seed=111, persp_on=False)
        ED.mostrador(cv, 300, 1150, 1700)
        vib = math.sin(T * 90) * 6 * (1 if sh > 0.5 else 0)
        cv.save(); cv.translate(820 + vib, 1660); cv.rotate(-70 + vib)
        rrect(cv, -30, -60, 60, 120, 12, fill((24, 24, 30))); cv.drawRect(XYWH(-24, -52, 48, 100), fill((120, 200, 255)))
        cv.restore()
        for k, tr in enumerate(t_ring):
            if T > tr + 0.15:
                EC2.onomatopeya(cv, "RIIING", 860 + (k - 1) * 40, 1440 - k * 30, T - tr - 0.15, 70)
        done(cv)
        for k in range(rings):
            notif(cv, W / 2 + 40, 520 + k * 130, clamp((T - t_ring[k] - 0.2) / 0.3), (2, 3, 5)[k])
    S.append((t_ring[0], s6))

    # 7. ¡doce pedidos!
    def s7(cv, lt, d, T):
        cam = cam_move(lt, d, (640, 1400, 1.45), (640, 1390, 1.6)); stage(cv, cam, "espiga_interior")
        ch(cv, MATEO, dict(CHEER, mood="happy"), 640, 1860 - abs(math.sin(T * 8)) * 30, S=600, face=1, T=T, seed=111, persp_on=False)
        done(cv)
        R = random.Random(12)
        for k in range(12):
            x = R.uniform(140, 940); sp = R.uniform(500, 800); t0 = k * 0.08
            y = 420 + (lt - t0) * sp
            if lt > t0: ticket(cv, x, min(y, 1650 + R.uniform(-60, 60)), R.uniform(-25, 25) + math.sin(T * 3 + k) * 4, 0.8, 1.0, k + 1)
        n = min(12, int(lt / 0.08) + 1)
        text_center(cv, str(n), W / 2, 650, 180, AMA, (30, 30, 40), 0.07, scale=1 + 0.1 * max(0, math.sin(lt * 12)) * (1 if n < 12 else 0))
    S.append((t_doce, s7))

    # 8. la abuela no lo puede creer
    def s8(cv, lt, d, T):
        cam = cam_move(lt, d, (600, 1500, 1.7), (620, 1480, 1.95)); stage(cv, cam, "espiga_interior")
        ch(cv, ABUELA, dict(STAND, ab=(150, -120), af=(150, -120), head=-6, mood="surprised", look=(0.6, -0.2)), 460, 1840, S=600, face=1, T=T, seed=113, persp_on=False)
        ch(cv, MATEO, dict(STAND, af=(95, 0), ab=(30, 30), mood="happy", look=(-0.8, 0)), 800, 1850, S=600, face=-1, T=T, seed=111, persp_on=False,
           ex=dict(hand_item=D.telefono))
        for k in range(5):
            u = (T * 0.5 + k / 5) % 1
            D.heart(cv, 460 + math.sin(T * 2 + k) * 80, 1250 - u * 300, 16, (255, 80, 110), 1 - u)
        done(cv)
    S.append((A("la abuela rosa"), s8))

    # --- viñetas de decisión
    def v_doce(cv, T):
        for k in range(3):
            for j in range(2): EE.bandeja(cv, 420 + j * 360, 1520 - k * 60, 0.0, 4, 0.7)
        x = 640 + 150 * math.sin(T * 2.2)
        ch(cv, MATEO, dict(HOLD, lean=8, mood="worried", look=(0.9 if math.cos(T * 2.2) > 0 else -0.9, 0)), x, 1880, S=600, face=1 if math.cos(T * 2.2) > 0 else -1, T=T, seed=111, persp_on=False,
           ex=dict(hand_item=lambda c, h: EE.bandeja(c, h[0] + 20, h[1] - 10, 0.0, 3, 0.6)))
        for k in range(3): cv.drawOval(XYWH(x - 40 + k * 40, 1300 + ((T * 70 + k * 30) % 60), 12, 18), fill((140, 200, 255), 0.85))
        ED.mostrador(cv, 260, 1100, 1720)

    def v_seis(cv, T):
        ch(cv, Mo.NEIGHBORS[2], dict(STAND, af=(95, 20), mood="happy", look=(-0.6, -0.3)), 760, 1880, S=600, face=-1, T=T, seed=161, persp_on=False,
           ex=dict(hand_item=lambda c, h: caja_pan(c, h[0] - 10, h[1] + 20, 0.9)))
        ch(cv, MATEO, dict(STAND, af=(80, 30), mood="happy", look=(0.9, 0)), 460, 1880, S=600, face=1, T=T, seed=111, persp_on=False)
        for k in range(5):
            pop = clamp(((T * 1.2) % 2.5 - k * 0.15) / 0.2)
            star5(cv, 520 + k * 72, 1240, 30 * (0.6 + 0.4 * ease_out(pop)), a=pop)

    def v_diario(cv, T):
        ch(cv, ABUELA, dict(STAND, af=(80, 40), ab=(60, 50), mood="happy", look=(0.8, 0)), 460, 1880, S=600, face=1, T=T, seed=113, persp_on=False,
           ex=dict(hand_item=lambda c, h: EE.bandeja(c, h[0] + 40, h[1] - 6, 0.0, 3, 0.6)))
        info = ch(cv, Mo.NEIGHBORS[3], dict(STAND, af=(100, 10), ab=(85, 20), mood="focused", look=(-0.9, 0)), 860, 1880, S=600, face=-1, T=T, seed=171, persp_on=False,
                  ex=dict(hand_item=camara_foto))
        fl = max(0, 1 - ((T * 1.3) % 1.6) / 0.2)
        if fl > 0:
            h = info["hand_f"]; cv.drawCircle(h[0] - 20, h[1] - 20, 60 + 200 * fl, fill((255, 255, 255), 0.8 * fl, blur=12))

    def v_vale(cv, T):
        w = math.sin(T * 12)
        ch(cv, Mo.VALE, dict(STAND, lean=10, af=(70 + 20 * w, 40), ab=(60 - 20 * w, 40), mood="happy", look=(0.6, 0.6)), 520, 1880, S=600, face=1, T=T, seed=150, persp_on=False)
        ED.mostrador(cv, 380, 1100, 1720)
        for k in range(4): caja_pan(cv, 960, 1716 - k * 72, 0.95)
        caja_pan(cv, 720, 1716, 0.95, cerrada=1 if (T * 1.5) % 1 > 0.5 else 0)

    D1 = [dict(key="1A", title=["ACEPTAR", "LOS 12"], fx=[("$", "+90.000", True), ("e", "−2", False)],
               bg="espiga_interior", center=(680, 1600), z=0.62, draw=v_doce),
          dict(key="1B", title=["SOLO 6,", "PERFECTOS"], fx=[("$", "+45.000", True), ("h", "+1", True)],
               bg="espiga_interior", center=(640, 1560), z=0.7, draw=v_seis)]
    D2 = [dict(key="2A", title=["LLAMAR AL", "DIARIO"], fx=[("h", "+1", True)],
               bg="espiga_calle", center=(660, 1600), z=0.7, draw=v_diario),
          dict(key="2B", title=["PAGARLE", "A VALE"], fx=[("$", "−20.000", False), ("h", "+1", True)],
               bg="espiga_interior", center=(700, 1600), z=0.68, draw=v_vale)]

    def s9(cv, lt, d, T):
        t0 = A("primera decisión")
        D.decision(cv, lt, d, T, 1, "¿CUÁNTOS PEDIDOS ACEPTAN?", D1, A("1a", 1) - t0, A("1b") - t0, "espiga_interior")
    S.append((A("primera decisión"), s9))

    # 10. giro: el video ya va en 20.000
    def s10(cv, lt, d, T):
        cv.save(); Cam(675, 1500, 1.2).apply(cv); draw_bg(cv, "espiga_interior"); cv.restore()
        cv.drawRect(XYWH(0, 0, W, H), fill((12, 10, 24), 0.72))
        t_s10 = A("segunda decisión")
        v = 8200 + 400 * (min(T, t_veinte) - t_s10)
        if T > t_veinte: v = lerp(v, 20000, ease_out((T - t_veinte) / 0.9)) + 60 * max(0, T - t_veinte - 0.9)
        pulse = clamp(1 - abs(T - t_veinte - 0.5) / 0.45)
        celular(cv, W / 2, 930, 0.95, T, v, v * 0.09, escena_video, pulse=pulse)
        coms = [("¿Dónde queda?", 300, 700), ("¡Quiero pan!", 800, 860), ("La abuela es lo máximo", 380, 1050), ("¡Vamos Mateo!", 760, 1240), ("¿Hacen envíos?", 330, 1360)]
        for k, (c, x, y) in enumerate(coms):
            a = clamp((lt - 0.25 - k * 0.45) / 0.25)
            burbuja(cv, x, y, c, a, 1.0, size=34)
    S.append((A("segunda decisión"), s10))

    def s11(cv, lt, d, T):
        t0 = A("2a", 1)
        D.decision(cv, lt, d, T, 2, "¿CÓMO APROVECHAN LA FAMA?", D2, 0.05, A("2b") - t0, "espiga_interior")
    S.append((A("2a", 1), s11))

    def s12(cv, lt, d, T):
        EE.cta(cv, lt, d, T)
    S.append((A("comenta"), s12))
    texts = [("ENERGÍA AL MÁXIMO", t_max + 0.1, A("pero entonces") - 0.1), ("¡12 PEDIDOS!", t_doce + 0.1, A("la abuela rosa") - 0.1),
             ("¡SE HIZO VIRAL!", t_ocho + 0.3, t_ring[0] - 0.1)]
    return S, texts
