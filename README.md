# OPERATION: PHANTOM

**OPERATION: PHANTOM** is a third-person 3D detective and espionage investigation game built in Python with the **Ursina Engine (Panda3D)**. Developed as an HCI (Human–Computer Interaction) and Computer Graphics project, it blends interactive 3D exploration, real-time custom GLSL lighting, procedural environments, and multi-stage deductive puzzles across three connected missions.

You play as **Agent Wren** of the Sentinel Directorate's internal affairs unit. A classified encryption specification—codenamed **LANTERN**—has leaked from a defence contractor overnight. Every clue points back to a single operative codenamed **PHANTOM**. Search offices and secure archives, inspect physical evidence in 3D, interview witnesses, expose contradictions, connect leads on an evidence board, and follow the trail all the way to the top.

---

## Screenshots

| | |
|---|---|
| ![Main menu](docs/screenshots/01_menu.png) | ![Mission 1 – Veyra Systems](docs/screenshots/02_m1_office.png) |
| ![Witness Dialogue](docs/screenshots/03_dialogue.png) | ![3D Evidence Inspection](docs/screenshots/04_inspect.png) |
| ![Evidence Board](docs/screenshots/07_m2_board.png) | ![Final Deduction](docs/screenshots/10_m3_deduction.png) |

---

## Key Features

* **Three Connected Investigation Missions:** Explore three distinct 3D environments—Veyra Systems (14th Floor), the Sentinel Directorate Operations Wing, and Archive Nine—with progress and evidence carrying forward across the story.
* **3D Evidence Inspection:** Rotate, tilt, zoom, and flip (`F`) collected clues in a dedicated 3D viewer to uncover hidden details on the reverse side of documents and objects.
* **Branching Witness Interviews:** Question suspects and staff, log their claims as formal statements in your Case File, and revisit them as new facts emerge.
* **Escalating Deduction Mechanics:**
  * *Mission 1:* Present contradicting evidence directly against witness statements.
  * *Mission 2:* Pin **Motive**, **Means**, and **Opportunity** onto an interactive Evidence Board before making an accusation.
  * *Mission 3:* Cross-reference earlier evidence against archive records and assemble the final case at the deduction table.
* **Custom Computer Graphics Pipeline:** Features a custom GLSL shader (`agency_shader.py`) with multi-light Blinn-Phong shading, directional spotlights, fog, emissive surfaces, procedural meshes and jointed humanoid characters, and runtime-generated textures via NumPy and Pillow.
* **Atomic Save System & Settings:** Automatically saves progress to `saves/progress.json` using temporary-file swaps to prevent corrupted saves, along with configurable audio, camera sensitivity, shadows, and UI text scaling.

---

## Technologies Used

