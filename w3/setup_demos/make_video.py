"""Turn a setup_demos/<folder>/screenshots/ set into a silent captioned video.

Each step: the screenshot, a caption for the Mac (the screenshots are from a Mac), and a blue
box with the Windows equivalent. Also writes steps.md, the same text for screen readers.

    python3 make_video.py 00_desktop-folder
"""
import subprocess, sys, tempfile, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
BG = "#FFFFFF"
INK = "#1A1A1A"
MAC_BG, MAC_EDGE = "#F2F2F2", "#5D1725"        # light gray, maroon edge
WIN_BG, WIN_EDGE, WIN_INK = "#E6F0FB", "#0A5AB8", "#08356B"  # blue box
FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"
BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

STEPS = {
"00_desktop-folder": {
 "title": "Put your folder on the Desktop",
 "intro": "About two minutes. You need the my-tool-demo.zip file in the Week 13 module.",
 "end": "Done. Next video: open the folder in a Markdown editor.",
 "steps": [
  ("1.png", "In Canvas, open the Week 13 module. Under AI Workshop 3, click my-tool-demo.zip.",
   "Same on Windows."),
  ("1.5.png", "Canvas opens a page that says the file cannot be displayed. That is normal. Click Download my-tool-demo.zip.",
   "Same on Windows."),
  ("2.png", "Your browser shows that the download is done. The zip is now in your Downloads folder.",
   "In Edge or Chrome, the download appears at the top right. Click the folder icon (Show in folder) to open Downloads in File Explorer."),
  ("3.png", "Open Finder, go to Downloads, and drag my-tool-demo.zip onto the Desktop.",
   "In File Explorer, drag my-tool-demo.zip from Downloads onto Desktop in the left panel."),
  ("4.png", "Right-click the zip and choose Open. Your Mac unzips it into a folder next to the zip.",
   "Right-click the zip and choose Extract All. The path in the box ends in \\my-tool-demo. Delete that ending, so the path ends in \\Desktop, and click Extract. Do not double-click the zip and work inside it: Windows only shows a preview, and your changes will not save."),
  ("3.5.png", "A folder called my-tool-demo appears on the Desktop. This is the folder you work in. You can delete the zip.",
   "You see the same folder on the Desktop. If it holds only another my-tool-demo folder, drag that inner folder onto the Desktop and delete the empty one."),
  ("5.png", "Open the folder. You should see assets, docs, README.md and skill. SKILL.md and knowledge.md are inside skill.",
   "You see the same four items. Windows may hide the .md ending, so README.md can show as README. That is fine."),
 ]},
"01_md-editor": {
 "title": "Open your folder in Obsidian",
 "intro": "About three minutes. Watch the Desktop video first: your my-tool-demo folder must be on the Desktop.",
 "end": "Done. Next video: open the same folder in your building tool.",
 "steps": [
  ("1.png", "Search for Obsidian markdown editor and open obsidian.md. Obsidian is free.",
   "Same on Windows."),
  ("2.png", "Click Get Obsidian for macOS. The file goes to your Downloads folder.",
   "The button says Get Obsidian for Windows. The installer, a file ending in .exe, goes to your Downloads folder."),
  ("3.png", "Find the Obsidian file you downloaded. It ends in .dmg. Right-click it and choose Open.",
   "Open Downloads in File Explorer and double-click the Obsidian .exe file. If Windows asks to allow the app to make changes, click Yes."),
  ("4.png", "Drag Obsidian onto the Applications folder. Then open Obsidian from Applications. If your Mac asks whether to open an app from the internet, click Open.",
   "There is nothing to drag. The installer runs by itself and opens Obsidian when it finishes."),
  ("5.png", "The first time, Obsidian opens a welcome screen: go to the next step. If it opens an empty note instead, go to File, then Open Vault.",
   "You also see the welcome screen the first time. If Obsidian opens a note instead, click the vault name at the bottom left and choose Manage vaults."),
  ("6.png", "Next to Open folder as vault, click Open. A vault is just Obsidian's word for a folder.",
   "Same on Windows."),
  ("7.png", "Go to the Desktop, click the my-tool-demo folder (the folder, not the zip), and click Open. If Obsidian asks whether you trust the author, click Trust.",
   "Click Desktop on the left, click my-tool-demo once, then click Select Folder. If Obsidian asks whether you trust the author, click Trust."),
  ("8.png", "Your files appear on the left. Obsidian hides the .md ending, so SKILL is SKILL.md. Open skill and click SKILL or knowledge.",
   "Same on Windows. Obsidian adds a hidden .obsidian folder to save its settings. Leave it alone; your tool ignores it."),
  ("9.png", "Select the sample text under a heading and type your own. Obsidian saves as you type. There is no Save button.",
   "Same on Windows. Never open these files in Word: Word adds formatting that the tool cannot read."),
 ]},
}

