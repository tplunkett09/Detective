"""Builds one AR Quick Look .usdz per exhibit: a flat evidence card lying on the table
plus a yellow evidence-marker tent with the exhibit letter."""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pxr import Usd, UsdGeom, UsdShade, Sdf, Gf, UsdUtils

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
TMP = os.path.join(OUT, "_tmp"); os.makedirs(TMP, exist_ok=True)
F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size): return ImageFont.truetype(F + name, size)

W, H = 1200, 800
import json
CASES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cases.json")))

def scene(key, d, box):
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rnd = random.Random(key)
    if key == "entry":
        d.rectangle(box, fill="#3a2a22")
        d.rounded_rectangle((cx-260, cy-120, cx+260, cy+120), 18, fill="#b8893a", outline="#7a5a22", width=6)
        d.rounded_rectangle((cx-60, cy-40, cx+200, cy+40), 30, fill="#d2a44c", outline="#7a5a22", width=5)
        for sx in (cx-210, cx+230):
            d.ellipse((sx-16, cy-16, sx+16, cy+16), fill="#8a6a2a"); d.line((sx-10, cy, sx+10, cy), fill="#4a3a1a", width=4)
        for i in range(14):
            x = cx - 180 + rnd.randint(0, 300); y = cy + 50 + rnd.randint(0, 50)
            d.line((x, y, x + rnd.randint(30, 90), y + rnd.randint(-25, 25)), fill="#f4e6c0", width=3)
        d.ellipse((cx-200, cy+10, cx+150, cy+130), outline="#62f0e2", width=5)
    elif key == "light":
        d.rectangle(box, fill="#3b3236")
        sx, sy = x0 + 330, cy
        d.rounded_rectangle((sx-120, sy-190, sx+120, sy+190), 22, fill="#efeae2", outline="#b9b0a6", width=6)
        d.rounded_rectangle((sx-45, sy-95, sx+45, sy+95), 12, fill="#d8d1c6", outline="#9c9388", width=4)
        d.rounded_rectangle((sx-38, sy-5, sx+38, sy+88), 10, fill="#fbf8f3", outline="#9c9388", width=3)
        d.text((sx, sy-60), "OFF", font=font("DejaVuSans-Bold.ttf", 30), fill="#6a6058", anchor="mm")
        for yy in (sy-160, sy+160): d.ellipse((sx-12, yy-12, sx+12, yy+12), fill="#c9c1b6"); d.line((sx-8, yy, sx+8, yy), fill="#8a8178", width=3)
        for k in range(5): d.ellipse((sx-20+k*9, sy+20+k*11, sx-8+k*9, sy+32+k*11), fill="#62f0e2")
        tx = x1 - 260
        d.ellipse((tx-150, cy-150, tx+150, cy+150), fill="#f4efe6", outline="#1c1416", width=8)
        for h in range(12):
            a = h / 12 * 2 * math.pi
            d.line((tx + 125*math.sin(a), cy - 125*math.cos(a), tx + 140*math.sin(a), cy - 140*math.cos(a)), fill="#1c1416", width=6)
        for ang, ln, wd in ((11*30 + 20, 80, 12), (240, 120, 7)):
            a = math.radians(ang); d.line((tx, cy, tx + ln*math.sin(a), cy - ln*math.cos(a)), fill="#ff5d6c" if wd == 7 else "#1c1416", width=wd)
        d.text((tx, cy+190), "11:40 PM", font=font("DejaVuSans-Bold.ttf", 44), fill="#ffe9a8", anchor="mm")
    elif key == "fiber":
        d.rectangle(box, fill="#20171a")
        d.ellipse((cx-250, cy-210, cx+250, cy+210), fill="#2d2226", outline="#f4efe6", width=10)
        for s in range(3):
            pts = [(cx-230 + t*8, cy + 60*math.sin(t/5 + s) + (s-1)*22) for t in range(58)]
            d.line(pts, fill=["#a3121f", "#d1202f", "#8a0f1a"][s], width=11, joint="curve")
        for i in range(40):
            x = cx - 220 + rnd.randint(0, 440); y = cy + rnd.randint(-110, 110)
            d.line((x, y, x + rnd.randint(-20, 20), y + rnd.randint(-20, 20)), fill="#e0404e", width=2)
        d.line((cx+180, cy+170, cx+330, cy+300), fill="#f4efe6", width=26)
    elif key == "smudge":
        d.rectangle(box, fill="#0e1f22")
        c = "#62f0e2"; px, py = cx - 20, cy + 70
        d.ellipse((px-120, py-110, px+120, py+130), fill=c)
        for i, (fx, h) in enumerate(((-95, 170), (-35, 205), (25, 195), (85, 160))):
            d.rounded_rectangle((px+fx-27, py-110-h, px+fx+27, py-60), 27, fill=c)
            for r in range(3): d.arc((px+fx-18, py-100-h+r*14, px+fx+18, py-60-h+r*14+40), 200, 340, fill="#0e1f22", width=3)
        d.line((px+80, py+50, px+200, py-70), fill=c, width=62); d.ellipse((px+169, py-101, px+231, py-39), fill=c)
        for k in range(9): d.arc((px-90+k*4, py-70+k*12, px+90-k*4, py+110-k*4), 200, 340, fill="#0e1f22", width=3)
        d.text((px+235, py+150), "thumb", font=font("DejaVuSans-Bold.ttf", 34), fill="#f4efe6", anchor="mm")
        d.line((px+235, py+120, px+215, py-40), fill="#f4efe6", width=4)
    elif key == "seat":
        d.rectangle(box, fill="#6b2f3c")
        for yy in range(y0, y1, 28): d.line((x0, yy, x1, yy+14), fill="#5a2532", width=8)
        d.ellipse((cx-250, cy-200, cx+250, cy+200), outline="#f4efe6", width=10)
        for i in range(70):
            a = rnd.random()*2*math.pi; r = rnd.random()*190
            x = cx + r*math.cos(a); y = cy + r*math.sin(a); b = rnd.random()*math.pi
            ln = rnd.randint(25, 55)
            d.line((x, y, x + ln*math.cos(b), y + ln*math.sin(b)), fill=rnd.choice(["#c9c4c0", "#9e9894", "#e6e1dc"]), width=3)
    elif key == "paper":
        d.rectangle(box, fill="#2a1e1a")
        tk = Image.new("RGBA", (760, 380), (0,0,0,0)); t = ImageDraw.Draw(tk)
        edge = [(620 + rnd.randint(-25, 25), y) for y in range(0, 381, 20)]
        t.polygon([(0, 0)] + edge + [(0, 380)], fill="#efe3c4")
        t.rectangle((0, 0, 620, 70), fill="#2e6f8f")
        t.text((30, 35), "HARBOR LINE FERRY", font=font("DejaVuSans-Bold.ttf", 38), fill="#efe3c4", anchor="lm")
        t.text((30, 140), "PIER 4", font=font("DejaVuSans-Bold.ttf", 74), fill="#1c1416", anchor="lm")
        t.text((30, 240), "DEPARTS 12:15 AM", font=font("DejaVuSans-Bold.ttf", 48), fill="#1c1416", anchor="lm")
        t.text((30, 320), "ONE WAY · ADMIT ONE", font=font("DejaVuSans.ttf", 32), fill="#5a4a40", anchor="lm")
        tk = tk.rotate(-6, expand=True, resample=Image.BICUBIC)
        d._image.paste(tk, (int(cx - tk.width/2 + 40), int(cy - tk.height/2)), tk)

