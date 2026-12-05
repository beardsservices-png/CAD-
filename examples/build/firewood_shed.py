"""Firewood shed, 8 ft x 4 ft: open on both long sides, slatted gable ends, 6/12 metal gable roof,
all pressure-treated, sitting on skids on flat asphalt.

    python3 examples/build/firewood_shed.py        # writes the three example drawings

Every piece is described ONCE as a 3D solid (a profile pushed along one axis) and then drawn in
each view: the plan (overhead), the long side and the gable end. So the three drawings always
agree, each one is a whole model in 3D, and each one's Materials list is the full takeoff.

Change the numbers in the block below and run it again.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, ".claude", "skills", "site-to-plans", "scripts"))
from cadjson import Drawing  # noqa: E402

# ---- Brian's numbers (inches) -------------------------------------------------------------
LENGTH = 96          # along the ridge, open-side length (8 ft)
DEPTH = 48           # front to back, outside of framing (4 ft)
POST_SPACING = 48    # 3 posts per long side
EAVE_HEIGHT = 78     # top of beam above the asphalt (6 ft 6 in)
PITCH = 6            # inches of rise per 12 of run
EAVE_OVERHANG = 12   # horizontal, past the beam, both open sides
GABLE_OVERHANG = 6   # roof past the end trusses, each end
SLAT_GAP = 1         # between end-wall slats
BRACE_LEG = 18       # knee-brace legs (24 in legs cross each other in a 42-3/4 in bay)
TRUSS_OC = 24
SHELF_ABOVE_FLOOR = 30   # optional kindling shelf, top of shelf above the floor
# --------------------------------------------------------------------------------------------

SLUG = "firewood-shed-8x4"

# actual lumber sizes
T2, W4, W6 = 1.5, 3.5, 5.5          # 2x thickness, 2x4 / 4x4 width, 2x6 width
SLAT_T = 1.0                         # 5/4 deck board
SKID_T, SKID_W = 3.5, 5.5            # 4x6 laid flat
PLY = 0.5
METAL_T = 0.75                       # ribbed panel, rib height

S = PITCH / 12.0
COS = 1 / math.sqrt(1 + S * S)
SIN = S * COS
DV = W4 / COS                        # a 2x4 rafter's depth measured plumb
SEAT = 2.25                          # bird's-mouth seat (plumb cut = SEAT * S, about 1/3 of the rafter)
RIDGE_Y = DEPTH / 2

# heights
FRAME_Z0 = SKID_T
FRAME_Z1 = FRAME_Z0 + W6
FLOOR_TOP = FRAME_Z1 + T2
BEAM_Z0 = EAVE_HEIGHT - W6


def rafter_top(y):
    """Top edge of the rafters (z) at depth y, either slope; valid from eave tail to eave tail."""
    run = min(y, DEPTH - y)
    return EAVE_HEIGHT + DV + S * (run - SEAT)


def rafter_bot(y):
    return rafter_top(y) - DV


RIDGE_TOP = rafter_top(RIDGE_Y)
TAIL = -EAVE_OVERHANG                 # outer end of the back tails (front tails at DEPTH + overhang)


def metal_bot(y):
    return rafter_top(y) + T2 / COS   # panels sit on the flat purlins


def metal_top(y):
    return metal_bot(y) + METAL_T / COS


def frac(x):
    """Inches to a carpenter's string, nearest 1/8."""
    n = round(x * 8)
    whole, r = divmod(n, 8)
    if not r:
        return f"{whole}"
    g = math.gcd(r, 8)
    return f"{whole}-{r // g}/{8 // g}" if whole else f"{r // g}/{8 // g}"


# ---- the model: every piece once ----------------------------------------------------------
# A piece is a profile in one plane pushed along the third axis:
#   'XY' profile (x, y) pushed up z;  'XZ' profile (x, z) pushed along y;  'YZ' profile (y, z) pushed along x.
PIECES = []


def piece(plane, prof, ext, layer, step, label, material="pt", fill="light"):
    extra = {"skin": True} if material == "metal" else {}   # roof sheets draw over the purlins in 3D
    PIECES.append(dict(plane=plane, prof=[tuple(p) for p in prof], ext=ext, layer=layer, step=step,
                       label=label, material=material, fill=fill, extra=extra))


