"""Draws the README artwork for the FNB58 archive (light + dark SVGs).

Run from the repo root: python3 docs/readme-theme/gen.py .   (rewrites .github/assets/*.svg)

The theme, palette, banner layout and icons come from protechguy/nifty-fnac-28; see README.md
in this folder. Only the device is different: device() and edge() are the FNB58.

Everything is drawn from scratch: no FNIRSI photos or logos. Fonts are system
stacks because GitHub serves README SVGs as images, which can't load web fonts.
"""
import os, sys

ROOT = sys.argv[1]
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

PAL = {
    "light": dict(bg1="#f6f8fa", bg2="#eaeef2", ink="#1f2328", muted="#59636e", line="#d0d7de",
                  accent="#0969da", card="#ffffff", body="#2d333b", body2="#22272e", edge="#57606a",
                  metal="#afb8c1", metal2="#8c959f", glow="#0969da22", pill="#ddf4ff", pillink="#0550ae",
                  ok="#1a7f37", okbg="#dafbe1"),
    "dark": dict(bg1="#0d1117", bg2="#161b22", ink="#e6edf3", muted="#9198a1", line="#30363d",
                 accent="#4493f8", card="#161b22", body="#2d333b", body2="#1c2128", edge="#768390",
                 metal="#8c959f", metal2="#6e7681", glow="#4493f833", pill="#121d2f", pillink="#79c0ff",
                 ok="#3fb950", okbg="#12261e"),
}


def write(path, svg):
    path = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


# Unit geometry, measured from the panel drawings on page 3 of the FNB58 manual v2.2 and checked
# against FNIRSI's product photos. The body is 1.62:1. Every view has the USB-A plug on the left,
# so a port has the same x in the top view and on its edge.
W, H, T = 300, 185, 57          # body width, depth (top view), thickness (edge views)
CAP = 4.7                       # black end caps
C_IN_X, MICRO_X, C_OUT_X = 55.8, 117.8, 179.4   # port edge: Type-C in, Micro-USB in, Type-C out
PD_X = 247.5                    # port edge: PD communication switch
PC_X = 56.3                     # button edge: Micro-USB PC port
WHEEL_X, BACK_X = 202, 258.2    # button edge: left/OK/right toggle and BACK button
BODY, BODY_HI, BODY_LO = "#7f8ba6", "#a9b4cb", "#5f6a84"   # the blue-grey anodised shell
BLACK, CAPS, SILK, BADGE = "#15181d", "#2d333b", "#f0f3f6", "#f0dc7a"


def text(x, y, s, size, fill=SILK, anchor="middle", weight=700, font=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}"{extra}>{s}</text>')


def usb_a_plug(p, y_mid, thick=None):
    """USB-A plug sticking out of the left end. Top view shows the two latch holes."""
    h = thick or 53
    g = f'<rect x="-60" y="{y_mid - h / 2}" width="58" height="{h}" rx="1.5" fill="{p["metal"]}"/>'
    if not thick:
        g += f'<rect x="-60" y="{y_mid - h / 2}" width="58" height="6" fill="#ffffff" opacity="0.18"/>'
        for dy in (-12, 12):
            g += f'<rect x="-37.5" y="{y_mid + dy - 6}" width="9.5" height="12" rx="1.5" fill="#8f8240" stroke="{p["metal2"]}"/>'
        g += f'<rect x="-20.5" y="{y_mid - 8.5}" width="5" height="17" rx="1.5" fill="none" stroke="{p["metal2"]}"/>'
    return g


def shell(p, h):
    """The aluminium body with its two black end caps, h units tall."""
    g = ''.join(f'<rect x="{x}" y="4.5" width="{CAP + 3}" height="{h - 9}" rx="1.5" fill="{CAPS}" stroke="{p["edge"]}" stroke-width="1"/>'
                for x in (-CAP, W - 3))
    g += f'<rect x="0" y="0" width="{W}" height="{h}" rx="3" fill="{BODY}" stroke="{p["edge"]}" stroke-width="1.5"/>'
    for y, c in ((1.5, BODY_LO), (4.5, BODY_HI), (h - 7.5, BODY_HI), (h - 4.5, BODY_LO)):
        g += f'<rect x="1" y="{y}" width="{W - 2}" height="3" fill="{c}" opacity="0.75"/>'
    return g


def type_c(p, cx, cy):
    return (f'<rect x="{cx - 22}" y="{cy - 9.5}" width="44" height="19" rx="6" fill="{BODY_LO}"/>'
            f'<rect x="{cx - 18.5}" y="{cy - 6.5}" width="37" height="13" rx="5.5" fill="#05070a" stroke="{p["metal"]}" stroke-width="3"/>'
            f'<rect x="{cx - 13}" y="{cy - 1}" width="26" height="2" rx="1" fill="{p["metal2"]}"/>')


