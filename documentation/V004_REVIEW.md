# V004 — Master Factory Scene Refinement Review (Targeted Corrections)

**Blender File:** `blender/master/DICV_M3_Master_Factory_v4.blend`  
**Build Script:** `scripts/build_v004_master_factory.py`  
**Camera Comparison:** `renders/v004/V004_Camera_Comparison_Sheet.png`  
**Master Views:** `renders/v004/master_views/` (8 views + `V004_Master_Views_Contact_Sheet.png`)  
**Hazard Close-Ups:** `renders/v004/hazard_closeups/` (`H01_Closeup.png`–`H12_Closeup.png` + `V004_Hazard_Closeups_Contact_Sheet.png`)  
**Approval Status:** **Pending Visual Review** (not yet approved; no detailed materials or final image generation started)

---

## 1. Camera Comparison & Selection

Three learner-facing camera angles were rendered and compared in `V004_Camera_Comparison_Sheet.png`:
- **`CAM_01_Existing_35mm`** (`(-13.5, -9.2, 5.8)`): Straight-on front view; central blue pillar sits close to `Truck_02_Cab` edge and leaves more empty upper wall space.
- **`CAM_02_Elevated_Left3Q` (Selected Primary)** (`(-21.0, -8.5, 7.2)`, `34 mm`): Elevated left three-quarter view. Resolves the central pillar obstruction cleanly between `H02` and `H07`, frames the complete `H04` forklift (body, counterweight, driver, mast, forks, pallet) crossing the green walkway, reduces empty upper wall space, and keeps all 12 hazards clearly separated.
- **`CAM_03_Elevated_Right3Q`** (`(-6.0, -8.5, 7.2)`, `34 mm`): Elevated right three-quarter view; places `H04` forklift further away on the far left and shifts `Truck_02` cab closer to the central pillar line.

---

## 2. Targeted Corrections Applied

1. **H07 (Truck 02 Fall Risk):** Removed worker from cabin roof; repositioned `H07_Worker` actively climbing the camera-facing side of `Truck_02_Cab` (`cab_climbing_no3pt`: one foot on step, one foot lifted off step, one hand on grab rail, other arm unsupported).
2. **H02 (Drilling Noise):** Repositioned `H02_Worker` to a 3/4 view (`42°`) with visible drill body, drill bit, metallic workpiece bracket, both hands, exposed ears (`show_ears=True`), and acoustic rings.
3. **H04 (Forklift Crossing Walkway):** Shifted to `(-19.0, 4.2)` with counterweight, driver, mast, two steel forks, and pallet; fully visible crossing the green pedestrian walkway.
4. **Central Pillar:** Preserved in place; `CAM_02_Elevated_Left3Q` and local `H02`/`H07` positioning eliminate pillar occlusion of Truck 02 hazards.
5. **Foreground Storage:** Replaced the tall blue storage rack (`1.65 m`) with a compact `0.80 m` open-leg component trolley (`EQ_Compact_Trolley_*`) and a single low tray, clearing the sightline to `Truck_02`.
6. **H11 (Sharp-Edge Handling):** Retained camera-facing 3/4 worker (`-10.90, 6.42`, `yaw=-12°`); refined bare-hand grip onto a thin, sharp-edged L-plate (`H11_Sharp_Plate_Base` + `H11_Sharp_Plate_Flange`) above the `0.80 m` trolley.
7. **H01 (Workplace Harassment):** Added facial direction indicators (`_Nose`), forward-leaning pointing aggressor (`H01_Worker_A`) vs. recoiling defensive worker (`H01_Worker_B`) with raised palms and clipboard.
8. **H06 (Suspended Axle):** Replaced simple cylinder with recognizable axle assembly (central differential sphere `H06_Axle_Diff`, axle tube, left/right hub flanges, and two angled red V-slings from `H06_Crane_Hook`).
9. **5-Truck Configuration Preserved:** `Truck_01` (bare chassis), `Truck_02` (cabin installed), `Truck_03` (axles/suspension, no cabin), `Truck_04` (engine/wheels, no cabin), `Truck_05` (cabin installed + final deck).