def box(x0, x1, y0, y1, z0, z1, layer, step, label, **kw):
    piece("XY", [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (z0, z1), layer, step, label, **kw)


def clip_below(poly, f):
    """Keep the part of polygon (y, z) with z <= f(y), f straight between the polygon's points
    and the ridge (Sutherland-Hodgman against each roof slope in turn)."""
    for side in (0, 1):
        def g(y, side=side):  # one slope as a straight line
            run = y if side == 0 else DEPTH - y
            return EAVE_HEIGHT + DV + S * (run - SEAT)
        out = []
        for i, a in enumerate(poly):
            b = poly[(i + 1) % len(poly)]
            ina, inb = a[1] <= g(a[0]) + 1e-9, b[1] <= g(b[0]) + 1e-9
            if ina:
                out.append(a)
            if ina != inb:
                da, db = a[1] - g(a[0]), b[1] - g(b[0])
                t = da / (da - db)
                out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        poly = out
        if not poly:
            return []
    return poly


# 1. skids + floor frame
for y0 in (0, DEPTH / 2 - SKID_W / 2, DEPTH - SKID_W):
    box(0, LENGTH, y0, y0 + SKID_W, 0, SKID_T, "frame", 1, "4×6 skid, laid flat, ground-contact PT — 8 ft")
for y0 in (0, DEPTH - T2):
    box(0, LENGTH, y0, y0 + T2, FRAME_Z0, FRAME_Z1, "frame", 1, "2×6 rim, ground-contact PT — 8 ft")

POST_X = [i * POST_SPACING - (W4 if i * POST_SPACING >= LENGTH else W4 / 2 if i else 0)
          for i in range(int(LENGTH // POST_SPACING) + 1)]          # left edges: 0, 46-1/4, 92-1/2
POST_Y = [T2, DEPTH - T2 - W4]                                      # inside the rims, bolted through them

# joists: one against the inside of each end post, a pair hugging the middle post, the rest even (<= 16 OC)
joists = []
bays = list(zip(POST_X[:-1], POST_X[1:]))
for i, (pa, pb) in enumerate(bays):
    first = pa + W4
    last = pb - T2
    n = max(1, math.ceil((last - first) / 16))
    joists += [first + k * (last - first) / n for k in range(n + 1)]
joists = sorted(set(round(j, 3) for j in joists))
JOIST_LEN = DEPTH - 2 * T2
for jx in joists:
    box(jx, jx + T2, T2, DEPTH - T2, FRAME_Z0, FRAME_Z1, "frame", 1,
        f"2×6 floor joist, ground-contact PT — {frac(JOIST_LEN)} in")

# 2. floor slats: 8 boards fill the depth evenly; the two edge boards are cut between the posts
N_FLOOR = 8
FLOOR_GAP = (DEPTH - N_FLOOR * W6) / (N_FLOOR - 1)
for k in range(N_FLOOR):
    y0 = k * (W6 + FLOOR_GAP)
    if k in (0, N_FLOOR - 1):
        for pa, pb in bays:
            box(pa + W4, pb, y0, y0 + W6, FRAME_Z1, FLOOR_TOP, "floor", 2,
                f"2×6 floor slat, cut between posts, PT — {frac(pb - pa - W4)} in")
    else:
        box(0, LENGTH, y0, y0 + W6, FRAME_Z1, FLOOR_TOP, "floor", 2, "2×6 floor slat, PT — 8 ft")

# 3. posts, beams, knee braces
POST_LEN = EAVE_HEIGHT - SKID_T
for px in POST_X:
    for py in POST_Y:
        box(px, px + W4, py, py + W4, SKID_T, EAVE_HEIGHT, "structure", 3,
            f"4×4 post, PT — {frac(POST_LEN)} in (from 8 ft)", fill="solid")
for py in POST_Y:
    for y0 in (py - T2, py + W4):
        box(0, LENGTH, y0, y0 + T2, BEAM_Z0, EAVE_HEIGHT, "structure", 3, "2×6 beam board (doubled beam), PT — 8 ft")

BRACE_LONG = BRACE_LEG * math.sqrt(2)
BRACE_OFF = W4 * math.sqrt(2)        # a 2x4's width measured plumb or level at 45 degrees
for py in POST_Y:
    by0 = py + (W4 - T2) / 2            # centred in the post line, tucked under the beam
    for i, px in enumerate(POST_X):
        for d in (+1, -1):
            face = px + W4 if d > 0 else px
            if (d > 0 and i == len(POST_X) - 1) or (d < 0 and i == 0):
                continue
            foot = BEAM_Z0 - BRACE_LEG
            prof = [(face, foot), (face + d * BRACE_LEG, BEAM_Z0), (face + d * (BRACE_LEG - BRACE_OFF), BEAM_Z0),
                    (face, foot + BRACE_OFF)]
            piece("XZ", prof, (by0, by0 + T2), "structure", 3,
                  f"2×4 knee brace, 45°, PT — {frac(BRACE_LONG)} in long point")

# 4. trusses (2 rafters + bottom tie + gussets) and purlins
TRUSS_X = [k * TRUSS_OC for k in range(int(LENGTH // TRUSS_OC) + 1)]


def back_rafter():
    return [(TAIL, rafter_bot(TAIL)), (0, rafter_bot(0)), (0, EAVE_HEIGHT), (SEAT, EAVE_HEIGHT),
            (RIDGE_Y, rafter_bot(RIDGE_Y)), (RIDGE_Y, RIDGE_TOP), (TAIL, rafter_top(TAIL))]


RAFTER_LEN = math.hypot(RIDGE_Y - TAIL, RIDGE_TOP - rafter_top(TAIL))
tie = clip_below([(0, EAVE_HEIGHT), (DEPTH, EAVE_HEIGHT), (DEPTH, EAVE_HEIGHT + W4), (0, EAVE_HEIGHT + W4)], None)
g_y0, g_y1 = RIDGE_Y - 9, RIDGE_Y + 9
gusset = [(g_y0, rafter_top(g_y0)), (RIDGE_Y, RIDGE_TOP), (g_y1, rafter_top(g_y1)),
          (g_y1, rafter_top(g_y1) - 5), (g_y0, rafter_top(g_y0) - 5)]
for k, tx in enumerate(TRUSS_X):
    x0 = 0 if k == 0 else LENGTH - T2 if tx >= LENGTH else tx - T2 / 2
    x1 = x0 + T2
    rb = back_rafter()
    rf = [(DEPTH - y, z) for y, z in reversed(rb)]
    for prof in (rb, rf):
        piece("YZ", prof, (x0, x1), "roofframe", 4,
              f"2×4 rafter, PT — {frac(RAFTER_LEN)} in, {PITCH}/12, bird's-mouth on beam")
    tx0 = x0 - T2 if tx >= LENGTH else x1          # tie on the inside of an end truss
    piece("YZ", tie, (tx0, tx0 + T2), "roofframe", 4, f"2×4 bottom tie at beam level, PT — {frac(DEPTH)} in")
    faces = [x1] if k == 0 else [x0 - PLY] if tx >= LENGTH else [x0 - PLY, x1]   # end trusses: inside face only
    for gx in faces:
        piece("YZ", gusset, (gx, gx + PLY), "roofframe", 4, "1/2 in plywood gusset at peak", material="ply")

PURLIN_RUN = W4 * COS
PURLIN_LEN = LENGTH + 2 * GABLE_OVERHANG
lows = [TAIL, (TAIL + RIDGE_Y - PURLIN_RUN) / 2, RIDGE_Y - PURLIN_RUN]
assert all(b - a <= 24 * COS + 1e-6 for a, b in zip(lows, lows[1:])), "purlins more than 24 in apart"
for ya in lows:
    p1 = (ya, rafter_top(ya))
    p2 = (ya + W4 * COS, rafter_top(ya) + W4 * SIN)
    nrm = (-SIN * T2, COS * T2)
    back = [p1, p2, (p2[0] + nrm[0], p2[1] + nrm[1]), (p1[0] + nrm[0], p1[1] + nrm[1])]
    front = [(DEPTH - y, z) for y, z in reversed(back)]
    for prof in (back, front):
        piece("YZ", prof, (-GABLE_OVERHANG, LENGTH + GABLE_OVERHANG), "roofframe", 4,
              f"2×4 purlin, laid flat, PT — {frac(PURLIN_LEN)} in (from 10 ft)")

# 5. metal roof + trim
EAVE_EDGE = TAIL - 1                                  # panels run 1 in past the purlins at the eave
PANEL_RUN = RIDGE_Y - EAVE_EDGE
PANEL_LEN = PANEL_RUN / COS
PANEL_W = 36
n_panels = math.ceil(PURLIN_LEN / PANEL_W)
for side in (0, 1):
    def mirror(prof, side=side):
        return prof if side == 0 else [(DEPTH - y, z) for y, z in reversed(prof)]
    sheet = [(EAVE_EDGE, metal_bot(EAVE_EDGE)), (RIDGE_Y, metal_bot(RIDGE_Y)),
             (RIDGE_Y, metal_top(RIDGE_Y)), (EAVE_EDGE, metal_top(EAVE_EDGE))]
    for k in range(n_panels):
        x0 = -GABLE_OVERHANG + k * PANEL_W
        piece("YZ", mirror(sheet), (x0, min(x0 + PANEL_W, LENGTH + GABLE_OVERHANG)), "roofing", 5,
              f"29-ga ribbed metal panel, 3 ft wide — {frac(PANEL_LEN)} in (8 ft panel cut in half)", material="metal")
    drip = [(EAVE_EDGE - 0.4, metal_bot(EAVE_EDGE) - 2), (EAVE_EDGE, metal_bot(EAVE_EDGE) - 2),
            (EAVE_EDGE, metal_bot(EAVE_EDGE)), (EAVE_EDGE - 0.4, metal_bot(EAVE_EDGE))]
    piece("YZ", mirror(drip), (-GABLE_OVERHANG, LENGTH + GABLE_OVERHANG), "roofing", 5,
          f"Drip edge — {frac(PURLIN_LEN)} in (from 10 ft)", material="metal")
    rake = [(EAVE_EDGE, rafter_top(EAVE_EDGE)), (RIDGE_Y, rafter_top(RIDGE_Y)),
            (RIDGE_Y, metal_top(RIDGE_Y) + 0.5), (EAVE_EDGE, metal_top(EAVE_EDGE) + 0.5)]
    for x0 in (-GABLE_OVERHANG - 0.75, LENGTH + GABLE_OVERHANG):
        piece("YZ", mirror(rake), (x0, x0 + 0.75), "roofing", 5,
              f"Rake trim — {frac(PANEL_LEN)} in (two from one 10 ft piece)", material="metal")
cap = [(RIDGE_Y - 6, metal_top(RIDGE_Y - 6)), (RIDGE_Y, metal_top(RIDGE_Y) + 0.6),
       (RIDGE_Y + 6, metal_top(RIDGE_Y - 6)), (RIDGE_Y + 6, metal_top(RIDGE_Y - 6) + 0.6),
       (RIDGE_Y, metal_top(RIDGE_Y) + 1.2), (RIDGE_Y - 6, metal_top(RIDGE_Y - 6) + 0.6)]
piece("YZ", cap, (-GABLE_OVERHANG, LENGTH + GABLE_OVERHANG), "roofing", 5,
      f"Ridge cap — {frac(PURLIN_LEN)} in (from 10 ft)", material="metal")

# 6. end walls: 5/4x6 slats on the outside of the end posts, floor frame to roof line
n_full = n_gable = 0
z = FRAME_Z0
while z < RIDGE_TOP - 0.5:
    rect = [(0, z), (DEPTH, z), (DEPTH, z + W6), (0, z + W6)]
    prof = clip_below(rect, None)
    full = len(prof) == 4 and all(math.dist(a, b) < 1e-6 for a, b in zip(sorted(prof), sorted(rect)))
    if len(prof) >= 3:
        if full:
            label = f"5/4×6 end slat, PT — {frac(DEPTH)} in"
            n_full += 2
        else:
            ys = [p[0] for p in prof]
            label = f"5/4×6 gable slat, cut to roof line, PT — {frac(max(ys) - min(ys))} in"
            n_gable += 2
        for x0 in (-SLAT_T, LENGTH):
            piece("YZ", prof, (x0, x0 + SLAT_T), "endwalls", 6, label)
    z += W6 + SLAT_GAP

# 7. optional: centre divider and a kindling shelf in the left bay
mid = POST_X[1]
DIV_TOP = BEAM_Z0
for cy in (POST_Y[0] + W4, POST_Y[1] - T2):
    box(mid, mid + W4, cy, cy + T2, FLOOR_TOP, DIV_TOP, "optional", 7,
        f"OPTIONAL 2×4 divider cleat, PT — {frac(DIV_TOP - FLOOR_TOP)} in")
z = FLOOR_TOP
dy0, dy1 = POST_Y[0] + W4, POST_Y[1]
while z + W6 <= DIV_TOP - 2:
    box(mid + W4, mid + W4 + SLAT_T, dy0, dy1, z, z + W6, "optional", 7,
        f"OPTIONAL 5/4×6 divider slat, PT — {frac(dy1 - dy0)} in")
    z += W6 + SLAT_GAP
SHELF_TOP = FLOOR_TOP + SHELF_ABOVE_FLOOR
for lx in (POST_X[0] + W4, POST_X[1] - T2):
    box(lx, lx + T2, T2, DEPTH - T2, SHELF_TOP - T2 - W4, SHELF_TOP - T2, "optional", 7,
        f"OPTIONAL 2×4 shelf ledger, PT — {frac(DEPTH - 2 * T2)} in")
N_SHELF = 7
sg = (DEPTH - 2 * T2 - N_SHELF * W6) / (N_SHELF - 1)
for k in range(N_SHELF):
    y0 = T2 + k * (W6 + sg)
    box(POST_X[0] + W4, POST_X[1], y0, y0 + W6, SHELF_TOP - T2, SHELF_TOP, "optional", 7,
        f"OPTIONAL 2×6 kindling shelf board, PT — {frac(POST_X[1] - POST_X[0] - W4)} in")


# ---- drawing each view ---------------------------------------------------------------------
def hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def section(poly, t, i_keep):
    """Range of the other coordinate where a convex polygon crosses coordinate[i_keep] = t."""
    j = 1 - i_keep
    vals = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if min(a[i_keep], b[i_keep]) - 1e-5 <= t <= max(a[i_keep], b[i_keep]) + 1e-5:
            if abs(b[i_keep] - a[i_keep]) < 1e-5:
                vals += [a[j], b[j]]
            else:
                u = (t - a[i_keep]) / (b[i_keep] - a[i_keep])
                vals.append(a[j] + u * (b[j] - a[j]))
    return min(vals), max(vals)


# view: canvas axes and the depth axis, as (axis, sign, offset) on the world point (x, y, z)
VIEWS = {
    "plan": dict(cx=("x", 1, 0), cy=("y", 1, 0), d=("z", 1, 0)),
    "side": dict(cx=("x", 1, 0), cy=("z", -1, 0), d=("y", -1, DEPTH)),    # seen from the front
    "end":  dict(cx=("y", 1, 0), cy=("z", -1, 0), d=("x", 1, 0)),         # seen from the left end
}
PLANE_AXES = {"XY": ("x", "y", "z"), "XZ": ("x", "z", "y"), "YZ": ("y", "z", "x")}


def emit(d, view, pc):
    v = VIEWS[view]
    a1, a2, e = PLANE_AXES[pc["plane"]]
    dax, dsg, doff = v["d"]
    props = dict(layer=pc["layer"], step=pc["step"], label=pc["label"], material=pc["material"], fill=pc["fill"],
                 **pc["extra"])

    def can(axis, val):  # world value on axis -> canvas coordinate
        for key in ("cx", "cy"):
            ax, sg, off = v[key]
            if ax == axis:
                return key, sg * val + off
        raise KeyError(axis)

    def dep(val):
        return dsg * val + doff

    if dax == e:  # looking straight down the push direction: the profile is the shape
        pts = []
        for p in pc["prof"]:
            c = dict([can(a1, p[0]), can(a2, p[1])])
            pts.append((c["cx"], c["cy"]))
        lo, hi = sorted((dep(pc["ext"][0]), dep(pc["ext"][1])))
        if len(pts) == 4 and len({round(p[0], 6) for p in pts}) == 2 and len({round(p[1], 6) for p in pts}) == 2:
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            d.rect((min(xs), min(ys)), (max(xs), max(ys)), elevation=round(lo, 3), height=round(hi - lo, 3), **props)
        else:
            d.poly(pts, elevation=round(lo, 3), height=round(hi - lo, 3), **props)
        return

    # otherwise one profile axis stays on the canvas, the other becomes depth (convex hull of the profile)
    keep = 0 if a1 != dax else 1
    kaxis = (a1, a2)[keep]
    prof = hull(pc["prof"])
    ts = sorted({round(p[keep], 6) for p in prof})
    rows = []
    for t in ts:
        qmin, qmax = section(prof, t, keep)
        dl, dh = sorted((dep(qmin), dep(qmax)))
        rows.append((t, dl, dh))
    e0, e1 = pc["ext"]
    pts, lo, hs = [], [], []
    for t, dl, dh in rows:
        c = dict([can(kaxis, t), can(e, e0)])
        pts.append((c["cx"], c["cy"])); lo.append(dl); hs.append(dh - dl)
    for t, dl, dh in reversed(rows):
        c = dict([can(kaxis, t), can(e, e1)])
        pts.append((c["cx"], c["cy"])); lo.append(dl); hs.append(dh - dl)
    base = min(lo)
    flat = max(lo) - base < 1e-6 and max(hs) - min(hs) < 1e-6
    if flat and len(rows) == 2:
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        d.rect((min(xs), min(ys)), (max(xs), max(ys)), elevation=round(base, 3), height=round(hs[0], 3), **props)
    elif flat:
        d.poly(pts, elevation=round(base, 3), height=round(hs[0], 3), **props)
    else:
        d.poly(pts, elevation=round(base, 3), height=round(max(hs), 3),
               zs=[round(z - base, 3) for z in lo], hs=[round(h, 3) for h in hs], **props)


LAYERS = [
    ("asphalt", "Asphalt (existing)", "#94a3b8"),
    ("frame", "Skids + floor frame", "#7c9b5b"),
    ("floor", "Floor slats", "#65a30d"),
    ("structure", "Posts, beams, braces", "#c2410c"),
    ("roofframe", "Trusses + purlins", "#a16207"),
    ("roofing", "Metal roof + trim", "#0f766e"),
    ("endwalls", "End slats", "#9a3412"),
    ("optional", "OPTIONAL divider + shelf", "#7c3aed"),
    ("detail", "Notes", "#334155"),
    ("dims", "Dimensions", "#6d28d9"),
]

NOTES = [
    "FIREWOOD SHED 8 ft × 4 ft — open both long sides, slatted gable ends, metal gable roof",
    f"All pressure-treated; skids + floor frame ground-contact. Sits on skids on flat asphalt (no posts on the asphalt).",
    f"Eave (top of beam) {frac(EAVE_HEIGHT)} in · roof {PITCH}/12 · eave overhang {EAVE_OVERHANG} in · gable overhang {GABLE_OVERHANG} in",
    "Posts through-bolted to the rim, (2) 1/2 in carriage bolts each; doubled 2×6 beam bolted both faces.",
    "Screws: tan torx deck screws. Metal: panel screws with washers into the purlins.",
    "Steps: 1 skids+frame · 2 floor · 3 posts, beams, braces · 4 trusses, purlins · 5 roof · 6 end slats · 7 optional",
    "OPTIONAL divider + kindling shelf: hide that layer to drop it.",
    "OPEN: anchoring to the asphalt not drawn yet. Size to be confirmed.",
]


def make(view):
    names = {"plan": "plan (overhead)", "side": "long side (elevation)", "end": "gable end (elevation)"}
    d = Drawing(f"Firewood Shed 8x4 — {names[view]}", view="plan" if view == "plan" else "elevation")
    for lid, name, color in LAYERS:
        d.layer(lid, name, color)
    d.doc["activeLayer"] = "structure"
    for pc in PIECES:
        emit(d, view, pc)
    ridge_all = metal_top(RIDGE_Y) + 1.2
    if view == "plan":
        d.rect((-30, -30), (LENGTH + 30, DEPTH + 30), layer="asphalt", existing=True, material="concrete",
               fill="light", elevation=-0.5, height=0.5, label="Asphalt (existing)")
        d.dim((0, DEPTH + 40), (LENGTH, DEPTH + 40))
        d.dim((LENGTH + 40, 0), (LENGTH + 40, DEPTH))
        d.dim((-GABLE_OVERHANG, -46), (LENGTH + GABLE_OVERHANG, -46))
        d.dim((-44, TAIL), (-44, DEPTH - TAIL))
        d.text(LENGTH + 4, DEPTH + 30, "FRONT (open)", size=6)
        d.text(LENGTH + 4, -20, "BACK (open)", size=6)
        d.text(-38, DEPTH + 50, "Frame 8 ft × 4 ft · roof 9 ft × 6 ft", size=5)
        nx, ny = -38, DEPTH + 62
    elif view == "side":
        d.line((-40, 0), (LENGTH + 40, 0), layer="asphalt", existing=True, height=0, label="Asphalt (existing)")
        d.dim((0, 14), (LENGTH, 14))
        d.dim((-GABLE_OVERHANG, 24), (LENGTH + GABLE_OVERHANG, 24))
        d.dim((LENGTH + 22, 0), (LENGTH + 22, -EAVE_HEIGHT))
        d.dim((LENGTH + 36, 0), (LENGTH + 36, -ridge_all))
        d.text(-6, -ridge_all - 10, "Seen from the front (open side). Back side is the same.", size=6)
        d.text(LENGTH + 30, -3, "Asphalt", size=5)
        nx, ny = -40, 44
    else:
        d.line((TAIL - 30, 0), (DEPTH - TAIL + 30, 0), layer="asphalt", existing=True, height=0,
               label="Asphalt (existing)")
        d.dim((0, 14), (DEPTH, 14))
        d.dim((TAIL, 26), (0, 26))
        d.dim((DEPTH, 26), (DEPTH - TAIL, 26))
        d.dim((TAIL - 18, 0), (TAIL - 18, -EAVE_HEIGHT))
        d.dim((DEPTH - TAIL + 18, 0), (DEPTH - TAIL + 18, -ridge_all))
        d.text(RIDGE_Y - 14, -ridge_all - 12, f"{PITCH}/12 pitch", size=6)
        d.text(TAIL - 6, -ridge_all - 24, "Gable end, seen from the left end. BACK on the left, FRONT on the right.", size=6)
        d.text(DEPTH - TAIL + 24, -3, "Skids on asphalt", size=5)
        nx, ny = TAIL - 40, 44
    for i, line in enumerate(NOTES):
        d.text(nx, ny + i * 9, line, size=5 if i else 6)
    return d


TAKEOFF_ORDER = ["frame", "floor", "structure", "roofframe", "roofing", "endwalls", "optional"]


def takeoff():
    counts = {}
    for pc in PIECES:
        counts[(TAKEOFF_ORDER.index(pc["layer"]), pc["step"], pc["label"])] = \
            counts.get((TAKEOFF_ORDER.index(pc["layer"]), pc["step"], pc["label"]), 0) + 1
    return [(n, lab, st) for (_, st, lab), n in sorted(counts.items())]


if __name__ == "__main__":
    out = os.path.join(REPO, "examples")
    for view in ("plan", "side", "end"):
        path = make(view).save(os.path.join(out, f"{SLUG}-{view}.json"))
        print("wrote", os.path.relpath(path, REPO))
    print(f"\nfloor gap {frac(FLOOR_GAP)} in, joists at {[frac(j) for j in joists]}, "
          f"end slats {n_full} full + {n_gable} gable, ridge top of metal {frac(metal_top(RIDGE_Y))} in")
    for n, lab, st in takeoff():
        print(f"  step {st}  {n:3d} × {lab}")
