# nodaysidle Tide — Omarchy Theme

> *"Kiln is warm tension and Halide is cold discipline; Tide is the decompression theme."*

A calm, deep-water decompression theme for **Omarchy / Hyprland**, custom-tailored for the **nodaysidle** workspace. It exists for long reading and writing sessions — docs, specs, PRD drafts, and vault work — where the screen recedes into the background instead of competing for attention.

Deep petrol green-black with a seafoam accent and a single dusty-rose counter-tone, nothing more.

![nodaysidle Tide Preview](preview.png)

---

## Palette & Design Tokens

Anchored in deep water (`#07100F`) — a green-black that reads on OLED/IPS dark room panels as water rather than a harsh hole. Seafoam (`#7FD8C4`) is the solitary saturated signal, balanced by a restrained dusty rose (`#E6A399`) counter-tone for errors and the far end of the border gradient.

| Token | Hex | Role in Ecosystem |
| :--- | :--- | :--- |
| **Deep Water** | `#07100F` | Primary background (receding green-black ground) |
| **Abyss** | `#040A0A` | Popovers, lockscreen ground, sunken panels |
| **Shelf** | `#0E1B1A` | Elevated surfaces, cards, containers |
| **Petrol Raise** | `#13241F` | Tabs, hover fills, interactive highlights |
| **Kelp Line** | `#1C3A35` | Inactive borders, bar rim hairline |
| **Seafoam** | `#7FD8C4` | Accent, focus state, active workspace, cursor |
| **Dusty Rose** | `#E6A399` | Error, destructive action, gradient end counter-tone |
| **Halide Sky** | `#8FD9E0` | Info signals, links, tertiary metrics |
| **Sand** | `#E8C88F` | Warning alerts |
| **Paper Sea** | `#DCE7E4` | Primary text (calibrated white matching background temperature) |
| **Wet Stone** | `#5A7370` | Muted labels, secondary metadata, comments |

---

## Architectural Characteristics

### 1. The Softest Frame: 30° Gradient & Full Squircle
- **Gradient Frame**: 2px border at 30°: `seafoam (#7FD8C4EE)` → `mid water (#4E8F86CC)` → `deep petrol (#2A5551B3)` → `dusty rose (#E6A399D9)` → `seafoam (#7FD8C4E6)`. At 80–90% alpha, windows look lit from behind rather than hard-outlined.
- **Squircle Curvature**: `rounding = 20` with `rounding_power = 4.0` provides maximum continuous Apple/Tauri-grade superellipse curvature.
- **Floating Insets**: Inset gaps (`gaps_in = 8`, `gaps_out = { top = 4, right = 14, bottom = 14, left = 14 }`) ensure detached, floating window rhythm.
- **Single Focus Sweep**: Border rotation triggers once on focus change (`borderangle`, style `once`, speed `8.0` with `tideGlide`) — a single settling animation, never a distracting continuous loop.

### 2. Low-Cost Decompression Depth (Blur & Soft Shadow)
- Blur is enabled with low-cost tuning: `size = 3`, `passes = 2`, `noise = 0.05`, and `popups = false`. Maintains 120Hz on iGPUs even with browser video or screen sharing.
- Layer rules blur the translucent bar, notifications, and OSDs while leaving terminal text fully crisp and opaque (`opacity = "1.0 1.0"`).
- Soft drop shadow (`range = 22`, `render_power = 2`, low-alpha petrol `rgba(020605CC)`).

### 3. Motion Curves
- **`tideGlide`**: `bezier (0.10, 1.0, 0.20, 1.0)` — calm, asymptotic glide for windows (`speed = 4.5`, `popin 94%`) and workspaces (`speed = 3.5`, `slidefade`).
- **`tideEbb`**: `bezier (0.35, 0.0, 1.0, 1.0)` — gentle fade dismissal for closed surfaces.

### 4. Translucent Deep Water Bar (`shell.toml`)
- 30px bar at `background-alpha = 0.82` over the wallpaper with blurred layer backdrop.
- 1px `#1C3A35` rim with `border-radius = 12`.
- Workspaces as calm dots (`style = "dots"`): active in Seafoam (`#7FD8C4`), occupied in Mid-water (`#4E8F86`), empty in Kelp (`#1C3A35`).
- Centred clock in `#9FBAB5`.

### 5. Ghostty & Herdr Cockpit Integration
Configured exclusively for **Ghostty** and the **Herdr** agent workspace multiplexer:
- Deep petrol background `#07100F`
- Paper sea foreground `#DCE7E4`
- Seafoam cursor `#7FD8C4`
- Petrol selection `#0F2A26`
- Exact 16-color ANSI terminal palette
- Dedicated opaque window rules for `com.mitchellh.ghostty` and `^Herdr.*` (`opacity = "1.0 1.0"`) preserving razor-sharp text clarity while the frames handle squircle curvature and blur.

---

## Wallpapers

Includes 3 bespoke 2560×1440 wallpapers generated specifically for the Tide palette:
1. `01-tide-abyssal-gradient.png` — Quiet deep petrol gradient with ambient underwater glow and seafoam/rose horizon filament.
2. `02-tide-oceanic-caustics.png` — Gentle organic caustics and oceanic ripples.
3. `03-tide-bathymetric-contours.png` — Serene deep-sea bathymetric elevation contours.

---

## Installation & Activation

From the repository directory:

```bash
chmod +x install uninstall hooks/nodaysidle-tide
./install
```

Then switch to Tide anytime:

```bash
omarchy theme set nodaysidle-tide
```

Cycle wallpapers:

```bash
omarchy theme bg next
```
