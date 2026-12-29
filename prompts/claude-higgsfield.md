# Prompt & Protocolo — Claude + Higgsfield (Personajes y Poses 3D)

Guía para usar **Claude** (diseño y refinamiento de prompts) junto con **Higgsfield** (generación de imágenes 3D consistentes) y crear el pack de personajes de cualquier equipo de Fútbol 7.

## Reglas de consistencia
- **Estilo:** 3D chibi / Pixar, cabeza expresiva grande, iluminación de estudio limpia.
- **Identidad fija:** Mantener siempre la misma cara, pelo, barba, accesorios y número de dorsal entre poses del mismo jugador.
- **Uniforme:** Usar los colores y estilo de tu equipo (`config/team.json`); nunca inventar ni deformar el escudo real (el escudo oficial se superpone limpio en postproducción).
- **Fondo:** Fondo transparente (RGBA PNG, recomendado `1400×1400` px) o fondo blanco puro fácil de recortar, con cuerpo completo y margen alrededor de pies y balón.

## Plantilla de prompt para Claude → Higgsfield
```text
3D Pixar chibi stylized 7-a-side football player character, [PLAYER_NICKNAME], jersey number [NUMBER],
wearing [TEAM_PRIMARY_COLOR] jersey with [TEAM_ACCENT_COLOR] details and [DISTINCTIVE_ACCESSORY],
dynamic action pose: [POSE_ACTION — e.g. acrobatic volley / diving goalkeeper save / sprinting dribble / celebration jump / thinking on bench],
expressive face, studio rim lighting, isolated full-body subject on transparent background,
no text, no watermark, no invented club logos.
```

## Convención de nombres recomendada
Guarda los PNG transparentes en `assets/poses/`:
- `<jugador>-<accion>.png` (ej. `motor-reto.png`, `capi-salto.png`, `muro-vuelo.png`, `goleador-cabezazo.png`)

## Validar y catalogar poses automáticamente
```bash
python3 scripts/prepare_poses.py assets/poses --catalog config/poses-catalog.json --sheet scratch/poses-sheet.jpg
```
