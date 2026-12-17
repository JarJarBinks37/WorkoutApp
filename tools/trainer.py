"""Offline 3D trainer. Y points up, Z forward. Run from repository root."""

from math import sin, cos, pi, sqrt
import numpy as np, ctypes as ct, sys
from PIL import Image
from pathlib import Path


def V(x=0, y=0, z=0):
    return np.array([x, y, z], float)


X, Y, Z = V(1), V(0, 1), V(0, 0, 1)


def unit(x):
    return x / max(0.00001, np.linalg.norm(x))


def cross(a, b):
    return np.cross(a, b)


def rot(v, a, b):
    return v * cos(a) + b * sin(a)


def basis(up, front=Z):
    u = unit(up)
    r = unit(cross(u, front))
    if np.linalg.norm(r) < 0.1:
        r = X
    return np.stack([r, u, cross(r, u)], axis=1)


def orb(p, r, col, B=None, gloss=12):
    if B is None:
        B = np.eye(3)
    objects.append((p, B * np.broadcast_to(r, 3), col, gloss))


def rod(a, b, r, col, extra=0.5):
    v = b - a
    if np.linalg.norm(v) < 0.01:
        return
    orb(
        (a + b) / 2,
        [r, np.linalg.norm(v) / 2 + r * extra, r],
        col,
        basis(v, X if abs(unit(v)[0]) < 0.8 else Z),
    )


skin = (190, 121, 81)
dark = (40, 40, 53)
shoe = (53, 54, 72)
hair = (27, 24, 33)
violet = (95, 57, 193)
sock = (172, 175, 190)
sole = (218, 220, 238)
iris = (33, 24, 29)
steel = (107, 123, 149)
pad = (56, 69, 92)
accent = (160, 128, 250)


def face(p, up=Y, front=Z):
    B = basis(up, front)
    x, y, z = B.T

    def ell(a, b, c, r, col):
        orb(p + a * x + b * y + c * z, r, col, B)

    ell(0, 0, 0, [9, 11, 9], skin)
    ell(0, -4, 2, [7.5, 7, 7.5], skin)
    ell(0, 4, -2, [10, 10, 10], hair)
    ell(0, 9, 3, [10, 6, 9], hair)
    ell(-3, 11, 6, [7, 5, 6], hair)
    ell(0, -2, 9.5, [1.6, 2, 1.8], skin)
    ell(0, -5.8, 8.9, [2, 0.35, 0.42], (96, 43, 39))
    for s in [-1, 1]:
        ell(8.6 * s, -1, 0, [1.7, 3, 2], skin)
        ell(8 * s, 3, 3, [1.5, 5, 2.7], hair)
        ell(3.6 * s, 0.1, 8.55, [1.38, 0.92, 0.67], sole)
        ell(3.6 * s, 0.1, 9.14, [0.79, 0.91, 0.47], iris)
        ell(3.7 * s, 2.2, 8.5, [2.5, 0.56, 0.68], hair)


def trunk(h, c, forward=Z, turn=0, nod=0, neck=0, arch=0, waist=1):
    B = basis(c - h, forward)
    x, y, z = B.T
    r = rot(x, turn, -z)
    f = rot(z, turn, x)
    T = np.stack([r, y, f], axis=1)
    orb(h, [16, 12, 12], dark, B)
    # Sweep the shirt along the spine and gradually rotate its cross section.
    for i in range(13):
        q = 0.18 + i * 0.063
        bend = 4 * q * (1 - q)
        v = h + (c - h) * q + z * arch * bend
        frame = basis(c - h + z * arch * (4 - 8 * q), rot(z, turn * q, x))
        width = 14.1 + 5.5 * (0.5 - 0.5 * cos(pi * q))
        depth = (
            11.6 + 1.0 * sin(pi * q) - (1 - waist) * 12 * max(0, 1 - abs(q - 0.34) * 2)
        )
        orb(v, [width, 11, depth], violet, frame, 11)
    orb(h + y * 5, [15.7, 7, 12.3], dark, B)
    for s in [-1, 1]:
        orb(c + 17 * r * s, [6.8, 7, 7], skin, T)
    u = rot(y, nod, f)
    g = rot(f, nod, -y)
    rod(c - 3 * y, c + 14 * u, 6, skin)
    face(c + y * 7 + u * 12, u, rot(g, neck, r))
    return r, f


