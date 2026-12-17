"""Run with python tests/library.py (requires Playwright and Chromium)."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from shutil import which
from PIL import Image
from hashlib import sha256
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(root)))
Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/"
# Expose private data only in the test browser.
html = (
    (root / "index.html")
    .read_text()
    .replace(
        "renderExercises();",
        """
window.inspectApp = {PROGRAM, EXERCISE_GROUPS, EXERCISE_CUES, startWorkout,
  enterStep, buildSequence, session:()=>session};
renderExercises();""",
    )
)


def check(browser, size, mobile):
    p = browser.new_page(
        viewport=size,
        is_mobile=mobile,
        has_touch=mobile,
        device_scale_factor=2 if mobile else 1,
    )
    p.set_default_timeout(3000)
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.route(url, lambda route: route.fulfill(content_type="text/html", body=html))
    p.goto(url)
    p.evaluate(
        "localStorage.hiitProgress=JSON.stringify({'2026-01-01':{week:1, day:1, at:1767225600000}})"
    )
    p.reload()
    state = p.evaluate("JSON.stringify(localStorage)")
    click = p.tap if mobile else p.click
    click("#tabExercises")
    ex = "[aria-controls=list-Exercises]"
    mv = "[aria-controls=list-Movements]"

    def expanded():
        return p.eval_on_selector_all(
            ".acc-header", "nodes=>nodes.map(n=>n.ariaExpanded)"
        )

    assert expanded() == ["false", "false"]
    assert p.evaluate("""()=>{
      const names=inspectApp.EXERCISE_GROUPS.flatMap(g=>g.items);
      const program=new Set(Object.values(inspectApp.PROGRAM).flatMap(w=>Object.values(w)
        .flatMap(day=>day.ex.map(e=>e[1].replace(/ *\\(R\\/L\\)$/,'')))));
      const rows=[...document.querySelectorAll('.acc-item')];
      return names.length===111 && program.size===111 && names.every(n=>program.has(n)
        && inspectApp.EXERCISE_CUES[n] && bodyAreas.includes(primaryArea[n]))
        && Object.keys(primaryArea).length===111 && rows.length===151
        && new Set(rows.map(r=>r.id)).size===151 && movements.length===40
        && new Set(movements.map(m=>m.name)).size===40
        && movements.every(m=>bodyAreas.includes(m.area)&&!program.has(m.name)
          && m.cue)
        && !document.querySelector('.acc-item img');
    }"""), errors
    hashes = set()
    for key in p.evaluate("movements.map(m=>m.id)"):
        path = root / "assets/practice" / f"{key}.webp"
        loop = Image.open(path)
        still = Image.open(path.with_name(key + "-still.webp"))
        assert loop.n_frames >= 24 and still.size == loop.size and still.mode == "RGBA"
        start = loop.tobytes()
        loop.seek(loop.n_frames // 2)
        assert loop.tobytes() != start
        hashes.add(sha256(path.read_bytes()).digest())
    assert len(hashes) == 40
    p.focus(ex)
    p.keyboard.press("Enter")
    assert expanded() == ["true", "false"]
    click(mv)
    assert expanded() == ["true", "true"]
    p.focus(ex)
    p.keyboard.press("Space")
    assert expanded() == ["false", "true"]
    query = "#exercisesList input"
    area = "#exercisesList select"
    for word in ["KB swings", "kettlebell swings", "KB-swings"]:
        p.fill(query, word)
        assert p.inner_text(".acc-item") == "KB Swings"
    p.fill(query, "push up")
    assert expanded() == ["true", "true"]
    p.select_option(area, "Chest")
    assert p.locator("#list-Movements button").count() == 1
    click(ex)
    assert expanded() == ["false", "true"]
    click("#push")
    p.keyboard.press("Escape")
    assert p.input_value(query) == "push up" and p.input_value(area) == "Chest"
    p.fill(query, "missing")
    assert p.is_visible("#emptyLibrary") and not p.locator(".acc-group h2").count()
    click("#clearLibrary")
    assert expanded() == ["false", "true"]
    p.fill(query, "meditation")
    assert p.is_visible("#breathe")
    p.fill(query, "")
    for item in p.evaluate("movements"):
        sel = "#" + item["id"]
        p.eval_on_selector(sel, "n=>n.scrollIntoView({block:'center'})")
        position = p.evaluate("document.querySelector('#screen-exercises').scrollTop")
        click(sel)
        assert p.inner_text("#infoName") == item["name"]
        p.wait_for_function("document.querySelector('.practice img')?.naturalWidth>0")
        assert p.is_visible(".practice img") and p.inner_text("#infoCue") == item["cue"]
        assert p.evaluate(
            "document.querySelector('.info-card').scrollWidth<=document.querySelector('.info-card').clientWidth"
        )
        assert (
            p.locator(".practice img").get_attribute("src")
            == "assets/practice/" + item["id"] + ".webp"
        )
        if item["id"] == "ison":
            click(".figure-btn")
            assert "Play" in p.inner_text(".figure-btn")
            click(".figure-btn")
        click("#btnInfoClose")
        assert p.evaluate("document.activeElement.id") == item["id"]
        assert position == p.evaluate(
            "document.querySelector('#screen-exercises').scrollTop"
        )
    p.emulate_media(reduced_motion="reduce")
    p.focus("#weighted")
    p.keyboard.press("Enter")
    assert "Play" in p.inner_text(".figure-btn")
    p.keyboard.press("Tab")
    assert p.evaluate("document.activeElement.className") == "figure-btn"
    p.keyboard.press("Escape")
    p.emulate_media(reduced_motion="no-preference")
    p.fill(query, "KB swings")
    click("#ex-kb-swings")
    assert p.is_visible('img[src="assets/demos/kb-swings.webp"]')
    click("#btnInfoClose")
    assert state == p.evaluate("JSON.stringify(localStorage)")
    p.evaluate("inspectApp.startWorkout(1,1);inspectApp.enterStep(1)")
    click("#btnInfo")
    assert p.is_visible('img[src="assets/demos/cobra-dog.webp"]') and p.evaluate(
        "inspectApp.session().paused"
    )
    click("#btnInfoClose")
    assert not p.evaluate("inspectApp.session().paused")
    # Verify all original Day 1 clips including both sides and the still fallback.
    steps = p.evaluate(
        "inspectApp.session().seq.map((s,i)=>({...s,i})).filter(s=>s.type==='exercise' && s.round===1)"
    )
    assert len(set(s["label"] for s in steps)) == 9
    for step in steps:
        p.evaluate("i=>inspectApp.enterStep(i)", step["i"])
        click("#btnInfo")
        p.wait_for_function("document.querySelector('.practice img')?.naturalWidth>0")
        assert p.inner_text("#infoName") == step["label"]
        assert (
            p.locator(".practice img").evaluate("img=>img.style.transform")
            == "scaleX(-1)"
        ) == (step["side"] == "LEFT")
        click(".figure-btn")
        p.wait_for_function(
            "document.querySelector('.practice img')?.src.endsWith('-still.webp') && document.querySelector('.practice img').naturalWidth>0"
        )
        click("#btnInfoClose")
        assert not p.evaluate("inspectApp.session().paused")
    assert not errors, errors
    print("Passed", size)
    p.close()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which("chromium"))
    check(browser, dict(width=375, height=667), True)
    check(browser, dict(width=1440, height=900), False)
    browser.close()
server.shutdown()
