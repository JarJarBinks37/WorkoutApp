"""Week 1 Day 2. Render with python3 tools/day_two.py [clip ...].

Y is height, Z is forward and -X is the athlete's right. Distances use
the existing trainer rig's units. The same camera frames a complete loop.
"""
from math import asin, atan2, cos, pi, sin, sqrt
from pathlib import Path
import sys

import numpy as np
import trainer
from trainer import (X, Y, Z, V, arm, basis, joint, leg, orb, rod, rot,
                     skin, trunk, unit)
from export import frames

SIDES = (-1, 1)


def smooth(t, start, end):
    v = max(0, min(1, (t - start) / (end - start)))
    return v * v * (3 - 2 * v)


def pulse(t, a, b, c, d):
    return smooth(t, a, b) - smooth(t, c, d)


def kettlebell(base, axis=X):
    """Bell sits on a flat base. Return the center of its handle."""
    purple = (69, 41, 148)
    steel = (43, 39, 57)
    center = base + 9 * Y
    orb(center, [10.5, 9, 10.5], purple, gloss=19)
    orb(base + 1.65 * Y, [7, 1.65, 7], purple)
    top = center + 15 * Y
    for s in SIDES:
        # Round the handle corners and join the horns to the casting.
        points = [center + s * axis * 7 + 4 * Y, top + s * axis * 10 - 4 * Y]
        for i in range(1, 6):
            angle = i * pi / 10
            points.append(top + s * axis * (6 + 4 * cos(angle)) + Y * (4 * sin(angle) - 4))
        for a, b in zip(points, points[1:]):
            rod(a, b, 1.85, steel, 0.85)
            orb(a, 1.8, steel)
    rod(top - 6.5 * axis, top + 6.5 * axis, 1.95, steel)
    normal = np.cross(axis, Y)
    for s in SIDES:
        orb(center + s * normal * 10, [4, 0.9, 4], steel, basis(normal, Y))
    return top


def grasp(a, grip, axis, pole):
    # Wrist and finger positions follow the handle, not the elbow.
    elbow = joint(a, grip, pole, 30)
    wrist = grip + 4 * unit(elbow - grip)
    arm(a, wrist, elbow)
    orb(grip, [4.25, 5.5, 4.25], skin, basis(axis, Z if abs(axis[2]) < .9 else X))
    outward = unit(np.cross(axis, unit(elbow - grip)))
    for i in (-1.5, -.5, .5, 1.5):
        orb(grip + i * 2.1 * axis + outward * 2.6, 1.65, skin)


def lift(t, clean):
    if clean:
        # Pause on the floor at the seam and rack after hip extension.
        rise = pulse(t, .085, .39, .61, .92)
        catch = pulse(t, .21, .45, .56, .84)
        depth = 1 - rise
        lean = .88 * depth
        hip = V(0, 92.7 - 43.7 * depth, -26 * depth)
        stance = 20
    else:
        depth = pulse(t, .03, .32, .36, .64)
        lean = .37 * depth
        hip = V(0, 92 - 49 * depth, -23 * depth)
        stance = 24
    chest = hip + rot(Y, lean, Z) * 52
    press = 0 if clean else pulse(t, .525, .735, .78, .985)
    # Give the bell space above the brow before the head returns to neutral.
    nod = -.66 * lean - .19 * pulse(press, .26, .62, .89, 1)
    trunk(hip, chest, rot(Z, lean, -Y), nod=nod)
    if clean:
        # Keep the load beneath the shoulders until it passes the knees.
        grip_height = 24 + (chest[1] - 49 - 52*cos(.88)) + 61 * catch
        base = V(0, grip_height - 24, 7 + 17 * rise + 3 * sin(pi * rise))
        horns = smooth(catch, .45, .94)
    else:
        # Clear the face before stacking the weight above the shoulders.
        base = chest + V(0, -22 + 62 * press, 26 - 21 * smooth(press, .78, 1))
        horns = 1
    handle = kettlebell(base)
    for s in SIDES:
        ankle = V(stance * s, 7.4, 0)
        a = hip + X * s * 9
        knee = joint(a, ankle, Z + s * X * .56, 43)
        leg(a, knee, ankle, rot(Z, s * .32, X))
        grip = handle + s * X * (4.7 + 5 * horns) - Y * 5 * horns
        grasp(chest + X * 18 * s, grip, rot(X, -s * horns * pi/2, Y),
              s * X * .57 - Y - .35 * Z)
    return (-.82 if clean else -.66), .11


