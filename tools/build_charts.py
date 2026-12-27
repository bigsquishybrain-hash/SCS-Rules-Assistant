"""Pictures of each game's chart pages: python3 tools/build_charts.py <pdf-folder> writes charts/*.webp and the file list in sw.js. Needs pdftoppm and Pillow."""
import json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops
SRC, root = sys.argv[1], os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(root, "charts"); os.makedirs(OUT, exist_ok=True)
PAGES = {"afb-8": ("AFB_Rules", 8), "af2-16": ("Afrika2rules", 16), "ard-1": ("ARD2_Tables", 1), "ard-2": ("ARD2_Tables", 2), "bas-16": ("BastogneRules", 16), "dod-52": ("DOD_Rules_v1.02", 52), "dod-tec": ("DOD_TEC_2015", 1),
 "fj-1": ("FJ_PlayerAid", 1), "fj-2": ("FJ_PlayerAid", 2), "hoc-16": ("HOC_Rules", 16), "ic-1": ("IC_Tables", 1), "ic-2": ("IC_Tables", 2), "ic-50": ("IC_Rules", 50), "ic-51": ("IC_Rules", 51), "ins-20": ("INS_Rules_v1.1", 20),
 "ins-tec": ("INS_TEC_v3", 1), "ins-pa1": ("INS_PlayerAids", 1), "ins-pa2": ("INS_PlayerAids", 2), "ins-pa3": ("INS_PlayerAids", 3), "ins-pa4": ("INS_PlayerAids", 4), "k44-8": ("Karelia44_Rules", 8), "na-28": ("NA_Rules", 28),
 "opm-23": ("OpMichael_Rules", 23), "opm-24": ("OpMichael_Rules", 24), "pb-12": ("PB_Rules", 12), "rom-16": ("RoMRules", 16), "ros-8": ("Rostov_Rules", 8), "sp2-1": ("SPII_PlayerAid", 1), "sp2-2": ("SPII_PlayerAid", 2), "yk-16": ("YomKippur", 16)}
MARKS = {"af2-16", "ard-1", "ard-2", "hoc-16", "pb-12"}  # pages with printer's marks outside the trim
def make(k):
    pdf, p = PAGES[k]
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["pdftoppm", "-r", "150", "-f", str(p), "-l", str(p), "-png", "-singlefile", os.path.join(SRC, pdf + ".pdf"), t + "/p"], check=True, stderr=subprocess.DEVNULL)
        im = Image.open(t + "/p.png").convert("RGB")
    if k == "yk-16": im = im.rotate(-90, expand=True)
    w, h = im.size
    if k in MARKS: im = im.crop((int(w * .08), int(h * .06), int(w * .92), int(h * .94)))
    box = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 * (v > 24)).getbbox()
    if box: im = im.crop((max(0, box[0] - 16), max(0, box[1] - 16), min(im.width, box[2] + 16), min(im.height, box[3] + 16)))
    im.thumbnail((1700, 1900)); im.save(os.path.join(OUT, k + ".webp"), quality=78)
with ThreadPoolExecutor(4) as ex: list(ex.map(make, PAGES))
sw = os.path.join(root, "sw.js"); s = open(sw).read()
s = re.sub(r"const CHARTS = .*\n", "", s); s = s.replace("const CORE", "const CHARTS = " + json.dumps(sorted("charts/%s.webp" % k for k in PAGES)) + ";\nconst CORE", 1)
open(sw, "w").write(s)
