# Module 3 — Truck Assembly Line: 12-Hazard Master Scene Plan (`V003`)

> **Scope:** Analysis and spatial planning only (no Blender scene modifications made yet). Treated `blender/master/DICV_M3_Master_Factory_v2.blend` (`80 × 50 × 12 m`) as the spatial source of truth and `3. Module 3.pptx` + `3. Module 3.pdf` as the content source of truth.

---

## 1. Existing V002 Environment Review
- **Retained Infrastructure:** `80 × 50 × 12 m` factory shell, blue structural pillars, white roof trusses, `6.0 m` central logistics route (`Y: -3.0..+3.0`), dual `2.4 m` green walkways (`Y: +3.0..+5.4` North, `Y: -5.4..-3.0` South), continuous `72 m` truck assembly line (`Y = +14.5`, 5 truck units), and twin crane pillar rows (`Y = +10.5`, `Y = +18.5`).
- **Obstructions & Geometry Gaps Found in V002 (`10_Hazard_Workstation_Clean.png`):**
  1. **Solid `WS_Storage_Rack_01` (`-16.2, 7.8`, `2.2 m` tall) & `WS_Electrical_Cabinet` (`-13.2, 7.8`, `1.9 m` tall):** Block the lower truck chassis, `H03` hot component, and `H06` worker behind them.
  2. **Crane Pillar at `(-12.0, 10.5)`:** Sits directly in the line of sight to `Truck_02_Cab` (`-10.8, 14.5`) and `H07` cab descent from `(-13.5, -2.8)`.
  3. **`H04` Forklift (`-21.5, 4.2`):** Cropped out on the far left of `10_Hazard_Workstation_Clean.png`.
  4. **`H06` Worker Below Load (`-14.0, 13.6`):** Hidden behind `Truck_02_Chassis` (`Y = 14.5`) from front-wide views.

## 2. Storyboard-to-Blender Comparison & Inconsistencies
- **Slides 5–7 Continuity:** Require the **exact same camera** for Slide 5 (Conversation: Meister, Torq, Aura), Slide 6 (Spot the Hazards), and Slide 7 (Answer Reveal).
- **Torq's 3 vs. Remaining 9:** Slide 5 explicitly requires Torq to spot `H01` (Workplace conflict), `H02` (Excessive drilling noise), and `H03` (Hot component) first, while `H04`–`H12` remain discoverable without premature callouts.
- **Flagged Storyboard Discrepancies (Not Silently Modified):**
  1. **12 Hazards vs. 10 Hotspots:** Slides 5 & 7 audio state **12 hazards**, while Slide 6 answer key lists **10 hotspots** and Slide 7 developer notes mention **10 magenta outlines**.
  2. **Oil Spill & Contaminated Coolant Tray:** Appear in Slide 6's 10-item answer key (and Slide 9 text) but are **not** in the original 12-hazard list (`H01`–`H12`).
  3. **PPTX vs. PDF:** `3. Module 3.pptx` has **32 slides** with full developer/speaker notes; `3. Module 3.pdf` has **33 pages** and omits developer notes on Pages 6–8.

---

## 3. Proposed 12-Hazard Spatial Placement Plan (Anchored to V002 Geometry)

| ID | Hazard | Location / Workstation | Blender (X, Y, Z) | Yaw | Equipment & Props | Employee Pose & PPE | Visibility & Obstruction Fix | Storyboard Ref |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **H01** | **Workplace conflict** *(Torq)* | Beside Truck 02 Cab front | `(-8.8, 12.2, 0.0)` | `15° / 195°` | Clipboard | 2 employees arguing, full PPE | Clear right-midground | Slide 5, 7 |
| **H02** | **Excessive drilling noise** *(Torq)* | Truck 02 Chassis side | `(-12.8, 12.9, 0.0)` | `90°` | Pneumatic/electric drill | Employee drilling chassis, full PPE | Offset `0.8 m` W of pillar `(-12, 10.5)` | Slide 5, 7, 8 |
| **H03** | **Hot component** *(Torq)* | Truck 02 Lower Chassis | `(-15.0, 13.4, 0.95)` | `0°` | Glowing orange exhaust pipe | None (equipment hazard) | Exposed by open-frame `WS_Storage_Rack_01` | Slide 5–8 |
| **H04** | **Forklift crossing walkway** | North Green Walkway (`Y=4.2`) | `(-20.2, 4.2, 0.0)` | `0°` | Yellow forklift + pallet of boxes | Seated driver, full PPE | Shifted `1.3 m` East into primary camera frame | Slide 5–8 |
| **H05** | **Welding sparks near packaging** | `WS_Welding` Bay | `(-19.5, 7.8, 0.0)` | `0°` | Red screen, table, sparks, 2 cardboard boxes | Welder standing, helmet/PPE | Clear left-midground | Slide 5–8, 14 |
| **H06** | **Suspended axle assembly** | Crane Bay (`Truck_01`–`02` gap) | `(-16.5, 13.2, 3.6)` | `0°` | Crane hook, purple slings, axle | **Employee standing directly below** at `(-16.5, 13.2, 0.0)` | Moved into open bay gap so worker is full-body visible | Slide 5–8 |
| **H07** | **Fall risk (3-pt contact)** | Truck 02 Cab Side Step | `(-10.2, 12.6, 0.45)` | `-75°` | Cab step + yellow grab rail | Employee stepping down facing away, hands off rail | Offset `1.8 m` E of pillar `(-12, 10.5)` | Slide 5, 8 |
| **H08** | **Overflowing waste bin** | East of Truck 02 Cab | `(-7.0, 12.5, 0.0)` | `0°` | Green bin + overflowing boxes/trash | None | Clear right-midground | Slide 5, 8 |
| **H09** | **Awkward lifting posture** | Beside `WS_Storage_Rack_01` | `(-15.0, 6.8, 0.0)` | `0°` | Cardboard box on floor | Employee bending awkwardly, **tied-up hair**, PPE | Clear left-foreground | Slide 5–8 |
| **H10** | **Exposed electrical wiring** | `WS_Electrical_Cabinet` floor | `(-12.0, 7.1, 0.06)` | `-18°` | Cabinet (`-13.6, 7.4`), damaged red/black cable + spark | None | Clear center-foreground | Slide 5–8 |
| **H11** | **Sharp-edged components** | `WS_Tool_Trolley` | `(-10.2, 7.4, 1.10)` | `25°` | Blue trolley + sharp metal brackets | Employee handling with **bare hands, no helmet/vest, tied-up hair** | Clear center-right foreground | Slide 5 |
| **H12** | **Open chemical container** | `WS_Chem_Trolley_ZoneA` | `(-7.2, 7.4, 1.32)` | `0°` | White container, **no label**, open mouth, cap off | None | Clear right-foreground | Slide 5–8 |