def micro_usb(p, cx, cy, flip=False):
    """Micro-USB socket. The wide side is at the bottom, or at the top when flipped."""
    s = -1 if flip else 1
    pts = " ".join(f"{cx + x:g},{cy + s * y:g}" for x, y in ((-15.5, 5.5), (-15.5, -0.5), (-10.5, -5.5), (10.5, -5.5), (15.5, -0.5), (15.5, 5.5)))
    return (f'<rect x="{cx - 19.5}" y="{cy - 9}" width="39" height="18" rx="5" fill="{BODY_LO}"/>'
            f'<polygon points="{pts}" fill="#05070a" stroke="{p["metal"]}" stroke-width="3" stroke-linejoin="round"/>'
            f'<rect x="{cx - 7.5}" y="{cy - 1.2 + s * 1.5}" width="15" height="2.4" fill="{p["metal2"]}"/>')


def arrow(x1, x2, y, both=False):
    g = f'<path d="M{x1} {y}H{x2}M{x2 - 3} {y - 2.6}L{x2} {y}L{x2 - 3} {y + 2.6}'
    if both:
        g += f'M{x1 + 3} {y - 2.6}L{x1} {y}L{x1 + 3} {y + 2.6}'
    return g + f'" fill="none" stroke="{SILK}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'


def screen():
    """The monitoring page: coloured VBUS / IBUS / PBUS tiles, D+/D-, and the statistics column."""
    x, y = 33, 25                        # 180 x 135, a 4:3 panel
    g = f'<rect x="{x}" y="{y}" width="180" height="135" rx="2" fill="#000000"/>'
    # 9.01236 V x 2.21478 A = 19.9604 W
    for i, (k, c, v, u) in enumerate((("VBUS", "#b3b65c", "9.012 36", "V"), ("IBUS", "#3f8a63", "2.214 78", "A"),
                                      ("PBUS", "#5e3f82", "19.960 4", "W"))):
        ty = y + 1.5 + 28.5 * i
        g += f'<rect x="{x + 1.5}" y="{ty}" width="95" height="26.5" rx="3.5" fill="{c}"/>'
        g += text(x + 5, ty + 6.8, k, 5.6, "#ffffff", "start", 600)
        g += text(x + 82, ty + 22.5, v, 16.5, "#ffffff", "end", 600, extra=' textLength="76" lengthAdjust="spacingAndGlyphs"')
        g += text(x + 93, ty + 22.5, u, 8, "#ffffff", "end")
    g += f'<path d="M{x + 84} {y + 35}h8m-3 -2.4l3 2.4l-3 2.4" fill="none" stroke="#8fe3d0" stroke-width="1.2"/>'
    ty = y + 87.5
    g += f'<rect x="{x + 1.5}" y="{ty}" width="95" height="13" rx="2.5" fill="#23272c"/>'
    for dx, k, c, v in ((5, "D+", "#e3dc4a", "3.300V"), (52, "D\u2212", "#4fc3e8", "0.600V")):
        g += text(x + dx, ty + 9.3, k, 7.5, c, "start", 800) + text(x + dx + 13, ty + 9.3, v, 7.8, "#f0f3f6", "start", 500)
    g += text(x + 5, y + 114, "QC2.0 9V", 8, "#f0f3f6", "start", 500)
    # 2.21478 A and 19.9604 W for 42 min 10 s
    g += f'<rect x="{x + 101}" y="{y + 1.5}" width="77" height="62" rx="2.5" fill="#232b2c"/>'
    g += text(x + 104, y + 11.5, "Statistics", 8, "#f0f3f6", "start", 600)
    for i, s in enumerate(("01/10", "00:42:10", "1.55650 Ah", "14.0277 Wh")):
        g += text(x + 104, y + 23 + 11.5 * i, s, 7.6, "#c3cad1", "start", 500)
    g += f'<rect x="{x + 101}" y="{y + 66}" width="77" height="19" rx="2.5" fill="#262a2e"/>'
    g += text(x + 104, y + 74, "Offline", 7, "#f0f3f6", "start", 500) + text(x + 175, y + 74, "50%", 7, "#f0f3f6", "end", 500)
    g += f'<rect x="{x + 104}" y="{y + 77.5}" width="71" height="4.5" fill="#3a4046"/><rect x="{x + 104}" y="{y + 77.5}" width="35.5" height="4.5" fill="#45e01f"/>'
    g += f'<rect x="{x + 101}" y="{y + 87.5}" width="77" height="22" rx="2.5" fill="#232b2c"/>'
    g += text(x + 104, y + 96, "Trigger", 7, "#f0f3f6", "start", 500) + text(x + 104, y + 105.5, "QC2.0 9V", 7, "#c3cad1", "start", 500)
    g += f'<rect x="{x + 101}" y="{y + 111.5}" width="77" height="22" rx="2.5" fill="#262a2e"/>'
    g += text(x + 104, y + 120, "Time limit", 7, "#f0f3f6", "start", 500) + text(x + 104, y + 129.5, "02:00:00", 7, "#c3cad1", "start", 500)
    return g