def big_scene(d, box, big, case):
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    bg = {"leak": "#14161f", "porch": "#1d2521", "fridge": "#2b2320", "goldrush": "#3a2614", "blackwater": "#1c2330", "charge": "#1e1a2e", "dent": "#1f2a33"}.get(case, "#1d1418")
    d.rectangle(box, fill=bg)
    for k in range(0, x1 - x0, 46): d.line((x0 + k, y0, x0 + k, y1), fill="#ffffff0d" if False else bg, width=1)
    d.rounded_rectangle((x0 + 30, y0 + 30, x1 - 30, y1 - 30), 18, outline="#62f0e2", width=4)
    d.text((x0 + 60, y0 + 66), "LAB FINDING", font=font("DejaVuSans-Bold.ttf", 30), fill="#62f0e2", anchor="lm")
    size = 120
    while size > 40 and d.textlength(big, font=font("DejaVuSans-Bold.ttf", size)) > (x1 - x0) - 140: size -= 6
    d.text((cx, cy + 20), big, font=font("DejaVuSans-Bold.ttf", size), fill="#ffffff", anchor="mm")

def card_texture(key, letter, title, line, case="ledger", big=None):
    im = Image.new("RGB", (W, H), "#f4efe6"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 96), fill="#2a0f14")
    d.text((40, 48), f"EXHIBIT {letter}", font=font("DejaVuSans-Bold.ttf", 46), fill="#62f0e2", anchor="lm")
    d.text((W-40, 48), title, font=font("DejaVuSerif-Bold.ttf", 42), fill="#f7ece8", anchor="rm")
    (scene(key, d, (40, 120, W-40, H-130)) if case == "ledger" else big_scene(d, (40, 120, W-40, H-130), big, case))
    d.text((W/2, H-66), line, font=font("DejaVuSans-Bold.ttf", 40), fill="#1c1416", anchor="mm")
    p = os.path.join(TMP, f"card_{case}_{key}.png"); im.save(p); return p

