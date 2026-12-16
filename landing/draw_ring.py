"""Draw the LH2 ring of PDB 1NKZ as a black and white sketch.

Usage: python draw_ring.py 1nkz.pdb ring.webp   (needs Pillow)

Coordinates: https://files.rcsb.org/download/1NKZ.pdb (CC0 1.0).
"""

import itertools
import math
import sys

from PIL import Image, ImageDraw

TILT = math.radians(36)  # 0 looks straight down the ring, 90 looks from the side
SIZE = (2400, 2000)

pdb, out = sys.argv[1], sys.argv[2]

# The file holds a third of the complex; REMARK 350 says how to rotate it into the rest.
atoms, operators, second = [], {}, False
for line in open(pdb):
    if line.startswith("REMARK 350 BIOMOLECULE: 2"):
        second = True
    if line.startswith("REMARK 350   BIOMT") and not second:
        parts = line.split()
        operators.setdefault(int(parts[3]), []).append([float(v) for v in parts[4:8]])
    elif line.startswith(("ATOM", "HETATM")):
        atoms.append((line[12:16].strip(), line[17:20].strip(), line[21], int(line[22:26]),
                      [float(line[30:38]), float(line[38:46]), float(line[46:54])]))


def rotate(matrix, x):
    return [sum(row[i] * x[i] for i in range(3)) + row[3] for row in matrix]


full = [(name, residue, (k, chain), number, rotate(matrix, x))
        for k, matrix in operators.items() for name, residue, chain, number, x in atoms]


def unit(v):
    length = math.sqrt(sum(a * a for a in v))
    return [a / length for a in v]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


# The symmetry axis is the direction in which the pigments spread least.
metals = [x for name, residue, _, _, x in full if residue == "BCL" and name == "MG"]
centre = [sum(p[i] for p in metals) / len(metals) for i in range(3)]
cov = [[sum((p[i] - centre[i]) * (p[j] - centre[j]) for p in metals) for j in range(3)] for i in range(3)]
trace = sum(cov[i][i] for i in range(3))
axis = [0.3, 0.5, 0.8]
for _ in range(300):
    axis = unit([sum(((trace if i == j else 0) - cov[i][j]) * axis[j] for j in range(3)) for i in range(3)])
helper = [1, 0, 0] if abs(axis[0]) < 0.9 else [0, 1, 0]
u = unit([helper[i] - dot(helper, axis) * axis[i] for i in range(3)])
v = [axis[1] * u[2] - axis[2] * u[1], axis[2] * u[0] - axis[0] * u[2], axis[0] * u[1] - axis[1] * u[0]]


def view(p):
    """Screen x, screen y and depth (larger is nearer) after tilting the ring."""
    q = [p[i] - centre[i] for i in range(3)]
    x, y, z = dot(q, u), dot(q, v), dot(q, axis)
    return x, y * math.cos(TILT) + z * math.sin(TILT), z * math.cos(TILT) - y * math.sin(TILT)


points = [view(x) for _, residue, _, _, x in full if residue not in ("HOH", "BOG", "BEN")]
scale = 0.45 * min(SIZE[0] / max(abs(p[0]) for p in points), SIZE[1] / max(abs(p[1]) for p in points))
near, far = max(p[2] for p in points), min(p[2] for p in points)


def screen(p):
    return SIZE[0] / 2 + p[0] * scale, SIZE[1] / 2 - p[1] * scale


def grey(front, back, z):
    """An ink value that fades with distance."""
    return int(back + (front - back) * (z - far) / (near - far))


# Every mark goes into one list, then gets painted from the back forwards.
marks = []  # (depth, line, [(sideways shift, width, ink)]), shift and width in angstroms

chains = {}
for name, residue, chain, number, x in full:
    if name == "CA":  # one per amino acid, so this traces each protein chain
        chains.setdefault(chain, []).append((number, view(x)))

for trace_points in chains.values():
    path = [p for _, p in sorted(trace_points)]
    path = [path[0]] + path + [path[-1]]
    smooth = []
    for p0, p1, p2, p3 in zip(path, path[1:], path[2:], path[3:]):
        for step in range(12):  # Catmull-Rom curve through the alpha carbons
            t = step / 12
            smooth.append(tuple(0.5 * (2 * p1[i] + (p2[i] - p0[i]) * t
                                       + (2 * p0[i] - 5 * p1[i] + 4 * p2[i] - p3[i]) * t ** 2
                                       + (3 * p1[i] - p0[i] - 3 * p2[i] + p3[i]) * t ** 3) for i in range(3)))
    z = sum(point[2] for point in smooth) / len(smooth)  # one stroke per chain, sorted by its mean depth
    line = [screen(point) for point in smooth]
    marks.append((z, line, [
        (0.0, 2.6, grey(20, 150, z)),  # (sideways shift, width, ink): outline
        (0.0, 1.9, 255),  # white core
        (0.45, 0.16, grey(60, 185, z)),  # two shading strokes down one side
        (0.72, 0.16, grey(60, 185, z)),
    ]))

pigments = {}
for name, residue, chain, number, x in full:
    if residue in ("BCL", "RG1"):
        pigments.setdefault((chain, number, residue), []).append((name, x))

tail = {f"C{n}" for n in range(1, 21)}  # the greasy tail of bacteriochlorophyll: left out
for (_, _, residue), members in pigments.items():
    if residue == "BCL":
        members = [(n, x) for n, x in members if n not in tail]
    for (_, a), (_, b) in itertools.combinations(members, 2):
        if math.dist(a, b) < 1.75:  # bonded
            va, vb = view(a), view(b)
            z = (va[2] + vb[2]) / 2
            if residue == "BCL":
                marks.append((z, [screen(va), screen(vb)], [(0.0, 0.45, grey(0, 90, z))]))
            else:
                marks.append((z, [screen(va), screen(vb)], [(0.0, 0.26, grey(80, 180, z))]))

image = Image.new("L", SIZE, 255)
draw = ImageDraw.Draw(image)
for _, line, strokes in sorted(marks, key=lambda mark: mark[0]):
    for shift, width, ink in strokes:
        path = [(x + shift * scale, y) for x, y in line]
        r = width * scale / 2
        draw.line(path, fill=ink, width=max(1, round(2 * r)), joint="curve")
        for x, y in (path[0], path[-1]):  # round ends
            draw.ellipse([x - r, y - r, x + r, y + r], fill=ink)

small = image.resize((SIZE[0] // 3, SIZE[1] // 3), Image.LANCZOS)
box = Image.eval(small, lambda g: 255 - g).getbbox()
small.crop(box).save(out, quality=92)
print(small.crop(box).size)
