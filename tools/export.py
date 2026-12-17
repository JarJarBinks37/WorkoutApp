from trainer import *
import trainer, os

lib = ct.CDLL(os.environ.get("TRAINER_SHADER", "work/shade.so"))


def draw(name, a):
    yaw, pitch = scene(name, (1 - cos(a)) / 2, -cos(a), a)
    cam = rot(Z, yaw, X)
    B = np.array([rot(X, yaw, -Z), rot(-Y, pitch, cam), rot(cam, pitch, Y)])
    return [(B @ p, B @ m, col, g) for p, m, col, g in trainer.objects]


def frames(name, count, render=draw, size=480):
    allframes = [render(name, 2 * pi * i / count) for i in range(count)]
    n = 640
    corners = np.array(
        [
            p[:2] + s * np.linalg.norm(m[:2], axis=1)
            for frame in allframes
            for p, m, col, g in frame
            for s in [-1, 1]
        ]
    )
    center = (corners.min(0) + corners.max(0)) / 2
    scale = (n - 48) / np.ptp(corners, axis=0).max()
    for frame in allframes:
        p, m, c, g = map(np.array, zip(*frame))
        p[:, :2] -= center
        p *= scale
        p[:, :2] += n / 2
        m *= scale
        inv = np.linalg.inv(m @ m.transpose(0, 2, 1))
        vals = np.ascontiguousarray(
            np.column_stack(
                (
                    p,
                    inv[:, *np.triu_indices(3)],
                    np.linalg.norm(m[:, :2], axis=2),
                    c,
                    g,
                    g,
                )
            ),
            dtype="f",
        )
        buf = np.zeros((n, n, 4), dtype="uint8")
        lib.shade(
            n, len(frame), ct.c_void_p(vals.ctypes.data), ct.c_void_p(buf.ctypes.data)
        )
        yield Image.fromarray(buf).resize((size, size), Image.Resampling.LANCZOS)


def export(name):
    fast = name in ["pogo", "hops"]
    count = 24 if fast else 72
    # Poses are cosine-driven, except for the inhale/exhale arrow direction.
    from itertools import islice

    stream = frames(name, count)
    if name == "breathe":
        imgs = list(stream)
    else:
        imgs = list(islice(stream, count // 2 + 1))
        imgs.extend(imgs[-2:0:-1])
    out = "assets/practice/" + name
    imgs[count // 2].save(out + "-still.webp", quality=90)
    durations = [42 if fast else 54] * count
    if name in {"squat", "wall", "balance", "dog", "child", "seiza", "couch", "pigeon"}:
        durations[count // 2] += 1500
    imgs[0].save(
        out + ".webp",
        save_all=True,
        append_images=imgs[1:],
        duration=durations,
        loop=0,
        quality=83,
        method=3,
    )
    print(name, flush=True)


if __name__ == "__main__":
    import re

    for name in sys.argv[1:] or re.findall(
        r'"id": "([a-z]+)"', Path("catalog.js").read_text()
    ):
        export(name)