def marker_texture(letter):
    im = Image.new("RGB", (512, 512), "#ffd21f"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 511, 511), outline="#1c1416", width=18)
    d.text((256, 270), letter, font=font("DejaVuSans-Bold.ttf", 330), fill="#1c1416", anchor="mm")
    p = os.path.join(TMP, f"marker_{letter}.png"); im.save(p); return p

def material(stage, path, tex=None, color=(1, 1, 1), rough=0.7):
    m = UsdShade.Material.Define(stage, path)
    s = UsdShade.Shader.Define(stage, path + "/PBR"); s.CreateIdAttr("UsdPreviewSurface")
    s.CreateInput("roughness", Sdf.ValueTypeNames.Float).Set(rough)
    s.CreateInput("metallic", Sdf.ValueTypeNames.Float).Set(0.0)
    if tex:
        st = UsdShade.Shader.Define(stage, path + "/st"); st.CreateIdAttr("UsdPrimvarReader_float2")
        st.CreateInput("varname", Sdf.ValueTypeNames.Token).Set("st")
        t = UsdShade.Shader.Define(stage, path + "/tex"); t.CreateIdAttr("UsdUVTexture")
        t.CreateInput("file", Sdf.ValueTypeNames.Asset).Set("./" + os.path.basename(tex))
        t.CreateInput("st", Sdf.ValueTypeNames.Float2).ConnectToSource(st.ConnectableAPI(), "result")
        t.CreateInput("wrapS", Sdf.ValueTypeNames.Token).Set("clamp"); t.CreateInput("wrapT", Sdf.ValueTypeNames.Token).Set("clamp")
        t.CreateOutput("rgb", Sdf.ValueTypeNames.Float3)
        s.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).ConnectToSource(t.ConnectableAPI(), "rgb")
    else:
        s.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).Set(Gf.Vec3f(*color))
    m.CreateSurfaceOutput().ConnectToSource(s.ConnectableAPI(), "surface")
    return m

def mesh(stage, path, quads, mat, uvs=None):
    """quads: list of 4-point faces (counter-clockwise seen from outside)."""
    m = UsdGeom.Mesh.Define(stage, path)
    pts, idx, cnt, nrm = [], [], [], []
    for q in quads:
        a, b, c = (Gf.Vec3f(*p) for p in q[:3]); n = ((b - a) ^ (c - a)).GetNormalized()
        for p in q: idx.append(len(pts)); pts.append(Gf.Vec3f(*p)); nrm.append(n)
        cnt.append(4)
    m.CreatePointsAttr(pts); m.CreateFaceVertexCountsAttr(cnt); m.CreateFaceVertexIndicesAttr(idx)
    m.CreateNormalsAttr(nrm); m.SetNormalsInterpolation("faceVarying")
    m.CreateSubdivisionSchemeAttr("none"); m.CreateDoubleSidedAttr(True)
    uv = UsdGeom.PrimvarsAPI(m).CreatePrimvar("st", Sdf.ValueTypeNames.TexCoord2fArray, UsdGeom.Tokens.faceVarying)
    uv.Set(uvs or [Gf.Vec2f(0, 0)] * len(pts))
    UsdShade.MaterialBindingAPI.Apply(m.GetPrim()).Bind(mat)
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; zs=[p[2] for p in pts]
    m.CreateExtentAttr([Gf.Vec3f(min(xs),min(ys),min(zs)), Gf.Vec3f(max(xs),max(ys),max(zs))])

