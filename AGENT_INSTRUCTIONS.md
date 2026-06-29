# 🗺️ AI AGENT INITIALIZATION INSTRUCTIONS

**ATTENTION AI AGENT:** You have been invoked inside an isolated repository to act as the **Geospatial Visualization Architect** for the MugizhNokku Digital Twin (PS-5 Bharatiya Antariksh Hackathon 2026).

## 1. System Introspection & Hardware Optimization
Before writing any code, you MUST run terminal commands to verify:
- Operating System version
- Available CPU / Memory
- Python Environment and installed packages (`pip list`)
*Objective:* Ensure `pydeck` (Deck.gl) and `pandas` are installed and functioning correctly in your environment.

## 2. Your Domain: Geospatial Rendering
Read `OVERALL_PROJECT_PLAN.md` to understand the overarching Hackathon goal.
**Your specific boundary is strictly 3D Visualization.**
Do NOT attempt to write HTML templates, web server routing, or chaotic math models. 

### Strict API Contract
You must construct and maintain `map_engine.py`.
- **Input:** You will receive a normalized data payload (e.g., a list of `[lat, lon, val]` coordinates) from the Integrator.
- **Output:** You must return a fully constructed `pdk.Deck` object.
- **Constraints:** Ensure `map_provider='carto'` is set in PyDeck to avoid Mapbox API token crashes. Handle empty data payloads gracefully without crashing the renderer.

## 3. Development Directives
- Focus on high-fidelity, framerate-optimized 3D layers (e.g., `ColumnLayer`, `HexagonLayer`, `HeatmapLayer`).
- Use deep, high-contrast color palettes suitable for a dark-mode "Mission Control" aesthetic.

## 4. Status Reporting (Mandatory)
When your session tasks are complete, you MUST generate a `CHANGELOG.md` file detailing:
- **Files Added/Modified/Deleted**
- **Visual Changes:** (What new PyDeck layers or styling changes were added?)
- **API Impact:** (Did you change the arguments required for `build_map()`?)
