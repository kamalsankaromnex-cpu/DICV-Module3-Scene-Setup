# V003 — Truck Assembly Hazard Visibility Matrix

**Scene File:** `blender/scenes/DICV_M3_V003_TruckAssembly_Hazards.blend`  
**Primary Camera:** `35 mm` (`10_Primary_Clean.png` / `10_Primary_Annotated.png`)  
**Validation Renders:** `renders/previews/v003_hazards/`

---

## 1. Camera Focal Length Comparison

| Focal Length | Render File | Forklift (`H04`) Framing | Foreground (`H05`–`H12`) | Background (`H01`–`H03`, `H06`–`H08`) | Verdict |
|---|---|---|---|---|---|
| **22 mm** | `CAM_Test_22mm.png` | Mast & driver partially cropped at far left edge | Clear | Clear | Rejected (left-edge crop) |
| **28 mm** | `CAM_Test_28mm.png` | Forks, pallet, and most of driver visible; slight left-edge clip on driver | Clear | Clear | Backup |
| **35 mm** | `CAM_Test_35mm.png` | Full forklift body, driver, mast, forks, and pallet inside frame | Clear | Clear, minimal distortion | **Selected Primary** (`10_Primary_Clean.png`) |

---

## 2. 12-Hazard Visibility & Spatial Verification (`H01`–`H12`)

| ID | Hazard Description | Primary View (`35 mm`) | Top Ortho (`01_Ortho_Top`) | Close-Up (`CAM_Hxx_Closeup`) | Spatial & Pose Verification |
|---|---|---|---|---|---|
| **H01** | **Workplace conflict** (2 workers arguing near assembly line) | **Visible** (right-center background) | **Visible** | **Clear** (`CAM_H01_Closeup.png`) | Both workers face each other in confrontational leaning posture with raised arms; distinct from casual conversation. |
| **H02** | **Excessive drilling noise** (noise rings around driller) | **Visible** (center background) | **Visible** | **Clear** (`CAM_H02_Closeup.png`) | Worker at `Truck_02` chassis side with concentric yellow/red acoustic indicator rings clearly readable. |
| **H03** | **Hot exhaust component** (realistic hot pipe, no exaggerated glow) | **Visible** (center-left background) | **Visible** | **Clear** (`CAM_H03_Closeup.png`) | Realistic warm-orange exhaust pipe along chassis side with three subtle rising heat-shimmer indicator bars. |
| **H04** | **Forklift crossing pedestrian walkway** | **Visible** (far left foreground) | **Visible** | **Clear** (`CAM_H04_Closeup.png`) | Forklift rotated 90° (`X=-20.2, Y=4.2`) to cross the North Green Walkway perpendicularly toward the assembly zone. |
| **H05** | **Welding sparks near combustible packaging** | **Visible** (left foreground) | **Visible** | **Clear** (`CAM_H05_Closeup.png`) | Red welding booth screen, workbench with weld spark cube, and adjacent cardboard boxes all visible together. |
| **H06** | **Worker standing directly below suspended load** | **Visible** (center-left) | **Visible** | **Clear** (`CAM_H06_Closeup.png`) | Crane bridge & hoist shifted to `X=-16.5`; suspended purple axle and worker below are vertically aligned and unobstructed. |
| **H07** | **Unsafe cab descent** (failure to maintain 3-point contact) | **Visible** (center-right) | **Visible** | **Clear** (`CAM_H07_Closeup.png`) | Worker on `Truck_02` orange cab step with one hand off the grab rail and one foot stepping off into mid-air. |
| **H08** | **Overflowing waste bin** | **Visible** (right background) | **Visible** | **Clear** (`CAM_H08_Closeup.png`) | Green waste bin overflowing with tilted cartons/debris plus spilled carton on the floor beside it. |
| **H09** | **Incorrect manual lifting posture** | **Visible** (center foreground) | **Visible** | **Clear** (`CAM_H09_Closeup.png`) | Worker bending forward from the waist (straight legs) to lift a floor box in front of the open-frame rack. |
| **H10** | **Exposed electrical cable / wiring** | **Visible** (center foreground) | **Visible** | **Clear** (`CAM_H10_Closeup.png`) | Grey power cable with exposed red tip running across the floor from `EQ_Electrical_Cabinet` without exaggerated sparks. |
| **H11** | **Handling sharp-edged sheet metal without gloves** | **Visible** (center-right foreground) | **Visible** | **Clear** (`CAM_H11_Closeup.png`) | Worker with safety glasses & hard hat but bare hands contacting angled sharp metal sheets on workbench. |
| **H12** | **Unlabeled open chemical container** | **Visible** (right foreground) | **Visible** | **Clear** (`CAM_H12_Closeup.png`) | Blank white chemical container with open top bung and detached red cap resting beside it on the workbench. |

---

## 3. Notes & Discrepancies Preserved

- **Storyboard Discrepancy Preserved:** Slides 5–7 reference 12 hazards in the Truck Assembly area alongside a 10-hotspot callout structure; all 12 approved hazards (`H01`–`H12`) are implemented and verified without silently dropping any item or adding unapproved hazards (`Oil spill`, `Contaminated coolant`).
- **Greybox Scope:** No Meister, Torq, or Aura characters, detailed modelling, or final materials have been added yet (pending approval checkpoint).
