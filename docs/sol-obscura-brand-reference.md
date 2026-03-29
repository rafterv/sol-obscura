# Sol Obscura — Brand & Project Reference

> Single source of truth for design tokens, typography, event data, and technical specs.
> Upload to the Sol Obscura Perplexity Space for persistent context across all threads.

---

## Event Facts

| Property                 | Value                                                       |
| ------------------------ | ----------------------------------------------------------- |
| Event name               | Sol Obscura — Total Eclipse Gathering                       |
| Date                     | 12 August 2026                                              |
| Venue                    | South of Tortosa, Ebro Delta river valley, Catalonia, Spain |
| Totality start           | 20:29:51 CEST                                               |
| Totality duration        | 1 minute 31 seconds                                         |
| Sun altitude at totality | 4.7° above western horizon                                  |
| Saros cycle              | 126                                                         |
| Nearest city             | Tortosa, Catalonia                                          |
| Audience                 | General Spanish / Catalan public, all ages                  |

---

## Colour Tokens

```css
:root {
  /* ── Core — extracted from sol-obscura.com ── */
  --color-bg:           #0A1A1F;   /* Deep Void — primary background */
  --color-solar-gold:   #FFB81F;   /* Solar Gold — primary accent, CTAs */
  --color-pale-gold:    #FDDC91;   /* Pale Gold — secondary accent, body text on dark */
  --color-text:         #FCF7F7;   /* Warm Off-White — reading text */
  --color-divider:      #656343;   /* Olive Shadow — dividers, subtle UI chrome */
  --color-grey-mid:     #A9A9A9;   /* Mid Grey — disabled / placeholder text */
  --color-grey-light:   #C1C1C1;   /* Light Grey — borders */

  /* ── Extended — event dashboard & installations ── */
  --color-corona:       #E05C00;   /* Corona Orange — data alerts, diamond-ring moment */
  --color-panel:        #1A4A4F;   /* Twilight Teal — panel surfaces, overlays */
  --color-iss-blue:     #C8D8E8;   /* ISS Blue — cool data, Earth feed scenes */
  --color-void:         #050508;   /* Totality Black — Scene 3 background (step-back) */

  /* ── Transparent variants (from site) ── */
  --color-solar-gold-86:  rgba(255, 184, 31, 0.86);
  --color-pale-gold-55:   rgba(253, 220, 145, 0.55);
  --color-pale-gold-50:   rgba(253, 220, 145, 0.50);
  --color-black-50:       rgba(0, 0, 0, 0.5);
}
```

### Colour Usage Guide

| Token                | Use case                                               |
| -------------------- | ------------------------------------------------------ |
| `--color-bg`         | All screen / web backgrounds                           |
| `--color-solar-gold` | Headings, CTAs, countdowns, primary data value         |
| `--color-pale-gold`  | Body text on dark, secondary labels                    |
| `--color-text`       | Long-form reading text                                 |
| `--color-corona`     | Alert states, peak solar wind values, diamond-ring cue |
| `--color-panel`      | Card / panel surfaces (slightly lighter than bg)       |
| `--color-iss-blue`   | ISS feed scenes, geomagnetic / Earth data              |
| `--color-void`       | Scene 3 (Totality) background — pure step-back         |
| `--color-divider`    | `<hr>` lines, accordion borders                        |

---

## Typography

### Font Stack

```css
:root {
  --font-display: 'Urbanist', sans-serif;       /* Site — display, headings, spaced caps */
  --font-body:    'Poppins', sans-serif;         /* Site — body copy, UI labels */
  --font-data:    'Space Grotesk', sans-serif;   /* Dashboard — data values, science UI */
}
```

### Google Fonts Import

```html
<link href="https://fonts.googleapis.com/css2?family=Urbanist:wght@300;400;600&family=Poppins:wght@300;400&family=Space+Grotesk:wght@400;500&display=swap" rel="stylesheet">
```

### Type Scale

