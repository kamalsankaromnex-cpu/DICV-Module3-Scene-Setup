# DICV Module 3 — Master Factory Layout Review (`v001`)

## 1. Master Factory Dimensions (Provisional Specifications)
- **Length (X):** `80.0 m` (`-40.0` to `+40.0`)
- **Width (Y):** `50.0 m` (`-25.0` to `+25.0`)
- **Ceiling Height (Z):** `12.0 m`
- **Central Logistics Vehicle Route:** `6.0 m` wide (`Y = -3.0` to `+3.0`, full `80 m` West→East + `6 m` exterior apron)
- **Green Pedestrian Walkways:** `2.4 m` wide on both sides of the logistics route (`Y = +3.0..+5.4` North, `Y = -5.4..-3.0` South) + `2.4 m` North-South cross-walkways at `X = -38.0` and `X = +20.0`
- **Separate Entrances (West Wall, `X = -40.15`):**
  - Vehicle Entrance: `6.0 m × 5.2 m` (`Y = -3.0..+3.0`)
  - Pedestrian Entrance: `2.4 m × 3.8 m` (`Y = -5.4..-3.0`) with exterior zebra crosswalk

## 2. Equipment & Zone Placement
- **Continuous Truck Assembly Line (`Truck assembly`):** `72.0 m × 3.0 m` track at `Y = +14.5` (`X = -36..+36`) with 5 truck blockouts (`X = -28, -14, 0, +14, +28`).
- **Overhead Crane (`Overhead crane`):** Two parallel rows of `9.5 m` blue crane pillars (`Y = +10.5` and `Y = +18.5`, every `12 m`), yellow runway beams, bridge girder, hoist, and suspended load (`X = -6.0, Y = +14.5`).
- **Supporting Workstations (`Supporting workstations`):** Welding bay (`-26.0, 7.8`), storage racks (`-14.0, 7.8` and `10.0, 7.8`), workbench (`-4.0, 7.8`), electrical panel (`1.0, 7.8`), tool trolley (`26.0, 7.8`).
- **Chemical Trolley (`Chemical handling`):** `X = +4.5, Y = -14.0` — immediately beside the Pressing Machine with `3.5 m` clear floor separation.
- **Pressing Machine (`Pressing machine`, `LOTO`, `MSRA`):** `X = +11.5, Y = -14.0` facing North (`+Y`), integrated within the main factory with adjacent LOTO disconnect (`X = +8.9, Y = -14.0`) and MSRA zone (`X = +15.8..+18.8`).
- **Permit-to-Work (`Permit-to-work`):** Hot Work (`24.5, -14.0`), Lifting (`30.0, -14.0`), Working at Height (`35.5, -14.0`).
- **Characters (`Characters`):** Meister (`-20.0, -11.0`), Torq (`-17.5, -11.0`), Aura (`-15.0, -11.0, Z = 1.15`) placeholders.

## 3. Contact Sheet & Previews (`renders/previews/v001/`)
![Contact Sheet v001](../renders/previews/v001/contact_sheet_v001.png)

- Annotated Top View: [01_Master_Top_View_Annotated.png](../layouts/master/01_Master_Top_View_Annotated.png)
- Individual 1920 × 1080 Previews:
  - `01_Master_Top_View.png` | `02_Master_Isometric_View.png` | `03_Factory_Entrance.png`
  - `04_Truck_Assembly_Line.png` | `05_Central_Logistics_Route.png` | `06_Pedestrian_Walkways.png`
  - `07_Overhead_Crane.png` | `08_Pressing_Machine_Area.png` | `09_Chemical_Trolley_Area.png`
  - `10_Hazard_Placement.png` | `11_Character_Placement.png` | `12_Factory_Overview.png`

## 4. Camera Placement (`Cameras` Collection)
| Camera | Location (X, Y, Z) | Target (X, Y, Z) | Lens / Scale |
| :--- | :--- | :--- | :--- |
| `01_Master_Top_View` | `(0.0, 0.0, 55.0)` | Down (`-Z`) | Ortho `96.0` |
| `02_Master_Isometric_View` | `(-48.0, -44.0, 34.0)` | `(0.0, 0.0, 1.5)` | `26 mm` |
| `03_Factory_Entrance` | `(-46.5, -2.0, 2.2)` | `(-15.0, -1.0, 1.8)` | `22 mm` |
| `04_Truck_Assembly_Line` | `(-35.0, 8.5, 3.6)` | `(10.0, 14.5, 2.0)` | `24 mm` |
| `05_Central_Logistics_Route` | `(-36.0, 0.0, 2.6)` | `(20.0, 0.0, 1.5)` | `24 mm` |
| `06_Pedestrian_Walkways` | `(-36.0, -4.2, 2.2)` | `(20.0, -4.2, 1.4)` | `24 mm` |
| `07_Overhead_Crane` | `(-24.0, 5.5, 6.5)` | `(-4.0, 14.5, 7.5)` | `24 mm` |
| `08_Pressing_Machine_Area` | `(6.5, -4.0, 2.8)` | `(11.5, -14.0, 2.6)` | `26 mm` |
| `09_Chemical_Trolley_Area` | `(1.5, -6.5, 2.2)` | `(6.5, -14.0, 1.4)` | `26 mm` |
| `10_Hazard_Placement` | `(-18.0, -6.0, 5.5)` | `(-6.0, 8.0, 1.5)` | `22 mm` |
| `11_Character_Placement` | `(-17.5, -18.5, 2.0)` | `(-17.5, -11.0, 1.2)` | `30 mm` |
| `12_Factory_Overview` | `(46.0, -38.0, 28.0)` | `(-2.0, 0.0, 1.5)` | `24 mm` |

## 5. Completed Work, Known Issues & Pending Improvements
- **Completed:** Repository structure, Git LFS config, 16 visual references inventoried, 80×50×12 m procedural Blender blockout with all 16 collections, 12 mandatory 1920×1080 renders, contact sheet, and annotated top view.
- **Known Issues / Missing Inputs:** PowerPoint (`.pptx`) and PDF storyboard/speaker notes are not yet in `references/storyboard/`; `v001` uses low-poly blockout placeholders for machinery, hazards, and characters pending Phase 4 layout approval.
- **Pending (After Phase 4 Approval):** Phase 5 detailed modeling (BharatBenz cabs/chassis, 1200T press mesh guards/flywheel/HMI, flow racks, air hoses), Phase 6 detailed HIRA hazards & official Meister/Torq/Aura models, and Phase 7 modular scenario states.
