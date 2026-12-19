# nodaysidle Tide — Omarchy Theme

> *"Kiln is warm tension and Halide is cold discipline; Tide is the decompression theme."*

A deep-water decompression theme for **Omarchy / Hyprland**, custom-tailored for the **nodaysidle** ecosystem and tuned for **2560×1440 @ 120Hz/165Hz** on Wayland.

Tide exists for long reading and writing sessions — docs, architecture specs, PRD drafts, and personal vault work — where the screen must recede into the room instead of demanding attention. Deep petrol green-black with a seafoam accent and a single dusty-rose counter-tone, nothing more.

![nodaysidle Tide Preview](preview.png)

---

## Design System & Color Tokens

Anchored in Deep Water (`#07100F`) — a petrol green-black, not blue-black and not neutral. At 3 AM in a dark room panel it reads as water rather than a harsh hole. Seafoam (`#7FD8C4`) is the solitary saturated element (focus, active, cursor, progress). Dusty rose (`#E6A399`) provides the counter-voice (errors, destructive actions, and the trailing edge of the border gradient). Text is calibrated in Paper Sea (`#DCE7E4`), matching the color temperature of the background.

| Token | Hex | Role in Ecosystem |
| :--- | :--- | :--- |
| **Deep Water** | `#07100F` | Primary background (receding petrol green-black ground) |
| **Abyss** | `#040A0A` | Popovers, lockscreen ground, sunken surfaces |
| **Shelf** | `#0E1B1A` | Cards, elevated containers, surface layers |
| **Petrol Raise** | `#13241F` | Tabs, hover fills, interactive highlights |
| **Kelp Line** | `#1C3A35` | Inactive borders, bar rim hairline |
| **Seafoam** | `#7FD8C4` | Primary signal, active focus, workspace dot, cursor |
| **Dusty Rose** | `#E6A399` | Error, destructive action, gradient end counter-tone |
| **Halide Sky** | `#8FD9E0` | Info signals, links, tertiary metrics |
| **Sand** | `#E8C88F` | Warning alerts |
| **Paper Sea** | `#DCE7E4` | Primary text (calibrated white matching background temperature) |
| **Wet Stone** | `#5A7370` | Muted labels, secondary metadata |
| **Wet Stone Dim** | `#65817E` | Code comments, dim text (AA 4.58:1) |

---

## Key Architectural Features

### 1. The Softest Frame: 30° Gradient & Full Squircle
- **30° Multistop Gradient**: A surgical 2px border combining **Seafoam (`#7FD8C4EE`)**, **Mid Water (`#4E8F86CC`)**, **Deep Petrol (`#2A5551B3`)**, and **Dusty Rose (`#E6A399D9`)** along a 30° diagonal axis. Rendered at 80–90% alpha, windows look lit from behind rather than hard-outlined.
- **Squircle Geometry**: Full continuous superellipse curvature (`rounding = 20`, `rounding_power = 4.0`), delivering the most organic geometry in the portfolio.
- **Floating Insets**: Generous gaps (`gaps_in = 8`, `gaps_out = { top = 4, right = 14, bottom = 14, left = 14 }`) ensure windows float comfortably without rigid tiling pressure.

### 2. Single-Sweep Focus Motion
- **`tideGlide`**: `bezier (0.10, 1.0, 0.20, 1.0)` — calm, asymptotic glide for windows (`speed = 4.5`, `popin 94%`) and workspaces (`speed = 3.5`, `slidefade`).
- **`tideEbb`**: `bezier (0.35, 0.0, 1.0, 1.0)` — gentle fade dismissal for closed layers.
- **Single Settle Rotation**: The border gradient animates exactly once per focus change (`borderangle`, style `once`, speed `8.0`). It sweeps smoothly and settles — never looping or creating ambient flicker.

### 3. Tuned Low-Cost Blur & Depth
- **Efficient Blur Tuning**: `size = 3`, `passes = 2`, `noise = 0.05`, with popups and XWayland explicitly bypassed. Roughly one-third the GPU overhead of typical presets, easily maintaining 120Hz/165Hz on Arc iGPUs even with browser video or screen sharing.
- **Soft Petrol Shadow**: Soft atmospheric drop shadow (`range = 22`, `render_power = 2`, low-alpha petrol `rgba(020605CC)`).