| Role                  | Font          | Weight      | Size (desktop)               | Size (OBS 1080p)               |
| --------------------- | ------------- | ----------- | ---------------------------- | ------------------------------ |
| Hero / event title    | Urbanist      | 300 (Light) | 64–80px, wide letter-spacing | 72px, `letter-spacing: 0.15em` |
| Section headings      | Urbanist      | 400         | 32–40px                      | 40px                           |
| Body copy             | Poppins       | 300         | 16–18px                      | 20px                           |
| Bilingual data labels | Poppins       | 300         | 14px                         | 18px                           |
| Primary data value    | Space Grotesk | 500         | 48–96px                      | 96px                           |
| Secondary data label  | Space Grotesk | 400         | 14–16px                      | 18px                           |

### Bilingual Label Pattern

All labels: **Catalan first, Spanish second**.

```
Vent solar / Viento solar: 487 km/s
Totalitat / Totalidad: 1 min 31 s
Falten / Faltan: 2h 14min
```

---

## OBS Scene Schedule

| Scene                   | Time (CEST)         | Key content                                                        |
| ----------------------- | ------------------- | ------------------------------------------------------------------ |
| AMBIENT_COSMOS          | Aug 10–12 daytime   | NASA ISS live feed, NOAA solar wind overlay, countdown top-right   |
| ECLIPSE_BUILD           | Aug 12 ~18:30–20:25 | timeanddate.com live tracker, large countdown centre               |
| TOTALITY                | Aug 12 20:28–20:32  | Black bg, minimal text, single SDO coronal image, NO countdown     |
| POST_ECLIPSE_REFLECTION | Aug 12 20:32+       | Saros 126 title card, NASA SVS loops, NOAA K-index                 |
| NIGHT_AMBIENT           | Nightly 22:00–07:00 | Full-screen ISS feed, ISS ground track, rotating science fact card |

### Totality Scene 3 — Exact Text (bilingual)

```
Totalitat: 1 minut 31 segons — 20:29:51
Totalidad: 1 minuto 31 segundos — 20:29:51
```

---

## Live Data Sources

| Data                           | Provider        | URL                                                                       |
| ------------------------------ | --------------- | ------------------------------------------------------------------------- |
| ISS live Earth view            | NASA / YouTube  | https://www.youtube.com/watch?v=sWasdbDVNvc                               |
| Solar wind speed & density     | NOAA SWPC JSON  | https://services.swpc.noaa.gov/products/solar-wind/plasma-1-day.json      |
| Solar wind magnetic field (Bz) | NOAA SWPC JSON  | https://services.swpc.noaa.gov/products/summary/solar-wind-mag-field.json |
| Geomagnetic K-index            | NOAA SWPC JSON  | https://services.swpc.noaa.gov/products/noaa-scales.json                  |
| Aurora forecast                | NOAA SWPC JSON  | https://services.swpc.noaa.gov/json/ovation_aurora_latest.js              |
| SDO solar imagery (live)       | NASA SDO        | https://sdo.gsfc.nasa.gov/assets/img/browse/                              |
| Eclipse live stream            | timeanddate.com | https://www.youtube.com/watch?v=DtjbfQtqlsY                               |
| Eclipse tracker page           | timeanddate.com | https://www.timeanddate.com/eclipse/solar/2026-august-12                  |
| ISS tracker                    | ESA             | https://isstracker.spaceflight.esa.int                                    |

All NOAA SWPC endpoints are free, public, and require no API key.

---

## Event Values (Burning Man-adjacent)

These should be reflected in all design, copy, and programming decisions:

- **Radical Respect** — consent is sacred; installations are opt-in
- **Self-Expression** — welcome in all forms, bounded by others' limits
- **Immediacy** — draw people into the moment; screens step back, not forward
- **Leave No Trace** — all installations removable; waste minimisation by default
- **Radical Inclusion** — all ages, bodies, backgrounds; accessibility in all decisions
- **Communal Care** — mutual support; programming encourages looking out for one another
- **Radical Self-Reliance** — event provides the frame; community provides the tools
- **Gifting** — time, energy, creations offered freely; no trade or transaction

---

## Key Reference Sites

- https://sol-obscura.com
- https://www.timeanddate.com/eclipse/solar/2026-august-12
- https://svs.gsfc.nasa.gov
- https://eclipsewise.com/pubs/Guide2026.html
