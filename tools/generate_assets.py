#!/usr/bin/env python3
"""
Generate 2560x1440 wallpapers and preview.png for omarchy-theme-nodaysidle-tide.
"""
import os
import math
import subprocess
import tempfile
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BG_DIR = ROOT / "backgrounds"
BG_DIR.mkdir(exist_ok=True)

W, H = 2560, 1440

def render_svg_to_png(svg_content, output_path):
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as f:
        f.write(svg_content)
        temp_svg = f.name
    try:
        subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), temp_svg, "-o", str(output_path)], check=True)
    finally:
        if os.path.exists(temp_svg):
            os.remove(temp_svg)

def make_abyssal_gradient():
    # Deep water calm gradient with radial vignette and faint horizon glow
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <linearGradient id="deepWater" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#040A0A" />
      <stop offset="45%" stop-color="#07100F" />
      <stop offset="70%" stop-color="#0A1817" />
      <stop offset="100%" stop-color="#040A0A" />
    </linearGradient>
    <radialGradient id="oceanGlow" cx="50%" cy="58%" r="48%">
      <stop offset="0%" stop-color="#1C3A35" stop-opacity="0.32" />
      <stop offset="35%" stop-color="#0E1B1A" stop-opacity="0.20" />
      <stop offset="75%" stop-color="#07100F" stop-opacity="0.05" />
      <stop offset="100%" stop-color="#040A0A" stop-opacity="0.0" />
    </radialGradient>
    <linearGradient id="horizonLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7FD8C4" stop-opacity="0.0" />
      <stop offset="30%" stop-color="#7FD8C4" stop-opacity="0.06" />
      <stop offset="50%" stop-color="#7FD8C4" stop-opacity="0.14" />
      <stop offset="70%" stop-color="#E6A399" stop-opacity="0.08" />
      <stop offset="100%" stop-color="#E6A399" stop-opacity="0.0" />
    </linearGradient>
  </defs>

  <!-- Deep ground -->
  <rect width="{W}" height="{H}" fill="url(#deepWater)" />
  
  <!-- Subtle center glow -->
  <rect width="{W}" height="{H}" fill="url(#oceanGlow)" />

  <!-- Horizon accent filament -->
  <path d="M 200 820 Q 1280 812 2360 820" stroke="url(#horizonLine)" stroke-width="1.5" fill="none" />
</svg>"""
    render_svg_to_png(svg, BG_DIR / "01-tide-abyssal-gradient.png")
    print("✔ Created 01-tide-abyssal-gradient.png")

def make_oceanic_caustics():
    # Organic flowing curves resembling deep oceanic caustics & gentle swells
    paths = []
    # Generate 14 gentle sine-like bezier waves
    for i in range(16):
        y_base = 350 + i * 55
        amp1 = 40 + math.sin(i * 0.4) * 20
        amp2 = 50 + math.cos(i * 0.5) * 25
        y1 = y_base + amp1
        y2 = y_base - amp2
        y3 = y_base + (amp1 * 0.6)
        
        # Color alternates between kelp/petrol lines, with seafoam and dusty rose accents
        if i == 7:
            color = "#7FD8C4"
            opacity = 0.22
            width = 1.8
        elif i == 8:
            color = "#8FD9E0"
            opacity = 0.16
            width = 1.4
        elif i == 11:
            color = "#E6A399"
            opacity = 0.14
            width = 1.2
        else:
            color = "#1C3A35"
            opacity = 0.12 + (i % 3) * 0.05
            width = 1.0

        d = f"M 0 {y_base} C 640 {y1}, 1280 {y2}, 1920 {y3}, 2560 {y_base + 10}"
        paths.append(f'<path d="{d}" stroke="{color}" stroke-opacity="{opacity:.2f}" stroke-width="{width}" fill="none"/>')

    curves_svg = "\n  ".join(paths)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#040A0A" />
      <stop offset="60%" stop-color="#07100F" />
      <stop offset="100%" stop-color="#020605" />
    </linearGradient>
    <radialGradient id="ambient" cx="40%" cy="50%" r="55%">
      <stop offset="0%" stop-color="#13241F" stop-opacity="0.45" />
      <stop offset="60%" stop-color="#07100F" stop-opacity="0.10" />
      <stop offset="100%" stop-color="#040A0A" stop-opacity="0.0" />
    </radialGradient>
  </defs>

  <rect width="{W}" height="{H}" fill="url(#bg)" />
  <rect width="{W}" height="{H}" fill="url(#ambient)" />

  {curves_svg}
</svg>"""
    render_svg_to_png(svg, BG_DIR / "02-tide-oceanic-caustics.png")
    print("✔ Created 02-tide-oceanic-caustics.png")