def font(p, s): return ImageFont.truetype(p, s)

def wrap(draw, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= width: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def box(draw, x, y, w, label, text, bg, edge, ink, size=34):
    fl, ft = font(BOLD, size), font(FONT, size)
    lines = wrap(draw, text, ft, w - 60 - draw.textlength(label + "  ", font=fl))
    lh = int(size * 1.3); h = 30 + lh * len(lines) + 10
    draw.rounded_rectangle([x, y, x + w, y + h], 14, fill=bg, outline=edge, width=4)
    draw.text((x + 30, y + 20), label, font=fl, fill=edge)
    tx = x + 30 + draw.textlength(label + "  ", font=fl)
    for i, l in enumerate(lines): draw.text((tx, y + 20 + i * lh), l, font=ft, fill=ink)
    return h

def card(lines_big, small=None):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    fb, fs = font(BOLD, 72), font(FONT, 40)
    y = 380
    for l in lines_big:
        d.text(((W - d.textlength(l, font=fb)) / 2, y), l, font=fb, fill="#5D1725"); y += 95
    if small:
        for l in wrap(d, small, fs, 1400):
            d.text(((W - d.textlength(l, font=fs)) / 2, y + 30), l, font=fs, fill=INK); y += 55
    return im

def frame(shot, n, total, mac, win):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    # measure caption boxes first, the screenshot takes the rest
    tmp = ImageDraw.Draw(Image.new("RGB", (W, H)))
    hm = box(tmp, 40, 0, W - 80, "Mac", mac, MAC_BG, MAC_EDGE, INK)
    hw = box(tmp, 40, 0, W - 80, "Windows", win, WIN_BG, WIN_EDGE, WIN_INK)
    top, gap = 70, 18
    avail_h = H - top - hm - hw - 3 * gap - 30
    img = Image.open(shot).convert("RGB")
    from PIL import ImageChops                      # trim empty white margins, keep a small pad
    diff = ImageChops.difference(img, Image.new("RGB", img.size, "#FFFFFF")).convert("L").point(lambda v: 255 if v > 12 else 0)
    bb = diff.getbbox()
    if bb:
        pad = 40; img = img.crop((max(bb[0]-pad, 0), max(bb[1]-pad, 0), min(bb[2]+pad, img.width), min(bb[3]+pad, img.height)))
    s = min((W - 80) / img.width, avail_h / img.height, 1.6)
    img = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS)
    x = (W - img.width) // 2
    im.paste(img, (x, top))
    d.rectangle([x - 1, top - 1, x + img.width, top + img.height], outline="#BBBBBB", width=2)
    d.text((40, 18), f"Step {n} of {total}", font=font(BOLD, 34), fill="#5D1725")
    y = top + img.height + gap
    y += box(d, 40, y, W - 80, "Mac", mac, MAC_BG, MAC_EDGE, INK) + gap
    box(d, 40, y, W - 80, "Windows", win, WIN_BG, WIN_EDGE, WIN_INK)
    return im

