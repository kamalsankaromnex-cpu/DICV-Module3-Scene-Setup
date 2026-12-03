# DICV Module 3 — Storyboard Scene Requirements (`3. Module 3.pptx`)

Extracted from `3. Module 3.pptx` (32 slides, including slide text, speaker notes, developer notes, and embedded image references). `3. Module 3.pdf` used as supplementary reference.

## 1. Storyboard Discrepancies & Missing Information (Flagged — Not Silently Resolved)
1. **Hazard Count & List Discrepancy (Slides 5–7):**
   - **Slide 5** developer notes & **Slide 7** audio refer to **12 hazards** (3 spotted by Torq + 9 additional, plus 5 visual revision notes: 3-point contact cab descent, unlabeled open chemical container, tied-up hair, sharp edges without PPE, worker below suspended load, and forklift crossing walkway).
   - **Slide 6** answer key lists **10 hotspots** (`Suspended axle assembly`, `Exposed wiring`, `Open chemical container`, `Awkward posture`, `Contaminated coolant tray`, `Hot component`, `Noisy impact wrench`, `Forklift crossing walkway`, `Oil spill`, `Welding sparks near packaging`) — introducing `Contaminated coolant tray` and `Oil spill` not in the 12-item list, while omitting `Workplace conflict`, `Overflowing waste bin`, `Sharp-edged components`, and `3-point contact`.
   - **Slide 7** audio says *"Here are all 12 hazards"*, while Slide 7 developer notes say *"Highlight all ten correct hazard locations using magenta outlines"*.
   - **Action:** Confirm final 10 vs. 12 hotspot list before implementing interactive UI logic. All 12 agreed hazards (plus optional coolant/oil markers) are supported in the 3D scene.
2. **Torq Mobility Continuity (Slide 2 vs. Slide 19 vs. Entrance Ref):**
   - Slide 2 developer notes specify *"Retain Torq's head bandage and left-leg brace for story continuity"*; `ref_factory_entrance.jpg` shows Torq in a wheelchair; Slide 19 references his bandage. Confirm whether Torq uses a left-leg brace (standing) or wheelchair in shopfloor scenes.
3. **Permit-to-Work Scope (Slides 29–30 vs. Zone Schematic):**
   - Earlier 2D schematic showed 3 permit bays (`Hot Work`, `Lifting`, `Height`), whereas Slides 29–30 require **5 permit types**: `Hot Work`, `Work at Height (>2 m)`, `Confined Space Entry (pits/ducts/sumps)`, `Excavation (>1 ft)`, and `Lifting Permit`.

## 2. Slide-Wise Scene Requirement Manifest (Slides 1–32)