def make_bathymetric_contours():
    # Oceanic depth contour topology (nautical bathymetry)
    contours = []
    center_x, center_y = 1500, 780
    
    for r in range(120, 1100, 48):
        points = []
        steps = 72
        for s in range(steps + 1):
            theta = (s / steps) * 2 * math.pi
            # Add harmonic perturbations for natural organic bathymetry
            perturb = (
                math.sin(theta * 3 + r * 0.01) * 35 +
                math.cos(theta * 5 - r * 0.02) * 25 +
                math.sin(theta * 2) * 45
            )
            curr_r = r + perturb
            px = center_x + curr_r * math.cos(theta) * 1.6
            py = center_y + curr_r * math.sin(theta) * 0.9
            points.append((px, py))
        
        path_str = f"M {points[0][0]:.1f} {points[0][1]:.1f} " + " ".join(f"L {p[0]:.1f} {p[1]:.1f}" for p in points[1:])
        
        # Color mapping by depth
        if r in (408, 648):
            color = "#7FD8C4"
            opacity = 0.25
            swidth = 1.6
        elif r == 840:
            color = "#E6A399"
            opacity = 0.18
            swidth = 1.4
        else:
            color = "#1C3A35"
            opacity = 0.14
            swidth = 1.0

        contours.append(f'<path d="{path_str}" stroke="{color}" stroke-opacity="{opacity}" stroke-width="{swidth}" fill="none"/>')

    contours_svg = "\n  ".join(contours)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <linearGradient id="bathGround" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#040A0A" />
      <stop offset="45%" stop-color="#07100F" />
      <stop offset="100%" stop-color="#020605" />
    </linearGradient>
    <radialGradient id="coreDepth" cx="58%" cy="54%" r="40%">
      <stop offset="0%" stop-color="#0F2A26" stop-opacity="0.30" />
      <stop offset="60%" stop-color="#07100F" stop-opacity="0.10" />
      <stop offset="100%" stop-color="#040A0A" stop-opacity="0.0" />
    </radialGradient>
  </defs>

  <rect width="{W}" height="{H}" fill="url(#bathGround)" />
  <rect width="{W}" height="{H}" fill="url(#coreDepth)" />

  {contours_svg}

  <!-- Minimal coordinate stamp -->
  <text x="140" y="1320" font-family="JetBrainsMono Nerd Font, monospace" font-size="14" fill="#5A7370" letter-spacing="3">TIDE // DECOMPRESSION // 44°12'N 12°40'E</text>
  <text x="140" y="1344" font-family="JetBrainsMono Nerd Font, monospace" font-size="12" fill="#1C3A35" letter-spacing="2">DEPTH RATING: 2000M — PALETTE: PETROL / SEAFOAM / ROSE</text>