def joint(a, b, pole, length=30):
    v = unit(b - a)
    out = unit(pole - v * (pole @ v))
    return (a + b) / 2 + out * sqrt(max(0, length**2 - np.sum((a - b) ** 2) / 4))


def arm(a, b, e=None, pole=-Z, hand=None, *, planted=False):
    if e is None:
        e = joint(a, b, pole)
    rod(a, e, 6.4, skin, 0.73)
    orb(e, 4.55, skin)
    rod(e, b, 4.8, skin, .65 if planted else 1.05)
    orb(b, 3.6, skin)
    rod(e, e * 0.35 + b * 0.65, 5.15, skin)
    v = unit(b - e)
    orb(b - v * 2, [4.13, 1.7, 4.13], hair, basis(v, X if abs(v[0]) < 0.9 else Z))
    if hand is None:
        orb(b + 2 * v, 4.5, skin)
    else:
        if planted:
            b = b - 2.5 * Y
        orb(b + hand * 4, [4, 2.5, 7], skin, basis(Y, hand))
        for i in range(-1, 3):
            rod(
                b + hand * 6 + cross(Y, hand) * (i - 0.5) * 1.7,
                b + hand * (11 - abs(i) * 0.8) + cross(Y, hand) * (i - 0.5) * 1.7,
                1,
                skin,
            )


def foot(a, f=Z, u=Y):
    B = basis(u, f)
    x, y, z = B.T
    orb(a + 2 * y, [5, 6, 5], sock, B)
    orb(a - 2 * y + 4 * z, [6, 5.5, 12], shoe, B)
    orb(a - 5 * y + 5 * z, [6.4, 2.4, 13], sole, B)
    orb(a + z * 10 - 3 * y, [6, 3.8, 8], shoe, B)
    for i in range(3):
        rod(
            a + z * (4 + i * 2) + y * (2 - i * 0.6) - x * 3,
            a + z * (4 + i * 2) + y * (2 - i * 0.6) + x * 3,
            0.55,
            sock,
        )


def leg(a, k, b, f=Z, u=Y):
    v = unit(k - a)
    rod(a, k, 8.3, skin, 0.6)
    orb(k, 6.1, skin)
    rod(a - v * 4, a * 0.29 + k * 0.71, 10, dark, 0.6)
    rod(a * 0.42 + k * 0.58, a * 0.31 + k * 0.69, 9.2, dark, 0.1)
    side = unit((X - v * v[0])) * (1 if a[0] > 0 else -1)
    rod(a + v * 6 + side * 9.6, a + v * 20 + side * 9.2, 0.65, accent)
    rod(k, b, 5.3, skin, 0.72)
    rod(k, k * 0.3 + b * 0.7, 6.36, skin)
    foot(b, f, u)


def bell(p, axis=X):
    rod(p - 12 * axis, p + 12 * axis, 2.2, sock)
    for s in [-1, 1]:
        orb(
            p + s * 10 * axis,
            [8, 4, 8],
            dark,
            basis(axis, Y if abs(axis[1]) < 0.8 else X),
        )
        orb(
            p + s * 13 * axis,
            [5.6, 1.6, 5.6],
            violet,
            basis(axis, Y if abs(axis[1]) < 0.8 else X),
        )


def bench(p, w=45):
    for offset in range(-10, 11, 4):
        rod(p - w * X + offset * Z, p + w * X + offset * Z, 7, pad)
    for s in [-1, 1]:
        a = p + s * w * 0.65 * X
        rod(a, a - Y * a[1], 4, steel)
        rod(a - Y * a[1] - Z * 17, a - Y * a[1] + Z * 17, 3, steel)