def lunge(t):
    front = -1 if t < .5 else 1
    t = (2 * t) % 1
    step = pulse(t, .025, .31, .715, .975)
    down = pulse(t, .06, .385, .66, .96)
    twist = front * .94 * pulse(t, .30, .497, .555, .735)
    hip = V(front * 4 * down, 93 - 41 * down, -34 * down)
    lean = .105 * down
    chest = hip + rot(Y, lean, Z) * 52
    r, f = trunk(hip, chest, rot(Z, lean, -Y), turn=twist, nod=-lean)
    for s in SIDES:
        a = hip + X * s * 9
        back = step if s != front else 0
        pitch = 1.32 * back
        ankle = V(12 * s, 7.4 + 11 * back + 13 * sin(pi * back), -82 * back)
        knee = joint(a, ankle, Z + X * .085 * s, 43)
        leg(a, knee, ankle, rot(Z, pitch, -Y), rot(Y, pitch, Z))
        arm(chest + r * s * 18, chest + f * 32 + r * s * 4 - Y * 2,
            pole=-Y + s * .45 * r)
    return -.74, .15


def plank(rock=0):
    # Pivot around a planted toe. Two circle intersection in the sagittal
    # plane keeps the arms and head-to-heel line rigid when rocking.
    angle = .62 * rock
    foot = rot(-Y, angle, -Z)
    up = rot(Z, angle, -Y)
    ankle = V(0, 0, -73) - 18 * foot + 5 * up
    # Account for the rounded toe cap as the shoe pivots.
    ankle[1] = max(
        10 * cos(angle) - 3 * sin(angle) + sqrt(
            (8 * cos(angle))**2 + (3.8 * sin(angle))**2),
        5 * cos(angle) - 5 * sin(angle) + sqrt(
            (13 * cos(angle))**2 + (2.4 * sin(angle))**2))
    wrist = V(0, 5, 62)
    delta = wrist - ankle
    dist = np.linalg.norm(delta)
    along = (138**2 + dist**2 - 57**2) / (2 * dist)
    direction = unit(delta)
    chest = ankle + along * direction + sqrt(138**2 - along**2) * np.cross(direction, X)
    hip = chest + 52 * unit(ankle - chest)
    return ankle, hip, chest, wrist, foot, up


def plank_work(t, climber):
    ankle, hip, chest, wrist, foot, up = plank(0 if climber else -cos(2*pi*t))
    if climber:
        # A small pelvic rise clears the moving knee without bending the
        # weight-bearing leg. Bring the hips back down at full crossover.
        elevation = 6.5 * sin(pi * sin(2*pi*t)**2)
        theta = asin((hip[1] + elevation - ankle[1]) / 86)
        hip = ankle + 86 * rot(Z, theta, Y)
    trunk(hip, chest, -Y, nod=-.12)
    for s in SIDES:
        a = hip + 9 * s * X
        b = ankle + 9 * s * X
        knee = (a + b) / 2
        ff, uu = foot, up
        if climber:
            # Sweep the thigh under the torso, then across the midline.
            # The opposite foot and both palms remain planted throughout.
            drive = max(0, -s * sin(2*pi*t))**2
            theta = atan2(hip[1] - ankle[1], hip[2] - ankle[2])
            flex = theta + (pi - .49 - theta) * drive
            cross = .59 * drive**2
            knee = a + 43 * rot(rot(-Z, flex, -Y), cross, -s * X)
            # Solve the lower leg at a low foot height through the tuck.
            y = 18 + drive * 5
            dx = s * 13 * drive
            b = knee + V(dx, y - knee[1], -sqrt(43**2 - dx**2 - (y-knee[1])**2))
            ff, uu = rot(-Y, .68*drive, -Z), rot(Z, .68*drive, -Y)
        leg(a, knee, b, ff, uu)
        a = chest + s * X * 18
        b = wrist + s * X * (27 if climber else 20)
        arm(a, b, (a + b) / 2, hand=Z, planted=True)
    return (-.045, .082) if climber else (-1.43, .115)


def offset(t):
    ankle, hip, chest, wrist, foot, up = plank()
    depth = .5 - .5 * cos(2*pi*t)
    angle = asin((chest[1] - ankle[1] - 31 * depth) / 138)
    hip = ankle + 86 * rot(Z, angle, Y)
    chest = hip + 52 * rot(Z, angle, Y)
    trunk(hip, chest, -Y, nod=-.12)
    handle = kettlebell(V(-31, 0, 58), Z)
    for s in SIDES:
        a = hip + s * X * 9
        b = ankle + s * X * 10
        leg(a, (a+b)/2, b, foot, up)
        shoulder = chest + 18 * s * X
        pole = -Z + X * s * .59
        if s == -1:
            grasp(shoulder, handle, Z, pole)
        else:
            palm = wrist + X * 26
            arm(shoulder, palm, joint(shoulder, palm, pole, 28.9), hand=Z, planted=True)
    return -1.01, .235


