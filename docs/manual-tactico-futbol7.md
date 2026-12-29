# Manual Táctico Universal — Fútbol 7

> **Fuente de verdad táctica** para producir cápsulas educativas de Fútbol 7. Todo guion y animación debe pasar auditoría contra estas reglas antes de renderizar.

---

## 1. Cinco Reglas Duras
1. **El volante central (`#5`) conecta, nunca define:** El `#5` recibe, gira y filtra el pase; quien define la jugada es el delantero (`#9`) o el jugador de banda que llega al área.
2. **Estructura táctica fija por episodio:** Mostrar primero **cómo NO hacerlo** (el error común), luego rebobinar y enseñar **al menos 3 opciones correctas** numeradas (`1`, `2`, `3`) según la presión rival.
3. **Lectura de la presión rival (regla madre):**
   - **0 rivales presionan:** el defensor con balón conduce hacia adelante hasta atraer una marca.
   - **1 rival presiona:** pase simple al compañero libre y avanzar por ese costado.
   - **2 rivales presionan:** abrir a la **banda libre**, o el **5 baja entre centrales** (`3 vs 2` con el arquero como primer pasador), o **cambio de lado**.
   - **3 o más rivales presionan alto:** **saltar la presión al 9** que fija centrales → descarga de primera al `#5` de frente → salida a la banda libre.
4. **Roles coherentes en cancha:** Cada personaje de `config/team.json` mantiene su posición real en todas las jugadas; rota los protagonistas entre episodios según la situación táctica.
5. **Auditoría previa al render:** Ningún video se renderiza sin correr `python3 scripts/audit_episode.py` y verificar las reglas editoriales (duración `<= 45 s`, portada legible, sin marcador falso, sin URL dentro del video).

---

## 2. Posiciones Base en Fútbol 7 (2-3-1 / 3-2-1 / 4-1-1)
| Posición | Rol en ataque | Rol en defensa |
|---|---|---|
| **Arquero (`#01`)** | Primer pasador en salida limpia | Ordena la línea y achica espacios |
| **Centrales (`#4`, `#6`)** | Amplitud para salir, conducción sin presión | Esperar (no cazar), cobertura diagonal, despeje alto y a la banda |
| **Volante central (`#5`)** | Señuelo si está marcado, baja entre centrales, gira y asiste | Equilibrio en el centro, corta pases interiores |
| **Bandas / Laterales (`#15`, `#20`)** | Atacan en amplitud y llegan al segundo palo | Repliegan rápido para armar bloque `4-1-1` y evitar `2 vs 4` |
| **Delantero (`#9`)** | Fija a los centrales arriba, descarga de primera y define | Inicia la orientación de la presión |
| **Árbitro / DT (`#00`)** | Activa el rebobinado y marca la regla del episodio | Controla la transición error → solución |