| Category | Technology | Role in the Project |
|---|---|---|
| **Language** | Python 3.10+ (tested on Python 3.14) | Core game logic, state management, mission data, and tooling |
| **3D Game Engine** | [Ursina Engine `8.3.0`](https://www.ursinaengine.org/) | Entity-component scene graph, 2D/3D UI layers, input handling, and audio |
| **Rendering Backend** | [Panda3D `1.10.16`](https://www.panda3d.org/) | OpenGL 3.2+ rendering pipeline, lighting, model loading, and scene flattening |
| **Shaders** | Custom GLSL (`game/world/agency_shader.py`) | Multi-light Blinn-Phong illumination, spotlights, distance fog, and emission |
| **Procedural Textures** | NumPy & Pillow (`PIL`) | On-the-fly generation of carpet, concrete, wood, monitors, documents, and skylines |
| **3D Models & Audio** | Kenney Furniture Kit & Interface Sounds (CC0), OpenGameArt Music (CC0) | Office props, UI sound effects (`.ogg`), and ambient soundtrack (`.mp3`) |
| **Typography** | Rajdhani & Share Tech Mono (SIL OFL 1.1) | Tactical agency UI styling |
| **Testing** | Python `unittest` + Custom Autoplay Driver | 25 unit tests for logic/saves/data integrity plus full end-to-end scripted playthroughs |

---

## Requirements & Setup

### Prerequisites
* **OS:** Windows 10/11, macOS, or Linux
* **Graphics:** GPU supporting **OpenGL 3.2** or higher
* **Python:** Python **3.10 or newer** (verified on Python 3.14 with Ursina 8.3.0 and Panda3D 1.10.16)

### Installation (Recommended: Virtual Environment)

```powershell
# 1. Clone the repository
git clone https://github.com/Talha11222/Operation-Phantom.git
cd Operation-Phantom

# 2. Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Install dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# 4. Launch the game
python main.py
```

> **Windows PowerShell tip:** If script execution is restricted on your system, you can skip activation and run commands directly via `.\.venv\Scripts\python.exe main.py`.

### Optional Launch Flags

| Flag | Effect |
|---|---|
| `--windowed` | Force windowed mode even if Settings have fullscreen enabled |
| `--size 1280x720` | Override window resolution (default `1600x900`) |
| `--fps` | Display the on-screen frame-rate counter |

Saves and settings are written automatically to `saves/progress.json` and `saves/settings.json` (excluded from Git). Choose **New Game** in the main menu or remove the `saves/` folder to start fresh.

---

## Controls

| Action | Keys |
|---|---|
| Move (camera-relative) | `W A S D` |
| Run | `Shift` |
| Orbit camera | Mouse (or Arrow keys) |
| Zoom camera | Mouse wheel |
| Interact (examine, search, talk, use) | `E` |
| Open Case File (evidence, statements, contradictions) | `Tab` |
| Toggle objectives HUD | `O` |
| Evidence Board (Mission 2) | `B` |
| Pause / Back | `Esc` |
| Help screen | `F1` |
| Dialogue: advance / pick choice | `Space`, `E`, `Enter`, Click, or `1`–`9` |
| 3D Inspector: rotate / tilt / zoom / flip | Drag or `A D` / `W S` / Wheel / `F` |
| 3D Inspector: collect / cross-reference | `E` / `R` |

Look at an interactive object or NPC to highlight it and display its `[E]` action prompt. Uncollected evidence emits a subtle amber glint.

---

## Project Structure

```text
operation-phantom/
├── main.py                  # Entry point: CLI flags, Ursina window setup, GameManager bootstrap
├── requirements.txt         # Python dependencies (ursina==8.3.0, numpy)
├── game/
│   ├── config.py            # Paths, colour palette, key bindings, camera/player tunables
│   ├── manager.py           # GameManager state machine, UI layer stack, mission loader, autosave
│   ├── save_system.py       # Atomic JSON save/load and settings validation
│   ├── core/                # Window-free game logic (state, dialogue, objectives, deduction, collision, player, camera)
│   ├── missions/            # Mission scripts & data: m1_leak.py, m2_mole.py, m3_phantom.py
│   ├── world/               # GLSL shader, lighting rig, procedural materials/meshes/characters, props, NPCs
│   │   └── levels/          # 3D level builders: office.py (M1), directorate.py (M2), archive.py (M3)
│   └── ui/                  # Theme, widgets, HUD, menus, dialogue, 3D inspector, case file, board, deduction views
├── assets/                  # Bundled CC0/OFL models, audio, and fonts (see assets/LICENSES.md)
├── tests/                   # Unit tests for core logic, save safety, and mission data integrity
├── tools/                   # Scripted autoplay runner (autoplay.py) and rendering spikes
├── docs/                    # Architecture walkthrough, testing checklist, and screenshots
└── PLAN.md                  # Pre-production design document
```

---

## How to Play Each Mission

The objective tracker in the top-left corner guides your next step and tracks progress counters (e.g., `2/5`).

### Mission 1: The Leak (*Veyra Systems, 14th Floor — 00:12*)
1. **Interview the night staff:** Speak with Dana Cole (sysadmin), Marcus Reed (project manager), and Priya Shah (engineer) to record their statements.
2. **Search the floor:** Collect the server-room access log, print queue log, camera-3 maintenance tag, sticky note, and shredded envelope. Press `F` while inspecting to check hidden reverse sides.
3. **Expose contradictions:** Open the Case File (`Tab`), pick a statement, click **Present**, and select the disproving evidence.
4. **Verify alibis & confront the culprit:** Clear innocent staff, gather the decisive physical evidence, confront the culprit, and report in from the lobby phone.

### Mission 2: The Mole (*Sentinel Directorate, Operations Wing — 08:10*)
1. **Question the three suspects:** Elena Voss, Tom Brandt, and Samuel Okafor.
2. **Search the operations wing:** Check desks, the bullpen printer, records office, field office, gym bag, and shredder tray.
3. **Build the case on the Evidence Board (`B`):** Pin a valid **Motive**, **Means**, and **Opportunity** to one suspect and click **Accuse**.
4. **Interrogate the mole & report:** Bring the document proving who gave the orders, then report to Director Hale at the secure terminal.

### Mission 3: Phantom Identity (*Archive Nine — 23:40*)
1. **Meet Deputy Director Calder** in the records vault and speak with the checkpoint archivist.
2. **Search Archive Nine:** Inspect the key registry console, evidence locker K, the Director's carrel, and facilities records.
3. **Cross-reference past evidence:** Use the review terminal (`R`) to re-examine clues from Missions 1 and 2 in light of archive findings.
4. **Final deduction & confrontation:** Answer *who* PHANTOM is, *how* LANTERN left Veyra, and *why* at the case table, then confront PHANTOM.

<details>
<summary><b>Full Walkthrough (Spoilers)</b></summary>

* **M1:** Present the *Server Room Access Log* against Reed ("I left at 23:15"), the *Camera 3 Maintenance Tag* against Dana (no ticket number), and the *Print Queue Log* against Priya ("I never printed anything"). The *Café Receipt* clears Reed and the *Vending Machine Record* clears Priya. Find the *Badge Encoder Cable* behind server rack 4, confront Dana, and report from the lobby phone.
* **M2:** Accuse **Brandt** with Motive = *Final Debt Notice*, Means = *Procurement Record*, Opportunity = *Vehicle Sign-out Log* (the access ledger or locker tag also work). Interrogate Brandt with the *Encrypted Courier Slip*.
* **M3:** Cross-reference the *Shredded Envelope* and the *Courier Slip*. Final deduction: **Hale** (*Authorisation Key Registry*); **Cloned badge, printed spec, Brandt, locker K, buyer** (*Locker K Contents*); **Hale sold LANTERN...** (*Wren's Assignment Memo*).
</details>

---

## Testing & Verification

Run the unit test suite (25 tests covering core state, collision, deduction, saves, and mission data integrity):

```powershell
python -m unittest discover tests -v
```

Run the scripted full-game autoplay verification (plays M1 → M2 → M3 → ending in the live engine and checks 59 assertions):

```powershell
python tools/autoplay.py full
```

Other autoplay profiles: `smoke`, `m1`, `m2`, `m3`, `flows`, `perf`. Set `PHANTOM_WINDOW=offscreen` to run headless logic checks.

---

## Documentation & Credits

* [docs/CODE_WALKTHROUGH.md](docs/CODE_WALKTHROUGH.md) — Guided tour of the codebase and architecture.
* [docs/TESTING.md](docs/TESTING.md) — Computer Graphics & HCI concepts, test checklist, and known limitations.
* [assets/LICENSES.md](assets/LICENSES.md) — Full attribution and licences for every bundled third-party asset.

**Credits:** Game design, code, procedural meshes, textures, and characters by the project team. Furniture models & UI sounds by Kenney (CC0). Ambient music: *Final Captain's Log* from Ambience Pack 1 (OpenGameArt, CC0). Fonts: Rajdhani & Share Tech Mono (SIL OFL 1.1). Built with Ursina & Panda3D.
