-- nodaysidle Tide — Hyprland Configuration (Lua)
-- Deep-water decompression: soft 2px gradient frame, full squircle, cheap blur.

local active_border_color = {
  colors = {
    "rgba(7FD8C4EE)", -- seafoam head
    "rgba(4E8F86CC)", -- mid water
    "rgba(2A5551B3)", -- deep petrol
    "rgba(E6A399D9)", -- dusty rose tail
    "rgba(7FD8C4E6)", -- seafoam close
  },
  angle = 30,
}

local inactive_border_color = {
  colors = {
    "rgba(07100FFF)",
    "rgba(16302CAA)", -- kelp hairline
    "rgba(07100FFF)",
  },
  angle = 30,
}

hl.config({
  general = {
    col = {
      active_border = active_border_color,
      inactive_border = inactive_border_color,
    },
    gaps_in = 8,
    gaps_out = { top = 4, right = 14, bottom = 14, left = 14 },
    border_size = 2,
  },

  group = {
    col = {
      border_active = active_border_color,
      border_inactive = inactive_border_color,
      border_locked_active = active_border_color,
      border_locked_inactive = inactive_border_color,
    },
    groupbar = {
      col = {
        active = "rgba(7FD8C444)",
        inactive = "rgba(040A0ACC)",
      },
      text_color = "rgb(A0E8D6)",
      text_color_inactive = "rgba(90, 115, 112, 0.75)",
      blur = true,
      gradient_rounding = 10,
    },
  },

  decoration = {
    rounding = 20,
    rounding_power = 4.0, -- full squircle

    active_opacity = 1.0,
    inactive_opacity = 1.0,

    dim_inactive = true,
    dim_strength = 0.14, -- gentle falloff; soft themes stay legible
    dim_special = 0.26,

    blur = {
      enabled = true,
      size = 3,          -- cheap: third of default cost
      passes = 2,
      new_optimizations = true,
      ignore_opacity = true,
      xray = false,
      noise = 0.05,
      contrast = 0.90,
      brightness = 0.80,
      vibrancy = 0.12,
      vibrancy_darkness = 0.0,
      popups = false,    -- popups stay crisp and cheap
    },

    shadow = {
      enabled = true,
      range = 22,
      render_power = 2,
      color = "rgba(020605CC)",
      color_inactive = "rgba(02060588)",
    },
  },
})

hl.curve("tideGlide", { type = "bezier", points = { { 0.10, 1.0 }, { 0.20, 1.0 } } })
hl.curve("tideEbb", { type = "bezier", points = { { 0.35, 0.0 }, { 1.0, 1.0 } } })

-- Single slow rotation of the gradient frame per focus change.
hl.animation({ leaf = "borderangle", enabled = true, speed = 8.0, bezier = "tideGlide", style = "once" })
hl.animation({ leaf = "windowsIn", enabled = true, speed = 4.5, bezier = "tideGlide", style = "popin 94%" })
hl.animation({ leaf = "windowsOut", enabled = true, speed = 3.5, bezier = "tideEbb", style = "fade" })
hl.animation({ leaf = "layersIn", enabled = true, speed = 3.0, bezier = "tideGlide", style = "fade" })
hl.animation({ leaf = "layersOut", enabled = true, speed = 2.0, bezier = "tideEbb", style = "fade" })
hl.animation({ leaf = "workspaces", enabled = true, speed = 3.5, bezier = "tideGlide", style = "slidefade" })

-- Terminals stay fully opaque: blur belongs on the frames, not on text.
o.window({ tag = "terminal" }, { tag = "-default-opacity", opacity = "1.0 1.0" })
o.window({ tag = "default-opacity" }, { opacity = "1.0 1.0" })
o.window({ class = "com.mitchellh.ghostty" }, { opacity = "1.0 1.0" })
o.window({ tag = "chromium-based-browser" }, { opacity = "0.98 0.96" })
o.window({ tag = "firefox-based-browser" }, { opacity = "0.98 0.96" })

-- Layer surface blurs (includes omarchy-bar for translucent deep-water bar surface)
hl.layer_rule({ match = { namespace = "^(omarchy-bar|omarchy-notifications|omarchy-osd|omarchy-reminders)$" }, blur = true })
hl.layer_rule({ match = { class = "^(xwaylandvideobridge)$" }, blur = false })