def device(p, x, y, s=1.0, flow=True):
    """Top view of the tester, with (x, y) the body's top-left corner."""
    g = f'<g transform="translate({x},{y}) scale({s})">'
    if flow:   # from the USB-A plug to the USB-A output in the right end cap
        g += (f'<path class="flow" d="M -32 110 C -32 262 346 262 346 {H / 2} L 308 {H / 2}" fill="none" stroke="{p["accent"]}" '
              'stroke-width="3" stroke-linecap="round" stroke-dasharray="2 14"/>')
    # the toggle and the BACK button poke out of the top edge
    g += f'<rect x="{WHEEL_X - 16}" y="-4" width="32" height="8" rx="2.5" fill="{CAPS}" stroke="{p["edge"]}" stroke-width="1"/>'
    g += f'<rect x="{WHEEL_X - 8}" y="-8" width="16" height="9" rx="2" fill="{CAPS}" stroke="{p["edge"]}" stroke-width="1"/>'
    g += f'<rect x="{BACK_X - 11}" y="-2" width="22" height="5" rx="1.5" fill="{CAPS}" stroke="{p["edge"]}" stroke-width="1"/>'
    g += usb_a_plug(p, H / 2) + shell(p, H)
    g += f'<rect x="19.6" y="15.6" width="207.4" height="153.4" rx="13" fill="#0b0d10"/>'
    g += screen()
    g += f'<rect x="238" y="70" width="50.5" height="18" rx="3" fill="{BADGE}"/>' + text(263.2, 83.6, "FNB58", 13, "#0b0d10", weight=800)
    g += (f'<g fill="none" stroke="{SILK}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
          '<path d="M243 105H252L255.5 93.5L259.5 111L262.5 100L264.5 105H269"/><path d="M276 100.5Q279 105 276 109.500M280 97.500Q285 105 280 112.5"/></g>'
          f'<circle cx="270" cy="105" r="2.2" fill="{SILK}"/>')
    return g + '</g>'


