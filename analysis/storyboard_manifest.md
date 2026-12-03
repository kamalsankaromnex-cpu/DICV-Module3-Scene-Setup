# DICV Module 3 — Reference Inventory & Storyboard Manifest

## 1. Missing References (Reported Before Proceeding)
- **PowerPoint (`.pptx`) files:** Missing (not present in `DICV-Module3-Scene-Setup` remote repo or local workspace).
- **PDF Storyboard & Speaker Notes:** Missing (not present in `DICV-Module3-Scene-Setup` remote repo or local workspace).
- **Impact:** Slide-by-slide instructional script, exact slide titles, and animation cues cannot be extracted until `.pptx`/`.pdf` files are added to `references/storyboard/`. Per project rules, **no missing instructional content has been fabricated**.

## 2. Verified Visual References (Inventoried in `references/`)
- **Environments (`references/environments/`):**
  - `ref_zone_schematic.png` — 2D zone schematic (Truck Assembly/HIRA, Hydraulic Press/LOTO/MSRA, Main Pedestrian Walkway, Character Discussion, Permit Activities).
  - `ref_factory_entrance.jpg` — Factory entrance doorway framing, white crosswalk, Meister, Aura, and Torq (wheelchair).
  - `ref_zoneA_hira_concept.jpg`, `ref_zoneA_hira_clean.jpg` — Zone A HIRA hazard callouts & clean variant.
  - `ref_dicv_assembly_01.jpg`..`04.jpg`, `ref_dicv_chassis_hoist.jpg` — Real DICV/BharatBenz continuous truck assembly line, twin crane pillars, overhead tool rails, blue air hoses, orange/yellow/white cabs, axle stands.
- **Equipment (`references/equipment/`):**
  - `ref_press_anatomy.png` — Hydraulic ram, fixed guard, interlock, light curtain, two-hand control, E-stop.
  - `ref_press_zoneB_concept.jpg` — Press with Aura and 4 control hotspots.
  - `ref_1200t_press.jpg` — 1200T hydraulic forging press (white frame, yellow crown, upper grid guard, side HMI, ladder).
  - `ref_dicv_axle_stands.jpg` — Axle assembly stands and floor striping.
- **Characters (`references/characters/`):**
  - `ref_meister_human.jpg` — Meister (human safety engineer, white Daimler Truck hard hat, glasses, beard, charcoal/yellow/silver jumpsuit).
  - `ref_torq_fox.jpg` — Torq (blue-and-white fox, orange inner ears, amber eyes, charcoal/yellow jumpsuit).
  - `ref_aura_drone.jpg` — Aura (hovering spherical white drone, orange top rotor, black circular visor, cyan happy eyes & dual bottom thrusters).

## 3. Provisional Scenario Manifest (From Verified Visual References Only)
| Scenario / Reusable View | Environment | Characters | Key Equipment & Props | Safety / Hazard States | Reusable Collections |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Factory Overview & Entry** | Master 80×50×12m Factory | Meister, Torq, Aura | Pedestrian & Vehicle entrances, 6m logistics route, 2.4m green walkways | Normal baseline | `Factory structure`, `Logistics`, `Pedestrian infrastructure`, `Characters` |
| **Truck Assembly / HIRA** | Master Factory (North Bay) | Workers (with/without PPE) | Continuous assembly line, 5T/10T overhead crane, forklift, welding bay, racks, electrical panel, tool & chemical trolleys | Normal vs. Unsafe (forklift on walkway, welding sparks near packaging, worker under suspended load, 3-pt contact cab descent, hot component, drilling noise, awkward lifting, exposed wiring, sharp edges w/o PPE, open unlabeled chem container, overflowing bin) | `Truck assembly`, `Overhead crane`, `Logistics`, `Supporting workstations`, `Hazard objects`, `Corrected safety conditions` |
| **Pressing Machine & Machine Safety** | Master Factory (South-East) | Aura, Operator | 1200T Pressing Machine + adjacent Chemical Trolley (with clearance) | Fixed guard, interlock, light curtain, two-hand control, E-stop, LOTO, MSRA | `Pressing machine`, `Chemical handling`, `LOTO`, `MSRA` |
| **Permit-to-Work Scenarios** | Master Factory (South-East) | Meister, Torq, Workers | Hot Work, Lifting, Working at Height bays | Permit boards, screens, A-frame hoist, scaffold | `Permit-to-work`, `Characters` |
| **Character Briefings** | Master Factory (Discussion / Entry) | Meister, Torq, Aura | Briefing zone / walkway | Normal | `Characters`, `Cameras` |