### 4. Ghostty & Herdr Cockpit Integration
Configured exclusively for **Ghostty** and the **Herdr** agent workspace multiplexer:
- Deep petrol background (`#07100F`) with paper sea typography (`#DCE7E4`)
- Seafoam block cursor (`#7FD8C4`) with `#07100F` inverse text
- Elevated petrol selection fill (`#0F2A26`) and light foreground (`#EAF5F2`)
- Dedicated opaque window rules for `com.mitchellh.ghostty` and `^Herdr.*` (`opacity = "1.0 1.0"`), guaranteeing zero text-blur smearing.

### 5. Translucent Deep-Water Bar (`shell.toml`)
- 30px bar at `background-alpha = 0.82` over the wallpaper, backed by an active layer blur rule (`omarchy-bar`).
- 1px `#1C3A35` rim with `border-radius = 12`.
- Workspaces as calm dots (`style = "dots"`): active in Seafoam (`#7FD8C4`), occupied in Mid-water (`#4E8F86`), empty in Kelp (`#1C3A35`).
- Centred clock in `#9FBAB5`.
- Full `[notifications]` hierarchy: low urgency in Wet Stone, normal in Seafoam, critical in Dusty Rose.

### 6. Native 2560×1440 Wallpapers
Includes 3 bespoke 2560×1440 wallpapers generated specifically for Tide's decompression palette:
- `01-tide-abyssal-gradient.png` — Quiet deep petrol gradient with ambient underwater glow and seafoam/rose horizon filament.
- `02-tide-oceanic-caustics.png` — Gentle organic caustics and oceanic ripples.
- `03-tide-bathymetric-contours.png` — Serene deep-sea bathymetric elevation contours with nautical coordinates.

---

## Installation & Activation

### 1. Register the Theme
Clone the repository and run the installer:

```bash
git clone https://github.com/nodaysidle/omarchy-theme-nodaysidle-tide.git
cd omarchy-theme-nodaysidle-tide
chmod +x install uninstall hooks/nodaysidle-tide
./install
```

### 2. Activate with Omarchy
```bash
omarchy theme set nodaysidle-tide
```

### 3. Cycle Wallpapers
```bash
omarchy theme bg next
```
*(or press `Super + Ctrl + Space` for the Omarchy wallpaper picker)*

---

## Rebuilding Assets

To regenerate or customize the 2560×1440 wallpapers and theme preview:

```bash
python3 tools/generate_assets.py
```

Requirements: `python3`, `rsvg-convert` (librsvg), and `JetBrainsMono Nerd Font`.

---

## File Architecture

```
omarchy-theme-nodaysidle-tide/
├── colors.toml               # Master color tokens for Omarchy templates
├── hyprland.lua              # 30° gradient frame, squircle geometry, tideGlide motion
├── shell.toml                # Translucent bar, dot workspaces, and notification toasts
├── ghostty.conf              # Ghostty terminal palette & cursor definition
├── btop.theme                # Telemetry skin for system monitoring
├── gtk.css / gtk3.css        # GTK surface styles
├── hyprlock.conf             # Lock screen layout with squircle input and date
├── gum.env.conf              # CLI dialogue environment colors
├── preview.png               # 1920×1080 screenshot for Omarchy theme picker
├── install / uninstall       # Symlink & hook lifecycle scripts
├── hooks/
│   └── nodaysidle-tide       # Omarchy theme-set lifecycle hook
├── tools/
│   └── generate_assets.py    # Procedural SVG/PNG wallpaper & preview builder
└── backgrounds/              # Three bespoke 2560×1440 wallpapers
```

---

## Built for NODAYSIDLE
Part of the [nodaysidle](https://github.com/nodaysidle) workspace — relentless shipping, zero compromise.

Made by NODAYSIDLE — see also Kureksistant, voice control for Hyprland: https://github.com/nodaysidle/kureksistant