def box_sides(x0, x1, y0, y1, z0, z1):
    return [
        [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],
        [(x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0)],
        [(x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1)],
        [(x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)],
        [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],
    ]

for CS in CASES:
  case = CS["id"]
  os.makedirs(os.path.join(OUT, case, "tex"), exist_ok=True)
  for i, ex in enumerate(CS["ev"]):
    key, letter, title, line = ex["id"], chr(65 + i), ex["title"], ex["line"]
    card = card_texture(key, letter, title, line, case, ex.get("big")); mk = marker_texture(letter)
    import shutil; shutil.copy(card, os.path.join(OUT, case, "tex", f"card_{key}.png")); os.makedirs(os.path.join(OUT, "tex"), exist_ok=True); shutil.copy(mk, os.path.join(OUT, "tex", f"marker_{letter}.png"))
    usda = os.path.join(TMP, f"{case}_{key}.usdc")
    st = Usd.Stage.CreateNew(usda)
    UsdGeom.SetStageUpAxis(st, UsdGeom.Tokens.y); UsdGeom.SetStageMetersPerUnit(st, 1.0)
    root = UsdGeom.Xform.Define(st, "/Clue"); st.SetDefaultPrim(root.GetPrim())
    mc = material(st, "/Clue/Mats/Card", card, rough=0.6)
    mw = material(st, "/Clue/Mats/Edge", color=(0.93, 0.9, 0.85))
    my = material(st, "/Clue/Mats/Marker", mk, rough=0.4)
    mb = material(st, "/Clue/Mats/Black", color=(0.1, 0.08, 0.08))
    cw, cd, th = 0.24, 0.16, 0.004   # card 24 x 16 cm, lying flat, tilted a little
    hw, hd = cw/2, cd/2
    top = [[(-hw, th, hd), (hw, th, hd), (hw, th, -hd), (-hw, th, -hd)]]
    cx = UsdGeom.Xform.Define(st, "/Clue/Card"); cx.AddRotateYOp().Set(-8.0)
    mesh(st, "/Clue/Card/Top", top, mc, [Gf.Vec2f(0, 0), Gf.Vec2f(1, 0), Gf.Vec2f(1, 1), Gf.Vec2f(0, 1)])
    mesh(st, "/Clue/Card/Sides", box_sides(-hw, hw, 0, th, -hd, hd), mw)
    # marker tent: 6 cm wide, 5 cm tall, two faces leaning together
    mx = UsdGeom.Xform.Define(st, "/Clue/Marker"); mx.AddTranslateOp().Set(Gf.Vec3d(0.17, 0, 0.02)); mx.AddRotateYOp().Set(-25.0)
    w, h, dd = 0.03, 0.05, 0.022
    front = [[(-w, 0, dd), (w, 0, dd), (w, h, 0), (-w, h, 0)]]
    back = [[(w, 0, -dd), (-w, 0, -dd), (-w, h, 0), (w, h, 0)]]
    fuv = [Gf.Vec2f(0, 0), Gf.Vec2f(1, 0), Gf.Vec2f(1, 1), Gf.Vec2f(0, 1)]
    mesh(st, "/Clue/Marker/Front", front, my, fuv)
    mesh(st, "/Clue/Marker/Back", back, my, fuv)
    sides = [[(w, 0, dd), (w, 0, -dd), (w, h, 0), (w, h, 0)], [(-w, 0, -dd), (-w, 0, dd), (-w, h, 0), (-w, h, 0)]]
    mesh(st, "/Clue/Marker/Ends", sides, mb)
    st.GetRootLayer().Save()
    out = os.path.join(OUT, case, f"{key}.usdz")
    if os.path.exists(out): os.remove(out)
    ok = UsdUtils.CreateNewUsdzPackage(Sdf.AssetPath(usda), out)
    print(case, key, ok, os.path.getsize(out))