def edge(p, x, y, s, kind):
    """Edge view, USB-A plug stub on the left. kind is 'ports' or 'buttons'.

    The ports edge is seen with the screen facing up, the button edge with it facing down:
    that is the way round that keeps the plug on the left, and the way its lettering reads.
    """
    mid = T / 2
    g = f'<g transform="translate({x},{y}) scale({s})">' + usb_a_plug(p, mid, thick=20) + shell(p, T)
    if kind == "ports":
        cy = 28.5
        for cx, t in ((C_IN_X, "TYPE-C"), (MICRO_X, "MicroUSB"), (C_OUT_X, "TYPE-C")):
            g += text(cx, 16.2, t, 7.6)
        g += type_c(p, C_IN_X, cy) + micro_usb(p, MICRO_X, cy) + type_c(p, C_OUT_X, cy)
        g += text(88, 25, "IN", 6.6) + arrow(81.5, 95, cy + 1, both=True)
        g += text(147.2, 25, "OUT", 6.6) + arrow(142.5, 152, cy + 1)
        g += f'<path d="M{W - 0.8} 8H226Q216.4 8 216.4 17V40Q216.4 49 226 49H{W - 0.8}Z" fill="{BLACK}"/>'
        g += f'<rect x="224" y="14" width="47" height="28" rx="4" fill="#05070a" stroke="#2f353d" stroke-width="1"/>'
        g += f'<rect x="231" y="22" width="30" height="13" rx="2.5" fill="#1c2128" stroke="{p["edge"]}" stroke-width="1"/>'
        g += f'<rect x="244" y="19.5" width="15" height="18" rx="2.5" fill="#2d333b" stroke="{p["edge"]}" stroke-width="1"/>'
        g += text(285.2, 27, "ON / OFF", 4.8) + text(285.2, 34.5, "PD COM", 5.4)
    else:
        cy = 30.5
        g += text(24.5, 27, "PC", 7.6)
        g += f'<g fill="none" stroke="{SILK}" stroke-width="1.2"><rect x="20" y="30" width="9" height="5.5" rx="0.8"/><path d="M24.5 35.5V38M20.5 38H28.5"/></g>'
        g += micro_usb(p, PC_X, cy, flip=True)
        g += f'<circle cx="140" cy="17" r="2.4" fill="#05070a" stroke="{BODY_LO}" stroke-width="1"/>'
        g += (f'<path d="M116 30Q131 20 146 30M116 30l1 -3.600M116 30l3.7 0.300M146 30l-1 -3.600M146 30l-3.7 0.300M131 25.500V30M129 28.200L131 30.200L133 28.2" '
              f'fill="none" stroke="{SILK}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>')
        g += text(131, 41.5, "OK", 10, weight=800)
        g += f'<path d="M{W - 0.8} 8H165.500Q156 8 156 17V40Q156 49 165.5 49H{W - 0.8}Z" fill="{BLACK}"/>'
        g += f'<rect x="168.5" y="19" width="67" height="19.5" rx="7" fill="#05070a" stroke="#2f353d" stroke-width="1"/>'
        g += f'<rect x="{WHEEL_X - 24}" y="20.5" width="48" height="16.5" rx="3" fill="#2d333b" stroke="{p["edge"]}" stroke-width="1"/>'
        for dx in (-20, -16, -12, 12, 16, 20):
            g += f'<path d="M{WHEEL_X + dx} 22V35.5" stroke="#05070a" stroke-width="1.6"/>'
        g += f'<rect x="{WHEEL_X - 8}" y="19.5" width="16" height="18.5" rx="2" fill="#3b424c" stroke="{p["edge"]}" stroke-width="1"/>'
        g += f'<circle cx="{BACK_X}" cy="28.8" r="12" fill="#1c2128" stroke="{p["edge"]}" stroke-width="1.2"/><circle cx="{BACK_X}" cy="28.8" r="4" fill="#05070a"/>'
        g += text(285.2, 31.2, "BACK", 7)
    return g + '</g>'


