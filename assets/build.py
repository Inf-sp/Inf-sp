"""Draws the animated DMITRY banner on a 25 x 6 module grid. Run: python3 assets/build.py"""
import random, pathlib
U = 40  # one module
# S square, O circle, a/b/c/d square with one rounded corner: top-left, top-right, bottom-right, bottom-left
LETTERS = [
    ["SSb", "S.S", "S.S", "SSc"],
    ["aSSSb", "S.S.S", "S.S.S", "S.S.S"],
    ["O", "S", "S", "S"],
    ["SSS", ".S.", ".S.", ".S."],
    ["SSb", "S.S", "SSc", "S.S"],
    ["S.S", "dSc", ".S.", ".S."],
]
THEMES = {
    "light": dict(bg="#DCE4F2", grid="#B9C6E0", ink="#22307A", a="#F0476B", b="#F0476B", c="#F7A81B", d="#12936A", O="#12936A"),
    "dark": dict(bg="#22307A", grid="#3A4A9C", ink="#E6ECFA", a="#FF6D8A", b="#FF6D8A", c="#FFC04A", d="#3CCB98", O="#3CCB98"),
}
def path(k):
    h = U / 2
    q = {"a": f"M{h} {h}H-{h}A{U} {U} 0 0 1 {h} -{h}Z", "b": f"M-{h} {h}V-{h}A{U} {U} 0 0 1 {h} {h}Z",
         "c": f"M-{h} -{h}H{h}A{U} {U} 0 0 1 -{h} {h}Z", "d": f"M{h} -{h}V{h}A{U} {U} 0 0 1 -{h} -{h}Z"}
    if k == "S": return f'<rect x="-{h}" y="-{h}" width="{U}" height="{U}"/>'
    if k == "O": return f'<circle r="{h}"/>'
    return f'<path d="{q[k]}"/>'
def build(name, t):
    random.seed(7)
    W, H = 25 * U, 6 * U
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Dmitry">',
         "<style>@media (prefers-reduced-motion:no-preference){.p{animation:s .7s cubic-bezier(.7,0,.15,1) both}}"
         "@keyframes s{from{transform:translate(var(--x),var(--y)) rotate(var(--r))}}</style>",
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/><path stroke="{t["grid"]}" d="'
         + "".join(f"M{x*U} 0V{H}" for x in range(1, 25)) + "".join(f"M0 {y*U}H{W}" for y in range(1, 6)) + '"/>']
    col = 1
    for L in LETTERS:
        for r, row in enumerate(L):
            for c, k in enumerate(row):
                if k == ".": continue
                x, y = (col + c + .5) * U, (1 + r + .5) * U
                dx, dy, rot = random.randint(-70, 70), random.randint(-60, 60), random.choice([-90, -35, 20, 50, 90])
                o.append(f'<g transform="translate({x:g} {y:g})" fill="{t.get(k, t["ink"])}"><g class="p" style="--x:{dx}px;--y:{dy}px;--r:{rot}deg;animation-delay:{.6 + col*.05 + random.random()*.35:.2f}s">{path(k)}</g></g>')
        col += len(L[0]) + 1
    pathlib.Path(__file__).with_name(f"banner-{name}.svg").write_text("\n".join(o + ["</svg>\n"]))
for n, t in THEMES.items(): build(n, t)
