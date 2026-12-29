"""Light the generated 3D contribution graph like a physical object.

github-profile-3d-contrib draws flat-coloured cubes. This adds, in place:
a metal material (diffuse and specular light on a height map taken from the
faces' brightness, roughened with fractal noise), haze over the far rows,
and a slow beam of warm light through the air. Run after every regeneration;
running it twice changes nothing.

    python3 .github/scripts/finish-3d.py profile-3d-contrib/profile-navy-gold.svg
"""
import re
import sys

MARK = 'id="km-pbr"'

DEFS = """<defs>
<filter id="km-pbr" x="0" y="0" width="1280" height="850" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="5" result="grain"/>
<feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  .3 .59 .11 0 0" result="lum"/>
<feGaussianBlur in="lum" stdDeviation=".55" result="soft"/>
<feComposite in="grain" in2="soft" operator="arithmetic" k2=".045" k3="1" result="height"/>
<feDiffuseLighting in="height" surfaceScale="7" diffuseConstant="1.05" lighting-color="#fff" result="diff"><feDistantLight azimuth="290" elevation="58"/></feDiffuseLighting>
<feSpecularLighting in="height" surfaceScale="7" specularConstant="1" specularExponent="28" lighting-color="#ffeccb" result="spec"><fePointLight x="1150" y="40" z="520"/></feSpecularLighting>
<feComposite in="SourceGraphic" in2="diff" operator="arithmetic" k1=".92" k2=".14" result="lit"/>
<feComposite in="spec" in2="SourceGraphic" operator="arithmetic" k1="1.1" k2=".12" result="shine"/>
<feComposite in="lit" in2="shine" operator="arithmetic" k2="1" k3="1" result="metal"/>
<feComposite in="metal" in2="SourceAlpha" operator="in"/>
</filter>
<filter id="km-air" x="0" y="0" width="1280" height="850" filterUnits="userSpaceOnUse">
<feTurbulence type="fractalNoise" baseFrequency=".004 .011" numOctaves="3" seed="8" result="fog"/>
<feColorMatrix in="fog" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.6 -.55" result="motes"/>
<feComposite in="SourceGraphic" in2="motes" operator="in"/>
</filter>
<linearGradient id="km-haze" x1="0" y1="0" x2="0" y2="850" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="#0E1726" stop-opacity=".62"/><stop offset=".42" stop-color="#0E1726" stop-opacity="0"/>
</linearGradient>
<linearGradient id="km-beam" x1="1280" y1="0" x2="520" y2="760" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="#E2C990" stop-opacity=".2"/><stop offset=".55" stop-color="#E2C990" stop-opacity=".05"/><stop offset="1" stop-color="#E2C990" stop-opacity="0"/>
</linearGradient>
<radialGradient id="km-vig" cx="640" cy="470" r="820" gradientUnits="userSpaceOnUse">
<stop offset=".55" stop-color="#05080F" stop-opacity="0"/><stop offset="1" stop-color="#05080F" stop-opacity=".55"/>
</radialGradient>
</defs>"""

AIR = """<g pointer-events="none">
<rect width="1280" height="850" fill="url(#km-haze)"/>
<g filter="url(#km-air)"><path d="M1280 0H1010L330 850H760L1280 210Z" fill="url(#km-beam)"><animate attributeName="opacity" values=".75;1;.75" dur="9s" repeatCount="indefinite"/></path></g>
<rect width="1280" height="850" fill="url(#km-vig)"/>
</g>"""


def finish(svg: str) -> str:
    if MARK in svg:
        return svg
    svg = svg.replace("</style>", "</style>" + DEFS, 1)
    # the first group after the background holds every cube
    m = re.search(r'class="fill-bg"\s*(?:/>|></rect>)\s*<g>', svg)
    if not m:
        raise SystemExit("finish-3d: cube group not found, the generator's output changed")
    start = m.end() - len("<g>")
    depth, i = 0, start
    for t in re.finditer(r"<(/?)g\b[^>]*?(/?)>", svg[start:]):
        if t.group(2):
            continue
        depth += -1 if t.group(1) else 1
        if depth == 0:
            i = start + t.end()
            break
    cubes = svg[start:i]
    return svg[:start] + '<g filter="url(#km-pbr)">' + cubes[len("<g>"):] + AIR + svg[i:]


if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(finish(text))