def hero(theme):
    p = PAL[theme]
    w, h = 1600, 520
    # No version numbers here, so the banner never goes stale when FNIRSI ships an update.
    pills = [("Firmware", p["pill"], p["pillink"]), ("PC app", p["pill"], p["pillink"]),
             ("Manual", p["pill"], p["pillink"]), ("✓ SHA-256 verified", p["okbg"], p["ok"])]
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="FNIRSI FNB58 firmware archive">
<style>.flow{{animation:flow 1.6s linear infinite}}@keyframes flow{{to{{stroke-dashoffset:-32}}}}
@media (prefers-reduced-motion:reduce){{.flow{{animation:none}}}}</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["bg1"]}"/><stop offset="1" stop-color="{p["bg2"]}"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{p["accent"]}" stop-opacity="0.18"/><stop offset="1" stop-color="{p["accent"]}" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{p["line"]}" stroke-width="1" opacity="0.55"/></pattern></defs>
<rect width="{w}" height="{h}" rx="24" fill="url(#bg)"/>
<rect width="{w}" height="{h}" rx="24" fill="url(#grid)"/>
<ellipse cx="380" cy="260" rx="380" ry="230" fill="url(#glow)"/>
{device(p, 202, 126, 1.45)}
<text x="800" y="168" font-family="{SANS}" font-size="26" font-weight="600" letter-spacing="3" fill="{p["accent"]}">FNIRSI USB FAST CHARGE TESTER</text>
<text x="796" y="262" font-family="{SANS}" font-size="96" font-weight="800" fill="{p["ink"]}">FNB58</text>
<text x="800" y="318" font-family="{SANS}" font-size="44" font-weight="300" fill="{p["ink"]}">Firmware archive</text>
<text x="800" y="370" font-family="{SANS}" font-size="24" fill="{p["muted"]}">Official files, byte-identical to FNIRSI's downloads.</text>
'''
    x = 800
    for text, bg, ink in pills:
        wpx = 34 + len(text) * 11.4
        svg += f'<rect x="{x}" y="404" width="{wpx:.0f}" height="44" rx="22" fill="{bg}" stroke="{ink}" stroke-opacity="0.35"/>'
        svg += f'<text x="{x + wpx / 2:.0f}" y="433" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="600" fill="{ink}">{text}</text>'
        x += wpx + 14
    svg += '</svg>'
    write(f".github/assets/hero-{theme}.svg", svg)


def icon(name, color):
    paths = {
        "chip": '<rect x="14" y="14" width="36" height="36" rx="6" fill="none" stroke="C" stroke-width="4"/><rect x="24" y="24" width="16" height="16" rx="2" fill="C"/>'
                + ''.join(f'<path d="M{a} 6v8M{a} 50v8M6 {a}h8M50 {a}h8" stroke="C" stroke-width="4" stroke-linecap="round"/>' for a in (24, 32, 40)),
        "app": '<rect x="6" y="12" width="52" height="34" rx="5" fill="none" stroke="C" stroke-width="4"/><path d="M2 54h60" stroke="C" stroke-width="4" stroke-linecap="round"/><path d="M14 36l9-9 7 6 12-13" fill="none" stroke="C" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
        "book": '<path d="M32 14c-6-5-16-6-26-4v40c10-2 20-1 26 4 6-5 16-6 26-4V10c-10-2-20-1-26 4z" fill="none" stroke="C" stroke-width="4" stroke-linejoin="round"/><path d="M32 14v40" stroke="C" stroke-width="4"/>',
    }
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">{paths[name].replace("C", color)}</svg>'


def ports(theme):
    """Annotated top view plus both edges. Port roles and limits from the manual v2.2 (pages 1 and 3)."""
    p = PAL[theme]
    w, h = 1600, 1050
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="FNB58 ports and buttons">'
    svg += f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{p["bg1"]}" stroke="{p["line"]}" stroke-width="2"/>'

    def label(x, y, tx, ty, t1, t2, anchor, c):
        dx = 12 if anchor == "start" else -12
        s = f'<path d="M{x} {y} L{tx} {ty}" stroke="{c}" stroke-width="2.5" fill="none"/><circle cx="{x}" cy="{y}" r="6" fill="{c}"/>'
        s += f'<text x="{tx + dx}" y="{ty - 4}" text-anchor="{anchor}" font-family="{SANS}" font-size="32" font-weight="700" fill="{p["ink"]}">{t1}</text>'
        s += f'<text x="{tx + dx}" y="{ty + 32}" text-anchor="{anchor}" font-family="{SANS}" font-size="26" fill="{p["muted"]}">{t2}</text>'
        return s

    def heading(y, t):
        return f'<text x="48" y="{y}" font-family="{SANS}" font-size="24" font-weight="700" letter-spacing="2" fill="{p["muted"]}">{t}</text>'

    io, pc = p["accent"], p["ok"]
    sc, bx = 1.4, 590                       # scale and body left edge for all three views
    X = lambda u: bx + u * sc               # unit x -> canvas x
    # top view
    svg += heading(64, "TOP")
    ty = 110
    svg += device(p, bx, ty, sc, flow=False)
    svg += label(X(-31), ty + H / 2 * sc, 470, 300, "Input · USB-A plug", "max 28 V", "end", io)
    svg += label(X(W + CAP), ty + H / 2 * sc, 1110, 300, "Output · USB-A socket", "to the phone or load", "start", io)
    # button edge (the top edge in the view above)
    ey = 480
    svg += heading(ey - 30, "BUTTON EDGE · SCREEN FACING DOWN")
    svg += edge(p, bx, ey, sc, "buttons")
    svg += label(X(PC_X), ey + T * sc, 470, ey + 140, "Micro-USB PC port", "flash from here · max 16 V", "end", pc)
    svg += label(X(WHEEL_X), ey + T * sc, 1110, ey + 140, "Hold OK, then plug in", "middle press of the toggle", "start", pc)
    # port edge (the bottom edge in the top view)
    oy = 740
    svg += heading(oy - 30, "PORT EDGE · SCREEN FACING UP")
    svg += edge(p, bx, oy, sc, "ports")
    svg += label(X(C_IN_X), oy + T * sc, 470, oy + 140, "Input · USB-C socket", "max 28 V", "end", io)
    svg += label(X(MICRO_X), oy + T * sc, 470, oy + 240, "Input · Micro-USB socket", "max 28 V", "end", io)
    svg += label(X(PD_X), oy + T * sc, 1110, oy + 140, "PD communication switch", "back to OFF after PD use", "start", p["muted"])
    svg += label(X(C_OUT_X), oy + T * sc, 1110, oy + 240, "Output · USB-C socket", "to the phone or load", "start", io)
    svg += '</svg>'
    write(f".github/assets/ports-{theme}.svg", svg)


for t in ("light", "dark"):
    hero(t); ports(t)
for name, c in (("chip", "#0969da"), ("app", "#0969da"), ("book", "#0969da")):
    write(f".github/assets/icon-{name}.svg", icon(name, c))
print("ok")