def secs(*texts):
    words = sum(len(t.split()) for t in texts)
    return max(5.0, round(words / 2.6 + 2, 1))   # reading time plus a look at the picture

def narration_durations(audio, cards):
    """One card per spoken paragraph: cut at the middle of each pause of 1.2 s or more.
    If <folder>/cuts.txt exists (one time in seconds per line), those cuts win: use it when
    a pause inside a paragraph is as long as the pauses between paragraphs."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(audio), "-af", "silencedetect=noise=-35dB:d=1.2",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    import re
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    total = float(re.search(r"Duration: (\d+):(\d+):([\d.]+)", r).group(3)) + \
        60 * int(re.search(r"Duration: (\d+):(\d+)", r).group(2))
    nxt = starts[1:] + [total]                    # a "part" shorter than 1.5 s is a breath or a click
    cuts = [(s + e) / 2 for s, e, n in zip(starts, ends, nxt) if n - e >= 1.5]
    manual = audio.parent.parent / "cuts.txt"
    if manual.exists():
        cuts = [float(x) for x in manual.read_text().split()]
    if len(cuts) != cards - 1:
        sys.exit(f"narration has {len(cuts)+1} spoken parts, the video has {cards} cards: re-record or adjust")
    marks = [0.0] + cuts + [total]
    return [round(b - a, 3) for a, b in zip(marks, marks[1:])]

def main(name):
    root = Path(__file__).parent / name; spec = STEPS[name]
    shots = root / "screenshots"; n = len(spec["steps"])
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp); items = []
        card([spec["title"]], spec["intro"]).save(tmp / "00.png"); items.append(("00.png", 5))
        for i, (f, mac, win) in enumerate(spec["steps"], 1):
            frame(shots / f, i, n, mac, win).save(tmp / f"{i:02}.png")
            items.append((f"{i:02}.png", secs(mac, win)))
        card(["Done."], spec["end"].replace("Done. ", "")).save(tmp / "99.png"); items.append(("99.png", 4))
        audio = shots / "narration.m4a"          # raw recording stays in the ignored screenshots folder
        if audio.exists():
            items = [(f, d) for f, d in zip([f for f, _ in items], narration_durations(audio, len(items)))]
        lst = "".join(f"file '{tmp/f}'\nduration {s}\n" for f, s in items) + f"file '{tmp/items[-1][0]}'\n"
        (tmp / "list.txt").write_text(lst)
        out = root / f"{name}.mp4"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt")]
        maps = ["-map", "0:v"]
        if audio.exists():
            cmd += ["-i", str(audio)]; maps += ["-map", "1:a", "-c:a", "aac", "-b:a", "128k"]
        vtt = root / "captions.vtt"
        if vtt.exists():                          # soft captions inside the mp4; the .vtt also goes to Canvas
            cmd += ["-i", str(vtt)]; maps += ["-map", f"{2 if audio.exists() else 1}:s", "-c:s", "mov_text",
                                              "-metadata:s:s:0", "language=eng"]
        subprocess.run(cmd + maps + ["-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-t", str(round(sum(s for _, s in items), 3)),
                                     "-movflags", "+faststart", str(out)], check=True)
        if "--frames" in sys.argv:
            import shutil; shutil.copytree(tmp, root / "_frames", dirs_exist_ok=True)
    md = [f"# {spec['title']}", "", spec["intro"], "", "The video's screenshots are from a Mac. Each step also gives the Windows equivalent.", ""]
    for i, (f, mac, win) in enumerate(spec["steps"], 1):
        md += [f"{i}. **Mac:** {mac}", f"   **Windows:** {win}", ""]
    md += [spec["end"], ""]
    (root / "steps.md").write_text("\n".join(md))
    print(out, sum(s for _, s in items), "seconds")

if __name__ == "__main__":
    main(sys.argv[1])
