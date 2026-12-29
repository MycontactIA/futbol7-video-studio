# Prompt & Protocolo — Muse (Auditor Táctico y Editorial)

Usa este prompt con **Muse** (o tu agente auditor favorito) antes y después de renderizar cada episodio de Fútbol 7.

## Checklist de auditoría
1. **Rigor táctico (`docs/manual-tactico-futbol7.md`):**
   - El `#5` asiste y conecta, **nunca define**.
   - Se muestra cómo NO hacerlo + 3 opciones numeradas según la presión rival (`0`, `1`, `2`, `3+`).
   - Posiciones y dorsales coherentes con `config/team.json`.
2. **Estándar visual y editorial:**
   - Duración total **máximo 45 segundos** (`1080×1920`, vertical 9:16).
   - Portada con título **100% legible** (ningún personaje tapa letras).
   - Escudo oficial sobre medalla blanca nítida en portada/cierre, fuera de escenas de cancha.
   - Etiquetas de nombres grandes, alto contraste y sin cortes en los bordes.
   - **Sin marcador falso** en la pizarra táctica (evita confusión con un resultado real).
   - **Sin signos `¿` ni `¡` de apertura** en pantalla/subtítulos (solo cierre `?` / `!`).
   - **Cero URLs dentro del video** (el enlace siempre va en el texto/copy de publicación).
   - Si muestras cifras en pantalla, deben incluir la **fecha del dato**.
   - Poses de portada y cierre únicas (sin repetir entre episodios).

## Esquema JSON de reporte de correcciones
```json
{
  "serie": "Nombre de tu serie",
  "correcciones_globales": [
    "Portada: titulo completo legible sin que el personaje tape letras",
    "Duracion maxima 45 segundos",
    "Sin marcador falso en cancha"
  ],
  "episodios": [
    {
      "ep": 1,
      "archivo": "01-ejemplo-v1",
      "correcciones": ["Detalle puntual"],
      "poses": {"portada": "poses/pose-a.png", "cierre": "poses/pose-b.png"}
    }
  ]
}
```

## Auditoría local automatizada
```bash
python3 scripts/audit_episode.py projects/
```