| Slide | Title / Topic | Environment / State | Characters & Actions | Equipment, Props & Hazards | Camera & Continuity |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Block 3 Journey Map | UI Journey Map (shopfloor BG) | Meister, Torq, Aura (established positions) | 6-block roadmap, 10 HIRA topics | 2D UI overlay |
| **2** | Scenario 1: Entry / Revised Workstation | Master Factory (Zone A) | Meister (welcoming), Torq (confident, head bandage + leg brace), Aura (gesturing) | Revised assembly workstation | Wide workstation / entry |
| **3** | Quiz 1: Pre-Start Checks | Master Factory (Zone A) | Meister, Aura, Torq (thinking bubble) | UI multi-select quiz | Same workstation BG |
| **4** | Content 1: What is HIRA? | UI / Shopfloor BG | Aura only | 4 HIRA steps UI | Clean BG |
| **5** | A Closer Look at Our Workstation | Zone A Truck Chassis Assembly (Unsafe) | Meister, Torq, Aura | All **12 hazards** visible; callouts on 3 (Conflict, Drilling noise, Hot component) | **Exact same camera** for Slides 5, 6, 7 |
| **6** | Can You Spot the Hazards? (Activity) | Zone A Truck Chassis Assembly (Unsafe, Clean BG) | Aura only (left UI) | 10 clickable hotspots (see discrepancy #1) | **Exact same camera as Slide 5** |
| **7** | Can You Spot the Hazards? (Reveal) | Zone A Truck Chassis Assembly (Unsafe) | Aura only (left UI) | Magenta outlines + labels revealed sequentially | **Exact same camera as Slides 5 & 6** |
| **8** | Hazard Classification (Drag-Drop) | UI Activity | Aura | 10 observations → 10 hazard types | 2D UI |
| **9** | A Closer Look at Hazard Types | UI Content Reveal | Aura (bottom-left) | 14 hazard types + workplace thumbnails | 2D UI + asset thumbnails |
| **10** | Subslide 3.1: From Hazards to Risks | Zone A Truck Assembly | Meister, Torq, Aura | Same truck assembly workstation | Same Zone A BG |
| **11–13** | Build HIRA Process & Outcomes | UI + Shopfloor BG | Aura, Torq | 5 HIRA steps, 4 outcomes | 2D UI |
| **14–16** | Proposed Solutions & Hierarchy of Controls | Zone A Welding / UI | Meister, Torq, Aura | Welding enclosure + ventilation example | Welding bay reference |
| **17** | Hydraulic Press Controls (Hotspots) | Zone B Press (inside Zone A) | Aura alone | Press + 4 hotspots (Fixed guard, Interlock, Light curtain, Two-hand control) | Press 3/4 view |
| **18** | Engineering Controls in Action | Zone B Press (Normal) | Meister, Torq, Aura | Same press + 4 control labels | **Same press view as Slide 17** |
| **19** | Machine Jam / Stoppage | Zone B Press (Stopped / Jam alert) | Meister, Torq (eager), Aura (cautioning) | Same press, jam visual alert | Same press environment |
| **20–21** | Machine Safety Quiz & Content | UI + Machine Safety panels | Meister, Torq, Aura | 4 safety scenarios & panels | 2D UI + press close-ups |
| **22** | Stopped Machine / Stored Energy | Zone B Press (Stopped) | Torq, Meister, Aura | Stationary hydraulic press | Same press view |
| **23–24** | Ready to Restart & LOTO | UI + LOTO | Aura alone | 4 energy types, 5 LOTO steps | LOTO disconnect close-up |
| **25** | MSRA: Same Workstation, Different Job | Zone B Press + **Blue Dashed Extension** | Meister (holding drawing), Torq, Aura | **Proposed enclosure extension (blue dashed/wireframe, NOT started)** | Press 3/4 + extension |
| **26–27** | HIRA vs MSRA & Understanding MSRA | UI Activity & Content | Aura alone | 6 activity cards, 4 MSRA steps | 2D UI |
| **28** | MSRA Ready → Need Permit to Work | Zone B Press + **Blue Dashed Extension** | Meister (holding MSRA doc), Torq, Aura | Same press & proposed extension (work NOT started) | **Same press view as Slide 25** |
| **29–30** | Which Permit Do We Need? & PTW Systems | PTW Scenarios / UI | Aura alone | 5 permit types: Hot Work, Height (>2m), Confined Space, Excavation (>1ft), Lifting | PTW close-ups / thumbnails |
| **31** | Ready for Authorised Work! | Master Shopfloor BG | Meister (left, thumbs-up), Aura (center), Torq (right) | Key Takeaway banner | Character conversation view |
| **32** | Block 3 Complete | UI Journey Map | Meister, Torq, Aura | 3rd Reward Star | 2D UI overlay |

## 3. Environment Reuse Summary
- **Single Master Factory** supports **all 3D slides** (Slides 2, 5–7, 10, 14, 17–19, 22, 25, 28, 29–31) via modular collections (`HAZ_Unsafe_States`, `HAZ_Corrected_States`, `STATE_LOTO`, `STATE_MSRA`, `STATE_Permit`) and slide-specific cameras (`CAM_Slide_Views`) without duplicating the factory.
