# DICV Module 3 — Master Factory Review (`v002`)

**Master Blend:** `blender/master/DICV_M3_Master_Factory_v2.blend` | **Script:** `scripts/build_master_factory_v2.py`  
**Provisional Dimensions:** `80.0 m × 50.0 m × 12.0 m` | `6.0 m` Central Logistics Route | `2.4 m` Dual Green Walkways

## 1. Contact Sheet (`v002`)
![Contact Sheet v002](../renders/previews/v002/contact_sheet_v002.png)

## 2. Key Views & Storyboard Alignment
### Master Layout & Infrastructure (Slides 1–4, 31)
![Annotated Top View](../renders/previews/v002/01_Master_Top_View_Annotated.png)
![Master Isometric](../renders/previews/v002/03_Master_Isometric.png)
![Factory Entrance](../renders/previews/v002/04_Factory_Entrance.png)

### Zone A — Continuous Truck Assembly & HIRA Workstation (Slides 5–7, 10)
![Hazard Workstation Clean](../renders/previews/v002/10_Hazard_Workstation_Clean.png)
![Hazard Workstation Annotated](../renders/previews/v002/11_Hazard_Workstation_Annotated.png)

### Zone B (Inside Zone A) — Hydraulic Press, LOTO & MSRA (Slides 17–28)
![Chemical Trolley and Press](../renders/previews/v002/12_Chemical_Trolley_and_Press.png)
![Hydraulic Press Front](../renders/previews/v002/13_Hydraulic_Press_Front.png)
![MSRA Proposed Extension](../renders/previews/v002/16_MSRA_Proposed_Extension.png)

### Characters (`CHAR_Meister`, `CHAR_Torq`, `CHAR_Aura`)
![Character Placement](../renders/previews/v002/17_Character_Placement.png)

## 3. Corrections Applied in `v002`
- Standardized all **20 modular collections** (`ENV_*`, `EQ_*`, `HAZ_*`, `STATE_*`, `CHAR_*`, `CAM_Slide_Views`, `LIGHT_Factory`).
- Staged **all 12 revised HIRA hazards** naturally in Zone A with shared locked camera for Slides 5–7.
- Separated every Hydraulic Press safety component (`Fixed Guard`, `Interlocked Door/Switch`, `Light Curtain`, `Two-Hand Pedestal`, `E-Stop`, `Electrical Cabinet`) and added the **3D blue dashed MSRA proposed extension**.
- Expanded `STATE_Permit` to all **5 Permit-to-Work types** (Hot Work, Height >2 m, Confined Space, Excavation >1 ft, Lifting).

## 4. Unresolved Issues (Flagged for Confirmation)
- **Slides 5–7 Hazard Count:** Slide 6 lists 10 hotspots (including `Contaminated coolant tray` & `Oil spill`) while Slides 5 & 7 reference 12 hazards.
- **Torq Continuity:** Slide 2 notes specify head bandage + left-leg brace vs. wheelchair in entrance reference.
- **Status:** **Awaiting Phase 4 user/ChatGPT review and approval** before Phase 5 detailed modeling.