def scene(name, t, d, phase):
    global objects
    objects = []
    yaw, pitch = 0.52, 0.14
    h, c = 93 * Y, 145 * Y
    sides = [-1, 1]
    if name in [
        "balance",
        "swings",
        "sway",
        "reach",
        "pogo",
        "hops",
        "twist",
        "vacuum",
        "turn",
        "fold",
        "squat",
        "shift",
        "steps",
    ]:
        jump = name in ["pogo", "hops"]
        low = name in ["squat", "steps", "shift"]
        one = name in ["balance", "swings", "sway", "reach"]
        spread = 24 if low else 7 if jump else 13
        yaw = {
            "fold": 1.28,
            "swings": 1.13,
            "reach": 1.16,
            "sway": 1.33,
            "turn": 0,
            "shift": 0.12,
            "steps": 0.26,
            "twist": 0.16,
            "vacuum": 1.17,
            "squat": 1.01,
        }.get(name, 0.49)
        lean = 0.10 * d if name == "sway" else 0.31 * t if name == "reach" else 0
        elev = max(0, (14 if name == "pogo" else 24) * (t - 0.22)) if jump else 0
        point = 0.39 * min(1, t / 0.35) if jump else 0
        if jump:
            h = Y * (92 + elev + 10 * point - (4 if name == "pogo" else 10) * (1 - t))
        if one:
            h = V(9, 92 * cos(lean), 85 * sin(lean))
        if low:
            h = V(
                0 if name == "squat" else 14 * d,
                39 + 27 * (1 - t) if name == "squat" else 39,
                -21,
            )
        if name == "fold":
            h = V(0, 92, -11 * t)
        angle = 2.08 * t if name == "fold" else 0.47 if low else lean
        c = h + 52 * rot(Y, angle, Z)
        if name == "turn":
            h -= Y * 100
            c -= Y * 100
        turn = 0.92 * d if name == "twist" else 0
        r, f = trunk(
            h,
            c,
            rot(Z, angle, -Y),
            turn=turn,
            neck=1.13 * d if name == "turn" else 0,
            nod=-0.31 if low else 0.1,
            waist=1 - 0.48 * t if name == "vacuum" else 1,
        )
        for s in sides:
            a = h + s * 9 * X
            b = V(s * spread, 7 + elev + 14 * point, 0)
            if name == "steps":
                l = max(0, -d * s)
                b += V(-8 * s * l, 10 * l, 18 * l)
            if one and s == -1:
                b = V(-9, 7 + 22 * (t if name == "balance" else 1), -24)
                if name == "reach":
                    b = a + 81 * rot(-Y, 0.40 + 0.65 * t, -Z)
            if name != "turn":
                k = joint(a, b, Z + s * X * (0.62 if low else 0.05), 43)
                if jump:
                    leg(a, k, b, rot(Z, point, -Y), rot(Y, point, Z))
                else:
                    leg(a, k, b, rot(Z, 0.34 * s if low else 0, X))
            a = c + r * 18 * s
            b = a - 56 * Y + X * s * 7 + Z * 6
            if name == "swings":
                b = a + 59 * rot(-Y, 1.05 * s * d, Z)
            if name == "sway" or name == "balance":
                b = a + s * X * 48 - 27 * Y
            if name == "reach":
                b = a + 59 * rot(-Y, 0.7 + 1.71 * t if s == 1 else -0.6, Z)
            if name == "fold":
                b = a - 56 * Y - 16 * t * Z
                b[1] = max(5, b[1])
            if low:
                b = (
                    a + Z * 59 - Y * 5
                    if name == "squat"
                    else c + Z * 31 + X * s * 5 - Y * 8
                )
            if name == "twist":
                b = c + f * 37 + r * s * 5 - Y * 6
            if name == "vacuum":
                b = c + Y * 17 - Z * 10 + X * s * 6
            if name == "pogo":
                b = a + X * s * 14 - Y * 25 + Z * 31
            if name == "hops":
                bell(b, Z)
            arm(
                a,
                b,
                pole=(
                    X * s
                    if name in ["vacuum", "reach", "swings"]
                    else -Y if low or name == "twist" else -Z
                ),
            )
        if name == "turn":
            objects[:] = [o for o in objects if o[0][1] > -25]
    elif name in [
        "push",
        "cobra",
        "dog",
        "child",
        "wrist",
        "cat",
        "crawl",
        "frog",
        "pigeon",
    ]:
        yaw = 1.2
        pitch = 0.2
        # Feet point behind the kneeling trainer. Wrist anchors are world coordinates.
        h = V(0, 49, -18)
        c = V(0, 58, 34)
        nod = 0.11
        arch = 0
        if name == "push":
            ang = 0.34 - 0.275 * t
            h = V(0, 14, -72) + 84 * rot(Z, ang, Y)
            c = h + 52 * rot(Z, ang, Y)
        if name == "cobra":
            h = V(0, 11, -10)
            c = h + 52 * rot(Z, 0.09 + 1.1 * t, Y)
            nod = -0.35
            arch = 6 * t
        if name == "dog":
            h = V(0, 75 + 5 * t, -10)
            c = h + 52 * rot(Z, -0.57 - 0.10 * t, Y)
            nod = 0.27
        if name == "child":
            h = V(0, 36 - 13 * t, -49 - 8 * t)
            c = h + 52 * rot(Z, -0.19 + 0.09 * t, Y)
            nod = 0.13
        if name == "wrist":
            h -= t * 12 * Z
            c -= t * 12 * Z
        if name == "cat":
            arch = 10 * d
            nod = -0.8 * d
            c += Y * 4
            h += 3 * Y
        if name == "crawl":
            h += V(0, 4, 24 * t - 12)
            c += V(0, 4, 24 * t - 12)
        if name == "frog":
            yaw = 0.55
            pitch = 0.85
            h = V(0, 35 - 7 * t, -24 - 13 * t)
            c = V(0, 34, 26 - 12 * t)
        if name == "pigeon":
            h = V(0, 16, -11)
            c = h + 52 * rot(Y, 0.43 + 0.38 * t, Z)
            nod = -0.22
        r, f = trunk(h, c, -Y if name != "pigeon" else Z, nod=nod, arch=arch)
        for s in sides:
            a = h + 9 * X * s
            k = V(s * 11, 6, -18)
            b = k - Z * 42 + Y * 2
            ff = -Z
            u = -Y
            w = V(s * 21, 3, 36)
            hand = Z
            e = None
            if name == "push":
                b = V(s * 9, 14, -72)
                k = (a + b) / 2
                ff = -Y
                u = Z
                w = V(s * 26, 3, 58)
            if name == "cobra":
                k = V(s * 10, 7, -52)
                b = V(s * 11, 7, -94)
                w = V(s * 24, 3, 20)
            if name == "dog":
                b = V(s * 11, 9, -57)
                k = (a + b) / 2
                ff = Z
                u = Y
                w = V(20 * s, 3, 72)
                e = (c + 18 * s * r + w) / 2
            if name == "child":
                k = V(s * 22, 7, -20)
                b = V(s * 6, 7, -58)
                w = V(s * 23, 3, 52)
            if name == "wrist":
                hand = -Z
            if name == "crawl":
                q = min(1, max(0, 2 * t - (s > 0)))
                q2 = min(1, max(0, 2 * t - (s < 0)))
                q = q * q * (3 - 2 * q)
                q2 = q2 * q2 * (3 - 2 * q2)
                b = V(s * 13, 15 + 10 * sin(pi * q), -65 + 24 * q)
                ff = -Y
                u = Z
                k = joint(a, b, Z, 42)
                w = V(21 * s, 3 + 10 * sin(pi * q2), 21 + 24 * q2)
            if name == "frog":
                k = V(s * 43, 6, -29)
                b = k - 42 * Z + Y * 2
                e = V(s * 23, 5, 27)
                w = e + 27 * Z
            if name == "pigeon":
                if s == 1:
                    k = V(25, 6, 26)
                    b = V(-13, 7, 10)
                    ff = -X
                    u = Z
                else:
                    k = V(-10, 6, -52)
                    b = V(-12, 7, -94)
                w = V(s * 33, 3, 34)
            leg(a, k, b, ff, u)
            arm(c + 18 * s * r, w, e, pole=-Z + s * X * 0.4, hand=hand)
    elif name in ["wall", "split"]:
        yaw = 1.18
        h = V(0, 114, -6)
        c = V(0, 62, 0)
        r, f = trunk(h, c, Z, nod=0.65)
        for s in sides:
            a = h + 9 * s * X
            ang = -0.19 if s == 1 else -0.19 + (0.72 if name == "split" else 0.075) * t
            b = a + 85 * rot(Y, ang, Z)
            leg(a, (a + b) / 2, b, Z, -Y)
            arm(c + r * 18 * s, V(-s * 21, 3, 2), pole=-Z, hand=Z)
            rod(V(s * 38, 0, -30), V(s * 38, 202, -30), 2, steel)
        for y in [10, 95, 185]:
            rod(V(-38, y, -30), V(38, y, -30), 2, steel)
    elif name == "dip":
        yaw = 0.82
        c = V(0, 142 - 32 * t, 12 * t)
        h = c - 52 * rot(Y, 0.22 * t, Z)
        trunk(h, c)
        for s in sides:
            a = h + s * 10 * X
            k = a - 40 * Y + 9 * Z
            b = k - 14 * Y - 39 * Z
            leg(a, k, b, -Y, Z)
            w = V(s * 26, 85, 0)
            arm(c + X * s * 18, w, pole=-Z + s * 0.24 * X)
            rod(w - 35 * Z - Y * 3, w + 35 * Z - Y * 3, 3.4, steel)
            for z in [-24, 24]:
                rod(V(s * 26, 0, z), V(s * 26, 83, z), 3, pad)
    elif name in ["lunge", "ball", "flexor", "hamstring", "couch"]:
        yaw = 1.22
        pitch = 0.18
        h = V(0, 49, -14)
        ang = 0
        turn = 0
        if name == "flexor":
            h += V(0, -3 * t, 16 * t)
        if name == "hamstring":
            h -= V(0, 1, 27 * t)
            ang = 0.96 * t
        if name == "couch":
            ang = 1.32 * (1 - t)
            rod(V(-32, 0, -53), V(13, 0, -53), 4, violet)
            for s in sides:
                rod(V(s * 31, 0, -68), V(s * 31, 119, -68), 2, steel)
            for y in [5, 46, 89, 115]:
                rod(V(-31, y, -68), V(31, y, -68), 2, steel)
        if name == "ball":
            turn = 0.97 * d
            yaw = 0.46
        if name == "lunge":
            ang = 1.46
            turn = 1.36 * t
            yaw = 0.54
            pitch = 0.24
        c = h + 52 * rot(Y, ang, Z)
        r, f = trunk(h, c, turn=turn, nod=0.05)
        for s in sides:
            a = h + 9 * s * X
            if s < 0:
                k = V(-12, 7, -37 if name == "hamstring" else -16)
                b = k - 42 * Z + Y
                if name == "couch":
                    k = V(-13, 9, -46)
                    b = V(-13, 50, -57)
                if name == "lunge":
                    b = V(-11, 15, -95)
                    k = (a + b) / 2
                leg(
                    a,
                    k,
                    b,
                    Y if name == "couch" else -Y if name == "lunge" else -Z,
                    Z if name == "lunge" else -Z if name == "couch" else -Y,
                )
            else:
                b = V(25 if name == "lunge" else 14, 7, 46 if name == "lunge" else 31)
                k = joint(a, b, Z, 42)
                leg(
                    a,
                    k,
                    b,
                    rot(Z, 1.12 * t, Y) if name == "hamstring" else Z,
                    rot(Y, 1.12 * t, -Z) if name == "hamstring" else Y,
                )
            a = c + 18 * r * s
            w = h + X * s * 15 + Z * 9
            if name == "hamstring":
                w = a - 53 * Y + Z * 12
            if name == "couch":
                w = a - 54 * Y + Z * 14
                w[1] = max(3, w[1])
            if name == "ball":
                p = c + f * 37 - Y * 12
                w = p + 12 * s * r
                orb(p, 13, violet)
            if name == "lunge":
                w = V(-19, 3, 41) if s < 0 else a + (50 + 9 * t) * rot(-Y, pi * t, X)
            arm(
                a,
                w,
                pole=-Z if name != "ball" else -Y,
                hand=Z if (name == "couch" or (name == "lunge" and s < 0)) else None,
            )
    elif name in [
        "rotate",
        "switches",
        "weighted",
        "ison",
        "extension",
        "breathe",
        "seiza",
    ]:
        yaw = {
            "rotate": 0.68,
            "switches": 0.07,
            "ison": 0.14,
            "weighted": 0.33,
            "extension": 1.12,
            "breathe": 0.08,
            "seiza": 1.08,
        }[name]
        pitch = 0.51 if name in ["switches", "ison", "weighted"] else 0.21
        seat = name in ["extension", "rotate", "ison"]
        h = Y * (61 if seat else 13)
        if seat:
            bench(43 * Y)
        if name == "seiza":
            h = V(0, 47 - 22 * t, -31 * t)
        c = h + 52 * Y
        if name == "breathe":
            c += 1.8 * t * Y
        if name == "rotate":
            c += Z * 13
        trunk(h, c, waist=0.96 + 0.11 * t if name == "breathe" else 1)
        for s in sides:
            a = h + X * 9 * s
            k = a + Z * 42
            b = k - 43 * Y
            ff = Z
            u = Y
            w = k + 9 * Y
            e = None
            if name == "extension":
                b = k + 45 * rot(-Y, 1.53 * t if s > 0 else 0, Z)
                ff = rot(Z, 1.53 * t if s > 0 else 0, Y)
                u = rot(Y, 1.53 * t if s > 0 else 0, -Z)
                w = h + 24 * s * X - 8 * Y
                if s > 0:
                    orb(b + 7 * u, [9, 8, 9], pad, basis(u, ff))
                    rod(b + 7 * u - 9 * X, b + 7 * u + 9 * X, 5, violet)
            if name == "rotate":
                if s > 0:
                    k = V(29, 83, 31)
                    b = V(29, 46, 55)
                    rod(b - 16 * X - 7 * Y, b + 16 * X - 7 * Y, 5, pad)
                    rod(b - 7 * Y, b - 48 * Y, 3, steel)
                    e = k + 7 * Y
                    w = e + 28 * rot(Z, 1.47 * t, Y)
                    bell(w)
                else:
                    b = V(-19, 8, 46)
                    k = joint(a, b, Z, 43)
                    w = k + 8 * Y
            if name in ["weighted", "ison"]:
                cable = name == "ison"
                op = 1 - t if cable else t
                b = V(s * 6, 32 if cable else 9, 46)
                ff = Z
                u = s * X
                k = joint(a, b, rot(Y, 1.32 * op + 0.12, s * X), 42)
                m = a * 0.27 + k * 0.73
                if cable:
                    w = h + s * 29 * X - 9 * Y
                    anchor = V(95 * s, 9, 8)
                    orb(m, [11, 6, 11], violet, basis(k - a, X))
                    rod(m, anchor, 1.25, sock)
                    orb(anchor, 6, steel)
                    orb(anchor + Y * 2, 3, dark)
                    rod(anchor - 8 * Y, anchor - 8 * Y + s * 10 * X, 5, pad)
                else:
                    w = m + Y * 12 + s * X * 4
                    bell(w, Z)
                    rod(V(39 * s, 0, -16), V(39 * s, 102, -16), 2, pad)
                    for height in [8, 52, 98]:
                        rod(V(39 * s, height, -16), V(0, height, -16), 2, pad)
            if name == "switches":
                b = V(40 * s, 7, 42)
                k = joint(a, b, rot(Y, 1.305 * d, X), 43)
                ff = Z
                u = rot(Y, 1.45 * d, X)
                w = V(s * 34, 3, -19)
            if name == "breathe":
                k = V(44 * s, 10, 26)
                b = V(-s * 12, 8, 40 + 7 * s)
                ff = -s * X
                u = Y
                w = k + Y * 9
                # Two directional markers moving with the rib cage.
                tip = c + X * s * (48 + 10 * t) - 20 * Y
                direction = s * min(1, max(-1, 6 * sin(phase)))
                for j in [-1, 1]:
                    rod(tip, tip - direction * X * 6 + j * 5 * Y, 1.5, accent)
                rod(tip, tip - 12 * direction * X, 1.4, accent)
            if name == "seiza":
                k = V(12 * s, 7, 4)
                b = k - 43 * Z + Y
                ff = -Z
                u = -Y
                w = h + X * s * 13 + Z * (21 + 3 * t)
            leg(a, k, b, ff, u)
            arm(
                c + 18 * X * s,
                w,
                e,
                pole=s * X - Z,
                hand=Z if name == "switches" else None,
            )
    elif name == "pullover":
        yaw = 1.19
        pitch = 0.22
        h = V(0, 54, 11)
        c = h - Z * 52
        bench(V(0, 34, -46))
        trunk(h, c, Y)
        p = c + 60 * rot(Y, 1.53 * t, -Z)
        bell(p, rot(Y, 1.53 * t, -Z))
        for s in sides:
            a = h + 9 * s * X
            k = a + V(8 * s, -4, 42)
            b = k - Y * 43
            leg(a, k, b)
            arm(c + 18 * s * X, p + 4 * X * s, pole=s * X - Z)
    elif name in ["roll", "towel"]:
        yaw = 1.28
        pitch = 0.4
        roll = name == "roll"
        a = V(0, 12 if roll else 7, 4.7 * d if roll else 0)
        rod(a + Y * 28 + Z * 3, a, 4.4, skin)
        orb(a, 4.7, skin)
        rod(a + Y * 10 + Z, a + Y * 37 + Z * 3, 5.4, skin)
        orb(a - Y * 2 + Z, [5, 4.7, 6], skin)
        orb(a - Y * 2 + Z * 8, [5.6, 3.7, 10], skin)
        orb(a - Y * 3 + Z * 14, [6, 3.6, 4], skin)
        for i in range(5):
            base = a + V(i * 2.35 - 4.5, -3.4, 15)
            kn = base + Z * 3 + Y * (0 if roll else 2.2 * t)
            end = (
                kn
                + Z * (3.1 - i * 0.35 - (0 if roll else t * 3.4))
                - Y * (0.6 if roll else 1.4 + 2 * t)
            )
            rod(base, kn, 1.54 - i * 0.1, skin)
            rod(kn, end, 1.42 - i * 0.09, skin)
            orb(end, [1, 0.65, 1.1], (216, 154, 124))
        if roll:
            orb(V(0, 3.6, 8), 3.6, violet)
            orb(V(3.4, 3.6 + 1.7 * sin(1.6 * d), 8 + 1.7 * cos(1.6 * d)), 0.49, sole)
        else:
            for j in range(44):
                z = 15 - 2 * t + j * 0.55
                y = (
                    0.36
                    + t * 3.4 * max(0, 1 - abs(j - 16) / 6)
                    + t * 2 * max(0, 1 - abs(j - 29) / 5)
                )
                rod(
                    V(-10, y, z), V(10, y, z), 0.72, accent if j in [37, 40] else violet
                )
    else:
        raise KeyError(name)
    return yaw, pitch