def rows(t):
    side = -1 if t < .5 else 1
    t = (2 * t) % 1
    reach = pulse(t, 0, .195, .805, 1)
    row = pulse(t, .20, .49, .53, .80)
    hip = V(0, 55, -18)
    chest = V(-side * 3 * reach, 61, 34)
    trunk(hip, chest, -Y, nod=-.15)
    handle = kettlebell(V(side * 24 * row, 28 * row, 33 - 24 * row), Z)
    for s in SIDES:
        a = hip + 9 * s * X
        knee = V(s * 12, 12, -17)
        leg(a, knee, V(s * 13, 18, -59.5), -Y, Z)
        a = chest + 18 * s * X
        palm = V(22 * s, 5, 36)
        pole = -Z + .35 * s * X
        if s == side and reach > 0:
            grip = (1 - reach) * palm + reach * handle + Y * 7 * sin(pi * reach)
            if reach > .8:
                grasp(a, grip, Z, pole)
            else:
                elbow = joint(a, grip, pole, 28.1 + 2.375 * reach)
                arm(a, grip, elbow, hand=Z if reach < .34 else None, planted=True)
        else:
            arm(a, palm, joint(a, palm, pole, 28.1), hand=Z, planted=True)
    return -.64, .105


def burpee(t):
    # Fold first, keep the hands grounded during both hops, then stand.
    t = 2 * min(t, 1 - t)
    fold = smooth(t, .035, .505)
    hop = smooth(t, .55, .955)
    lift = sin(pi * hop)
    ankle, hip, extended, wrist, _, _ = plank()
    hip = (1-hop)*V(0, 93 - 55*fold, 10 - 26*fold) + hop*hip + 14*lift*Y
    pitch = 1.26 * fold
    chest = hip + rot(Y, pitch, Z) * 52
    if hop:
        # Plant the arms as the feet leave the floor.
        angle = atan2(extended[2]-wrist[2], extended[1]-wrist[1])
        chest = wrist + 57 * rot(Y, -.50 * (1-hop) + angle*hop, Z)
        pitch = asin((hip[1] - chest[1])/52) + pi/2
        hip = chest - 52 * rot(Y, pitch, Z)
    trunk(hip, chest, rot(Z, pitch, -Y), nod=-.14*fold)
    for s in SIDES:
        a = hip + X * s * 9
        b = V(s*(18-9*hop), 7.4+10.6*hop+14*lift, 10+(ankle[2]-10)*hop)
        k = joint(a, b, Z - Y + X*s*1.4*(1-hop), 43)
        leg(a, k, b, rot(Z, pi/2*hop, -Y), rot(Y, pi/2*hop, Z))
        a = chest + X * s * 18
        palm = wrist + X * s * 22
        # Rotate the extended arms into the plant before kicking back.
        alpha = smooth(t, .09, .505)
        b = palm if hop else a + 57 * rot(-Y, .05 + .45*alpha, Z) + X*s*4
        b[1] = max(5, b[1])
        arm(a, b, (a+b)/2, hand=Z if alpha > .86 else None, planted=True)
    return -1.23, .14


# Duration in frames, reduced-motion pose, movement function.
CLIPS = {
    'double-hand-dead-clean': (72, 35, lambda t: lift(t, True)),
    'goblet-squat-press': (96, 32, lambda t: lift(t, False)),
    'rotational-reverse-lunge': (144, 37, lunge),
    'high-plank-leans': (60, 30, lambda t: plank_work(t, False)),
    'offset-pushup': (60, 24, offset),
    'alt-bear-crawl-rows': (120, 30, rows),
    'half-burpee': (72, 36, burpee),
    'cross-body-mtn-climbers': (48, 12, lambda t: plank_work(t, True)),
}


def draw(name, angle):
    trainer.objects = []
    yaw, pitch = CLIPS[name][2](angle / (2*pi))
    cam = rot(Z, yaw, X)
    view = np.array([rot(X, yaw, -Z), rot(-Y, pitch, cam), rot(cam, pitch, Y)])
    return [(view @ p, view @ m, color, gloss) for p, m, color, gloss in trainer.objects]


def export(name):
    count, still, _ = CLIPS[name]
    images = list(frames(name, count, draw, 520))
    path = Path('assets/demos') / name
    images[still].save(str(path) + '-still.webp', quality=92)
    # Millisecond timestamps with no cumulative rounding error.
    times = [round(i * 1000 / 24) for i in range(count+1)]
    images[0].save(path.with_suffix('.webp'), save_all=True, append_images=images[1:],
                   duration=[b-a for a, b in zip(times, times[1:])],
                   loop=0, quality=86, method=4)
    print(name, flush=True)


if __name__ == '__main__':
    for name in sys.argv[1:] or CLIPS:
        export(name)