</svg>"""
    render_svg_to_png(svg, BG_DIR / "03-tide-bathymetric-contours.png")
    print("✔ Created 03-tide-bathymetric-contours.png")

def make_preview():
    # Render a preview showing the desktop with the translucent bar, squircle window, gradient border, and typography
    pw, ph = 1920, 1080
    preview_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{pw}" height="{ph}" viewBox="0 0 {pw} {ph}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#040A0A" />
      <stop offset="50%" stop-color="#07100F" />
      <stop offset="100%" stop-color="#020605" />
    </linearGradient>
    
    <linearGradient id="activeBorder" x1="0%" y1="0%" x2="86.6%" y2="50%">
      <stop offset="0%" stop-color="#7FD8C4" stop-opacity="0.93" />
      <stop offset="25%" stop-color="#4E8F86" stop-opacity="0.80" />
      <stop offset="50%" stop-color="#2A5551" stop-opacity="0.70" />
      <stop offset="85%" stop-color="#E6A399" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#7FD8C4" stop-opacity="0.90" />
    </linearGradient>

    <filter id="shadow" x="-8%" y="-8%" width="120%" height="120%">
      <feDropShadow dx="0" dy="16" stdDeviation="22" flood-color="#020605" flood-opacity="0.80" />
    </filter>
  </defs>

  <!-- Desktop Wallpaper background -->
  <rect width="{pw}" height="{ph}" fill="url(#bg)" />

  <!-- Subtle ambient background ripples -->
  <path d="M 0 450 C 480 400, 960 520, 1440 460, 1920 480" stroke="#1C3A35" stroke-opacity="0.15" stroke-width="1.5" fill="none"/>
  <path d="M 0 650 C 480 620, 960 700, 1440 640, 1920 660" stroke="#7FD8C4" stroke-opacity="0.12" stroke-width="1.5" fill="none"/>

  <!-- Top Floating Bar (30px high, translucent, rounded 12) -->
  <g transform="translate(14, 8)">
    <rect width="1892" height="30" rx="12" fill="#07100F" fill-opacity="0.82" stroke="#1C3A35" stroke-width="1"/>
    
    <!-- Workspaces (dots) -->
    <circle cx="28" cy="15" r="4.5" fill="#7FD8C4" />
    <circle cx="44" cy="15" r="3.5" fill="#4E8F86" />
    <circle cx="60" cy="15" r="3.5" fill="#1C3A35" />
    <circle cx="76" cy="15" r="3.5" fill="#1C3A35" />

    <!-- Centred Clock -->
    <text x="946" y="20" font-family="JetBrainsMono Nerd Font, monospace" font-size="11" fill="#9FBAB5" text-anchor="middle" font-weight="500">Fri 07 Nov  03:42</text>

    <!-- Right cluster -->
    <text x="1860" y="20" font-family="JetBrainsMono Nerd Font, monospace" font-size="11" fill="#7FD8C4" text-anchor="end">100% 󰁹  VOL 64%  EN</text>
  </g>

  <!-- Active Window: Ghostty terminal running Neovim / spec draft -->
  <g transform="translate(120, 90)" filter="url(#shadow)">
    <!-- Window Border & Outer Shell (2px gradient, 20px radius) -->
    <rect width="1120" height="740" rx="20" fill="#07100F" stroke="url(#activeBorder)" stroke-width="2" />
    
    <!-- Titlebar / Header -->
    <rect x="2" y="2" width="1116" height="42" rx="18" fill="#040A0A" fill-opacity="0.8" />
    <text x="32" y="27" font-family="JetBrainsMono Nerd Font, monospace" font-size="12" fill="#DCE7E4">~/dev/nodaysidle/spec-tide.md — ghostty</text>
    <rect x="1060" y="16" width="12" height="12" rx="6" fill="#1C3A35" />
    <rect x="1080" y="16" width="12" height="12" rx="6" fill="#7FD8C4" />

    <!-- Code / Spec text content -->
    <g transform="translate(36, 80)" font-family="JetBrainsMono Nerd Font, monospace" font-size="13" line-height="1.6">
      <text x="0" y="0" fill="#7FD8C4" font-weight="bold"># Architecture Specification — nodaysidle Tide</text>
      <text x="0" y="32" fill="#5A7370">-- Deep-water decompression: soft 2px gradient frame, full squircle, cheap blur.</text>
      
      <text x="0" y="74" fill="#8FD9E0">local</text>
      <text x="50" y="74" fill="#DCE7E4">active_border_color = {{</text>
      <text x="24" y="98" fill="#DCE7E4">colors = {{</text>
      <text x="48" y="122" fill="#7FD8C4">"rgba(7FD8C4EE)",  -- seafoam head</text>
      <text x="48" y="146" fill="#4E8F86">"rgba(4E8F86CC)",  -- mid water</text>
      <text x="48" y="170" fill="#8FD9E0">"rgba(2A5551B3)",  -- deep petrol</text>
      <text x="48" y="194" fill="#E6A399">"rgba(E6A399D9)",  -- dusty rose counter-tone</text>
      <text x="48" y="218" fill="#7FD8C4">"rgba(7FD8C4E6)",  -- seafoam close</text>
      <text x="24" y="242" fill="#DCE7E4">}},</text>
      <text x="24" y="266" fill="#5A7370">angle = 30,</text>
      <text x="0" y="290" fill="#DCE7E4">}}</text>

      <text x="0" y="340" fill="#E8C88F">hl.config({{</text>
      <text x="24" y="364" fill="#DCE7E4">decoration = {{</text>
      <text x="48" y="388" fill="#DCE7E4">rounding = <tspan fill="#7FD8C4">20</tspan>, rounding_power = <tspan fill="#7FD8C4">4.0</tspan>,</text>
      <text x="48" y="412" fill="#DCE7E4">blur = {{ enabled = <tspan fill="#8FD9E0">true</tspan>, size = <tspan fill="#7FD8C4">3</tspan>, passes = <tspan fill="#7FD8C4">2</tspan> }},</text>
      <text x="48" y="436" fill="#DCE7E4">shadow = {{ enabled = <tspan fill="#8FD9E0">true</tspan>, range = <tspan fill="#7FD8C4">22</tspan>, color = <tspan fill="#E6A399">"rgba(020605CC)"</tspan> }},</text>
      <text x="24" y="460" fill="#DCE7E4">}}</text>
      <text x="0" y="484" fill="#E8C88F">}})</text>

      <!-- Terminal Cursor (Seafoam) -->
      <rect x="0" y="520" width="9" height="18" fill="#7FD8C4" />
      <text x="16" y="534" fill="#5A7370">Decompression mode active. Zero glare, pure focus.</text>
    </g>
  </g>

  <!-- Inactive Window: Elevated Card / Notes -->
  <g transform="translate(1280, 150)" filter="url(#shadow)">
    <rect width="520" height="640" rx="20" fill="#07100F" stroke="#16302C" stroke-width="2" stroke-opacity="0.66" />
    <rect x="2" y="2" width="516" height="38" rx="18" fill="#040A0A" fill-opacity="0.7" />
    <text x="24" y="25" font-family="JetBrainsMono Nerd Font, monospace" font-size="11" fill="#5A7370">Tide Palette Reference</text>
    
    <g transform="translate(28, 70)" font-family="JetBrainsMono Nerd Font, monospace" font-size="12">
      <rect x="0" y="0" width="20" height="20" rx="6" fill="#07100F" stroke="#1C3A35" />
      <text x="32" y="15" fill="#DCE7E4">Deep Water #07100F</text>

      <rect x="0" y="35" width="20" height="20" rx="6" fill="#7FD8C4" />
      <text x="32" y="50" fill="#7FD8C4">Seafoam Accent #7FD8C4</text>

      <rect x="0" y="70" width="20" height="20" rx="6" fill="#E6A399" />
      <text x="32" y="85" fill="#E6A399">Dusty Rose #E6A399</text>

      <rect x="0" y="105" width="20" height="20" rx="6" fill="#1C3A35" />
      <text x="32" y="120" fill="#5A7370">Kelp Line #1C3A35</text>

      <rect x="0" y="140" width="20" height="20" rx="6" fill="#DCE7E4" />
      <text x="32" y="155" fill="#DCE7E4">Paper Sea #DCE7E4</text>
    </g>
  </g>
</svg>"""
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as f:
        f.write(preview_svg)
        temp_svg = f.name
    try:
        subprocess.run(["rsvg-convert", "-w", str(pw), "-h", str(ph), temp_svg, "-o", str(ROOT / "preview.png")], check=True)
    finally:
        if os.path.exists(temp_svg):
            os.remove(temp_svg)
    print("✔ Created preview.png")

if __name__ == "__main__":
    make_abyssal_gradient()
    make_oceanic_caustics()
    make_bathymetric_contours()
    make_preview()