---

## 4. Annotated Layouts (Generated from Actual V002 Renders)
- **Annotated Top View:** [V003_TruckAssembly_TopView_Annotated.png](file:///d:/Development/Projects/DICV-Module3-Scene-Setup/layouts/master/V003_TruckAssembly_TopView_Annotated.png)
- **Annotated Isometric View:** [V003_TruckAssembly_Isometric_Annotated.png](file:///d:/Development/Projects/DICV-Module3-Scene-Setup/layouts/master/V003_TruckAssembly_Isometric_Annotated.png)

---

## 5. Hazard Visibility Matrix (Existing V002 Cameras vs. Proposed V003 Cameras)

| Hazard | `02_TopView` | `03_Isometric` | `06_AssemblyLine` | `10_Hazard_Clean` (V002) | Proposed `CAM_Hazard_Primary` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **H01** Conflict | Visible | Visible | Partial (pillar) | Visible | **Clear** |
| **H02** Drilling | Visible | Visible | Partial | Blocked by pillar | **Clear** |
| **H03** Hot Comp | Occluded | Visible | Visible | Blocked by solid rack | **Clear** (open rack) |
| **H04** Forklift | Visible | Visible | Off-screen | Cropped left | **Clear** |
| **H05** Welding | Visible | Visible | Visible | Visible | **Clear** |
| **H06** Susp. Axle + Man | Visible | Visible | Visible | Worker blocked by chassis | **Clear** |
| **H07** Cab 3-Pt | Visible | Visible | Partial | Blocked by pillar | **Clear** |
| **H08** Waste Bin | Visible | Visible | Visible | Visible | **Clear** |
| **H09** Awkward Lift | Visible | Visible | Partial | Visible | **Clear** |
| **H10** Exposed Wire | Visible | Visible | Partial | Visible | **Clear** |
| **H11** Sharp / No PPE | Visible | Visible | Partial | Visible | **Clear** |
| **H12** Open Chem | Visible | Visible | Partial | Visible | **Clear** |

### Proposed V003 Camera Suite (`HAZARD_CAMERAS`)
- `CAM_Hazard_Primary` (`(-13.5, -2.2, 4.8)` → `(-13.5, 10.5, 1.6)`, `22 mm`) — **locked for Slides 5, 6, 7**.
- Validation views: `CAM_TopView`, `CAM_RearWide`, `CAM_LeftView`, `CAM_RightView`, `CAM_Isometric`, `CAM_Walkway_EyeLevel`.
- 12 Individual Close-Ups: `CAM_H01_Closeup` through `CAM_H12_Closeup`.

---

## 6. Required Geometry Additions & V003 Modular Collections
- **Geometry Refinements:** Convert `WS_Storage_Rack_01` to open tubular posts/shelves (see-through), shift `WS_Electrical_Cabinet` slightly (`-13.6, 7.4`, `1.65 m` tall), add cab step + yellow grab rail on `Truck_02_Cab`, and place `H06` axle/worker in the open bay gap `(-16.5, 13.2)`.
- **Modular Collections (Preserving V001 & V002):**
  - `HAZARDS_H01_H12` (sub-grouped/named `H01_*`..`H12_*`)
  - `HAZARD_WORKERS`
  - `HAZARD_EQUIPMENT`
  - `HAZARD_PROPS`
  - `HAZARD_CAMERAS`
- **Approval Gate:** Awaiting explicit user approval of this placement plan before building the V003 Truck Assembly 12-Hazard `.blend` and rendering clean/annotated multi-angle + close-up views.
