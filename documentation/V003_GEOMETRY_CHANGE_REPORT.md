# V003 — Geometry & Scene Change Report (`V002` → `V003`)

**Source Master:** `blender/master/DICV_M3_Master_Factory_v2.blend` (unchanged)  
**Target V003 Scene:** `blender/scenes/DICV_M3_V003_TruckAssembly_Hazards.blend`  
**Build Script:** `scripts/build_v003_truck_hazards.py`

---

## 1. Preserved V002 Master Infrastructure

The following V002 master factory elements were preserved intact without modification:
- `80 × 50 × 12 m` factory shell (`Wall_North`, `Wall_East`, `Wall_West_*`, `Floor_Slab_80x50`, roof trusses & beams).
- All 5 truck assembly units (`Truck_01`–`Truck_05`) and assembly track borders.
- Structural columns and crane runway pillars.
- North Green Pedestrian Walkway (`Walkway_North_240cm`), crosswalks, and logistics road markings.
- V001 and V002 `.blend` files and V001/V002 render directories were **not** modified or overwritten.

---

## 2. Targeted V002 → V003 Adjustments (Visibility & Alignment Fixes)

| Object / Area | V002 State | V003 Change | Reason |
|---|---|---|---|
| `WS_Storage_Rack_01` | Solid closed-back box rack at `(-16.2, 7.8)` blocking chassis hazards | Hidden (`hide_render = True`, `hide_viewport = True`); replaced by modular open-frame tubular rack `EQ_OpenRack_*` in `HAZARD_EQUIPMENT` | Allows unobstructed sightline through the rack to `H03` (hot pipe) and `H06` (suspended load worker). |
| `WS_Electrical_Cabinet` | Tall solid cabinet at `(-13.2, 7.8)` partially occluding `H02` driller | Hidden; replaced by lower `EQ_Electrical_Cabinet` (`1.55 m` tall) at `(-13.6, 7.4)` in `HAZARD_EQUIPMENT` | Keeps `H02` driller and `H10` floor cable clearly visible from the primary camera. |
| `Crane_Bridge_Girder` & `Crane_Hoist_Trolley` | Positioned near `Truck_02` cab/pillar overlap | Shifted along runway rail to `X = -16.5` (clear bay above `Truck_02` mid-chassis) | Ensures `H06_Suspended_Axle` and `H06_Worker` (`-16.5, 13.2`) are vertically aligned and free of pillar occlusion. |
| `H04_Forklift` | Cropped at `(-21.5, 4.2)` and oriented along walkway | Repositioned to `(-20.2, 4.2)` and rotated `90°` to cross the North Green Walkway perpendicularly | Matches storyboard requirement (`H04`: forklift crossing pedestrian walkway) and fits inside `35 mm` primary framing. |

---

## 3. Modular V003 Collections Created

All new greybox elements were organized into clean modular collections inside `DICV_M3_V003_TruckAssembly_Hazards.blend`:
- `HAZARDS_H01_H12` — Hazard-specific props and visual indicators (`H01`–`H12`).
- `HAZARD_WORKERS` — Greybox worker placeholders with distinct hazard poses (argument lean, cab descent, waist-bend lifting, bare-hand contact).
- `HAZARD_EQUIPMENT` — Open-frame tubular rack (`EQ_OpenRack_*`), `EQ_Electrical_Cabinet`, welding table/screen, workbenches, forklift.
- `HAZARD_PROPS` — Cardboard boxes, sharp metal sheets, chemical container & cap, overflow bin debris, exposed cable.
- `HAZARD_CAMERAS` — `CAM_Test_22mm`, `CAM_Test_28mm`, `CAM_Test_35mm`, `01_Ortho_Top`–`05_Ortho_Right`, `06_Iso_FrontLeft`–`09_Iso_RearRight`, `11_Walkway_EyeLevel`, and `CAM_H01_Closeup`–`CAM_H12_Closeup`.
