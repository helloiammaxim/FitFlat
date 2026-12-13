# FitFlat — Manual

**[Deutsche Version](MANUAL.de.md)**

FitFlat is a browser tool for making bicycle frame protection film. You draw the decals directly on a 3D frame, usually a 3D scan of the real frame; the tool unwraps each one flat without distortion, packs the pieces on a sheet and exports an SVG for your plotter or cutter.

Open `index.html` in a current browser (Chrome, Edge, Safari, Firefox). Nothing to install. Your work stays on your computer.

---

The **?** button at the top starts a short tour that points at the main controls: the 3D view, Draw, Edit and the three tabs Decals, View and Sheet. It appears by itself on your first visit.

## Contents

- [Quick start with a scan](#quick-start-with-a-scan)

1. [The screen](#1-the-screen)
2. [Getting a frame](#2-getting-a-frame)
3. [Moving around the 3D view](#3-moving-around-the-3d-view)
4. [Drawing decals](#4-drawing-decals)
5. [Editing points](#5-editing-points)
6. [Moving, turning and sizing](#6-moving-turning-and-sizing)
7. [Mirror mode](#7-mirror-mode)
8. [Cut](#8-cut)
9. [Combining decals](#9-combining-decals)
10. [Importing SVG artwork](#10-importing-svg-artwork)
11. [The decal list](#11-the-decal-list)
12. [Sheet and export](#12-sheet-and-export)
13. [Saving projects](#13-saving-projects)
14. [Panels and language](#14-panels-and-language)
15. [Keyboard shortcuts](#15-keyboard-shortcuts)
16. [Tips and troubleshooting](#16-tips-and-troubleshooting)

---

## Quick start with a scan

1. **Export** the scan from your scanner software as **STL** in millimetres (settings for EXStar Hub and others: [Preparing the model](#preparing-the-model-export-settings)).
2. **Open** it in FitFlat, pick **Millimetres**, press **Auto-align**, and tick **Make symmetric** if you want both sides identical. Then **Open model**.
3. **Draw** the decals on the frame (key **D**). With **Mirror** on, the other side follows.
4. Check the **stretch** colours. Where a piece is red, add the suggested V-notches on the Sheet tab.
5. On the **Sheet** tab pick your film and sheet size, then **Download SVG** (or **DXF**) for your plotter.

No scan yet? **Frame from geometry** builds a frame from a brand's geometry chart ([section 2](#build-a-frame-from-geometry)).

---

## 1. The screen

- **Top bar** — the **project name**: click it for the project menu (*New project*, *Open a saved project…*, *Save*, *Save as a new project*, *Rename…*, *Open a project file (.json)…*, *Download the project file*, *Manage projects and templates…*); the model and its size show below it. On the right: **Import** (a 3D model or scan, SVG artwork as decals, or a reference photo), **Frame builder** (build a frame from geometry; off by default; switch it on in **Settings › Frame builder** when you have no model or scan of the frame), **New** (a new project: build a frame, import a 3D model, or start from a template you saved; if the open one has unsaved changes it asks first: *Save*, *Don't save* or *Cancel*), **Open** (your saved projects, Ctrl+O), **Save** (its arrow: *Save as a new project*, *Rename…*, *Download the project file*), **Settings**, in four groups (*General*: language, hints, where projects are kept; *Look*: style, appearance — same as your system, light or dark — accent colour, panel layout; *Mouse and keys*: navigation, trackpad, shortcuts; *Modelling*: model units, what happens after a boolean, the Frame builder) and **?** (the *Walkthrough* again, or the *Manual*).
- **Tools panel** (left) — *Draw*, *Edit*, *Cut*.
- **Tool options** (top) — undo/redo and the options of the current tool, plus *Mirror*.
- **Hints** — the tip at the bottom left tells you what the next click does, and the panels explain their settings. With **Hints** off in **Settings** (the default), the tip at the bottom left is hidden, and a panel's explanation shows when you hover its heading (or the export buttons). The FitFlat logo opens fitflat.app. **Help → Keyboard shortcuts** lists every key.
- **Sidebar** (right), with three tabs, so the 3D view stays clear:
  - **Decals** — the decal list; in Edit mode also **Selected decal** (typed move, tube-end gaps, turn, size, offset, snapping, Save to library) and **Points** (point types and point tools, *Move along*, *Turn around*); and **History**.
  - **View** — *Look from*, *Turn*, *Ortho*, *Fit*, *Stretch*, frame opacity, *Grid*, *Reference image* and *Saved views*.
  - **Sheet** — the cut sheet preview, *Sizes*, *Film*, sheet settings and *Download SVG / DXF*.

---

## 2. Getting a frame

### Open your own model
**Open** a `.glb`, `.gltf`, `.obj` or `.stl` file, or drop it onto the 3D view. A **Check the model size** window shows a 3D preview of the model as it will open (front of the bike to the right, standing upright; drag to look around) and its size in millimetres, centimetres, metres and inches, with the detected unit marked — pick the one that gives the real size. If it lies wrong, turn it with **X**, **Y**, **Z** (90° each, red, green, blue as in Blender) or press **Upright** (longest side along the bike, thinnest across it); **Reset** goes back to the file's own orientation. The sizes update as you turn it, and the model opens the way the preview shows it. Everything (decals, stretch, the cut sheet) is measured from it, and a wrong unit also makes zooming feel wrong. You can change it later with *Model units* in the top bar. STL files are read Z-up, the way Blender and CAD programs export them.

**Scans: Auto-align.** A scan (EXStar Hub, Artec, Polycam …) is rarely straight, and its bounding box is not centred on the frame, so mirrored decals land a little off. Press **Auto-align**: FitFlat finds the frame's real centre plane by matching the two sides (small one-sided parts like the derailleur hanger, brake mount or cable ports are ignored), straightens the frame, puts the front to the right and the BB down, and levels it along the chainstays. Mirroring then uses that plane, not the middle of the box. Check the preview: if the front or the bottom is the wrong way round, turn it with **Z** (twice) or **X** (twice). The scan's triangles do not need to match left and right; mirrored decals are laid onto the surface on the other side.

**Other formats.** FitFlat also opens `.fbx`, `.ply`, `.3mf` and `.dae` (Collada) models.
- **Point clouds** (a `.ply` without faces, `.pcd`, `.xyz`, `.pts`, or a text file with x y z on each line): FitFlat builds a surface from the points first, which takes a few seconds for big scans. Check it before drawing: thin or missing parts of the scan stay open.
- **.blend** files open in the FitFlat app when Blender is installed: Blender turns them into a `.glb` in the background. On fitflat.app, export from Blender instead: File → Export → glTF 2.0 (.glb).

**Turning the model.** Besides **Turn 90°** (X, Y, Z), **Upright** and **Auto-align**, the **Fine turn** sliders turn the model by any angle about X, Y and Z, on top of the last of those. With **Snap** on, the sliders jump in steps (1°, 5°, 15° or 45°); typing a number always gives exactly that angle.

**Make symmetric** (appears after Auto-align): keeps one half of the scan, the non-drive or the drive side, and mirrors it to the other side, so both sides are exactly the same. Mirrored decals and their cut pieces then match exactly, and scan noise cannot make the two pieces differ. Parts that exist on one side only are copied from the kept half or disappear, so keep the side that is closest to what the film has to cover.

**Smooth the surface** (for scans): evens out scan noise, so lines follow the tube cleanly and the unwrap does not count noise as stretch. Each point moves only along the surface onto a small curved patch fitted round it, so tubes keep their size (nothing shrinks) and sharp edges stay sharp. **Light smoothing** is enough for most scans; **Medium** for rough ones. You can change it later under **View › Surface** (decals move onto the new surface), and **As loaded** brings the original surface back.

**Holes** (in the opening dialog): FitFlat looks for holes in the surface and marks them in the preview. Orange holes (with a dot, so small ones are easy to see) will be filled; grey borders stay open, like a window, the end of a tube or the edge of a separate panel. **Fill up to … mm across** sets which are filled (FitFlat suggests a size), and **Fill holes** closes them: the surface round each hole is carried on across it, following its curve, so patterns can run over the spot. A model doesn't have to be closed (watertight) to work in FitFlat: fill only the holes that are in the way. **Undo** takes back the last fill or remesh.

**Even mesh** (also in the opening dialog) rebuilds the surface from even triangles of one size, a remesh: set **Edge** (FitFlat suggests a length for about 250 000 triangles) and click **Remesh**. Long thin triangles (CAD exports), crowded and sparse areas (scans) all become even triangles, which makes cuts, outlines and unwraps cleaner. The new surface lies on the old one, within a few hundredths of a millimetre, and edges sharper than **Keep edges over** (35° to start with) and the model's open borders stay exactly in place. A big model takes up to half a minute; **Undo** goes back. **Save as OBJ** or **STL** saves the model as it will open: turned, in millimetres, remeshed and smoothed as set, to reuse it or open it faster next time.

The real frame model gives the most accurate production patterns.


### Preparing the model (export settings)
**Position:** the frame standing as it rides, front (head tube and fork) towards **+X**, drive side (chainring) towards **−Y**, centre plane of the frame at Y = 0. In Blender and Plasticity that is the bike seen from the side in the *Front* view. Facing another way still works; only the first view changes.

**Up axis:** FitFlat reads `.glb`/`.gltf` and `.obj` as **Y up** (the usual standard) and `.stl` as **Z up**. If the size shown at the top has height and width swapped, the model came in lying on its side: export again with the right up axis.

**Only the frame:** export the frame (and fork) as one object, without wheels, components or a floor. Leave out one-sided parts if you can (derailleur hanger, disc mount): they move the middle that **Plane: auto** mirrors around.

**Plasticity** — *File › Export*, *Wavefront OBJ (.obj)*:

| Option | Setting for FitFlat |
|---|---|
| Topology | **Tris** |
| Face Angle Tolerance | **0.15** (high poly) |
| Edge Angle Tolerance | **0.15** |
| Face Plane Tolerance | **0.005** (cm, = 0.05 mm) |
| Max Width | about **0.4** cm (4 mm, the size FitFlat works with) |
| Simplify Radial Surfaces | on (even rings around tubes) |
| Remove Small Features | off |
| Up Axis | **Y** |
| Scale | 1, then pick the unit in FitFlat's *Check the model size* window |

**EXStar Hub (Einstar scanners)** — scans come in whatever position the scan ended, so line the frame up first, then export STL:

1. **Clean up:** remove the stand, turntable, floor and floating bits; fill small holes in the tubes (a hole where a decal goes breaks that decal).
2. **Simplify** (*Mesh Editing › Simplification*, 0–99 % fewer triangles): aim for about 300,000–500,000 triangles. A scan of a few million triangles needs a high value (around 85–90); check that tube edges stay round.
3. **Align** (*Align*: type the *Rotation*/*Offset* and *Move to*, or *3-2-1 alignment* with a plane, line and point): frame standing as it rides, **Z up**, front towards **+X**, drive side towards **−Y**, centre plane at Y = 0. Turn on the global coordinate system to see the axes (red X, green Y, blue Z). You can also skip this step and press **Auto-align** when you open the scan in FitFlat; it finds the centre plane more precisely than lining it up by eye.
4. **Export** as **STL** (FitFlat reads STL with Z up), and pick **Millimetres** in FitFlat's *Check the model size*. OBJ works too, but FitFlat reads OBJ with Y up, so the frame would come in lying down.

**Blender** — *File › Export › glTF 2.0*, format *glTF Binary (.glb)*: *Include › Selected Objects*, *Transform › +Y Up* on (default), *Mesh › Apply Modifiers* on. Or *Wavefront (.obj)* with *Up: Y*, *Forward: −Z* (defaults). Apply rotation and scale first (Ctrl+A).

**CAD (SolidWorks, Fusion, Onshape, Rhino)** — export STL or OBJ with a fine surface deviation (chord tolerance about **0.05 mm**, angle about **10°**) and, if offered, a maximum edge length of about 4 mm.

**How many triangles:** 50,000–300,000, evenly spread, is ideal. Round tubes need at least **32 sides** around (64 is better); long thin triangles from CAD hurt accuracy more than a low count. FitFlat splits large triangles down to about 4 mm itself (up to 400,000). Up to about 500,000 triangles runs smoothly; above about 2 million the browser can run out of memory. Thin out 3D scans to about 300,000–500,000 first (Blender: *Decimate* or *Remesh*).

### Build a frame from geometry
**Frame from geometry** builds a frame from numbers:

- Pick a **preset** (road, endurance, gravel, MTB, carbon and aero types) and a **size**, or type your own values: stack, reach, head and seat angles, head tube, seat tube, top tube slope, chainstay, BB drop, front-centre or fork length and offset.
- **Tube shape and diameters** — round, carbon oval or aero, the section from circle to square, and every tube diameter.
- **Paste a geometry chart** — copy the geometry table from a brand website and paste it; the sizes and measurements are recognised and saved as your own preset.
- The *Resulting frame* line shows wheelbase, front-centre, effective top tube and trail as a check.
- **Move my decals onto the new frame** keeps your work when you change the size.
- The frame is built as **one closed surface**: the tubes flow into each other with rounded joints, like a welded or moulded frame, instead of being separate tubes pushed into each other. The head tube always stands above the top tube. The fork is one piece: a crown that continues the head tube's shape below a small headset gap, with the legs sweeping out of it and thinning towards the axle. On each side the chainstay and seat stay are one smooth V that turns just behind the rear axle. **Joint radius (mm)** sets how round those joints are (default 8; 0 gives the tightest the surface allows). **Surface** sets the triangle size: *Fine (1.5 mm)*, *Normal (2.5 mm)* or *Draft (3.5 mm)*; finer follows the joints more closely but takes longer to build. Tube ends get a small rounded edge. *Separate tubes* builds the old way, one tube per part, which is fastest.

Use a generated frame for layout and sizing; for production cuts use the real frame model.

**New** starts over with the start frame.

---

## 3. Moving around the 3D view

**Style** in Settings: **Glass** (the default) lets frosted panels float over the whole 3D view and shows one panel at a time: pick it with **1 … 3** or the tabs at the top of the panel (Decal, Sheet, View). The tools sit on the left of the view and their options in the second row of the top bar. The panel button next to Settings, or **\\**, hides the panel for a full view of the model. Hold **W** (or **Tab**) over the view for a pie menu of the panels and tools, hold **Q** (or **`**) for the views; move toward an item and let go. A quick tap of Tab goes back to the last panel. Right-click a decal, in the list or on the model, or use **⋯** in its row, for its less common actions (Apply mirror, Join, Seam, Invert, Combine with…, Petals, Duplicate, Delete). Everything Classic has is in Glass too: the point tools appear once points are selected. The views moved to **Alt + digit** or the number pad, in both styles. **Classic**, the alternative, keeps the sidebar on the right.

**Navigation** in Settings chooses how the mouse moves the view: **FitFlat** (below) or **Blender**: middle mouse turns, Shift + middle slides, Ctrl + middle (drag up and down) or scroll zooms, and Alt + left drag stands in for a missing middle button. Numpad 1 / 3 / 7 / 5, Home and Numpad . (zoom to the selection) work as in Blender. **Trackpad** (on by default): on a trackpad two fingers turn the view, Shift + two fingers slide it, a pinch zooms. A mouse wheel still zooms: FitFlat tells a trackpad from a mouse wheel by itself, so the switch is only for turning the gestures off (then two fingers zoom too). **Ctrl + `** hides the move, turn and size handles (the gizmo) on the selected decal for the moment; press it again, or reload, to bring them back.

- **Turn:** drag the background, or hold Alt or Space and drag (also over the model).
- **Pan:** right-drag.
- **Zoom:** scroll — it zooms around the point under the cursor — or middle-drag. A trackpad pinch zooms too.
- **Precision:** hold **Alt** while scrolling, turning or sliding the view, and it moves at a fifth of the speed. (In Edit with a decal selected, Alt + scroll sizes the decal instead.)
- **View panel:** *Look from* Front, Back, Left, Right, Top, Bottom; *Turn* by 45°; and **Saved views** (turn the model to an angle you like and click *Save view*).
- **Ortho** switches to an orthographic view (no perspective) — good with the axis views for exact layouts.
- **Grid** shows a grid and can snap points to it (2.5D: the grid sets the position in the plane, the frame surface gives the depth). Set the step, the plane and *Snap* in the Grid part of the View panel.
- **Frame opacity** makes the frame see-through so you can see decals on the far side (Alt+Z toggles).
- **Fit** shows the whole frame.

Z is the vertical axis. X runs front to back along the bike, Y side to side.

**Axes** (Settings › Look, on to start with): a small dial in the top right corner of the view shows X (red), Y (green) and Z (blue) as the view turns, like in Blender. Click an end to look along that axis.

### Reference image
In the View panel, **Reference image → Load…** stands a photo of the real frame in the scene, on one of three planes through the middle of the model: **Side (XZ)** (the default), **Front (YZ)** or **Ground (XY)**. It is sized to the model on that plane, and stays where it is when you turn the view, so you can trace paint lines, logos and cable ports against it.

- **Adjust** (on after loading): drag the photo to move it on its plane, scroll over it to size it around the pointer (hold **Alt** for fine steps), **Shift** + scroll to turn it, and nudge it with the arrow keys (Shift: 10 mm). Switch it off to turn and zoom the view over the photo again.
- The numbers: **W** and **H** (its size in mm; change one to stretch the photo), **Scale** (both together), the angle **°** on its plane (arrow keys in the box: 0.5°, Shift: 5°) and **Depth** (moves the plane towards you or away; 0 is through the middle of the model).
- **In front** shows the photo over the model, also where the model is in front of it. Otherwise the model hides the part behind it.
- **On model** projects the photo onto the frame straight along the plane's direction, on the side you look from, instead of a flat board.
- **Fit** centres the photo on the model and sizes it to it again; **Flip** mirrors it (a photo of the other side); the slider sets its opacity; **Remove** clears it.

A photo from an older project (laid over the view or stuck onto the model) opens on the side plane, centred on the model.

---

## 4. Drawing decals

Choose **Draw**. The shape buttons are **Pen**, **Rect**, **Circle**, **Polygon** and **Pill**.

### Pen
- **Click** on the model to place points. By default points join with straight lines (*Straight*); choose *Curved* for smooth curves. You can double-click a point later to switch it between curve and corner.
- **Press and drag** to sketch a freehand outline.
- **Close the shape** by clicking the yellow first point, pressing Enter, or *Close shape*. Esc stops drawing and leaves the line open; click it later to continue.
- **Start off the model:** click next to the model and keep clicking around the tube, on or off it. The line is drawn in the view and, when you close it, projected onto the visible surface. Where the line runs off the model the decal follows the tube's edge. Dragging off the model draws freehand and does not turn the view; use Space + drag to turn it while drawing. Backspace removes the last point, Esc cancels.

### Rect, Circle, Polygon
- **Drag** to draw. The size in mm is shown while you drag.
- Rect: Shift makes a square, Alt draws from the centre. Circle: Shift drags from edge to edge. Polygon: set the number of **Sides** (3–64); the drag direction sets the rotation.
- **r** rounds the corners of rectangles and polygons.
- **Pill** (a stadium with round ends): drag its length and width (Alt from the centre), or set **L × W** in mm in the toolbar and click on the model to place one at exactly that size.
- Shapes are projected from your view onto the surface — turn the view to line them up with a tube. They may extend past the tube; the decal stops at the tube's edge.
- **Lay** (for all shapes): **From view** projects the shape from your view, as before. The other choices lay it onto the surface like a sticker, at its true size: every point is reached by walking straight along the surface from the centre, so on a tube it is exact (a 60 × 16 mm pill comes out exactly that, with no stretch). It is turned **Along tube** (the way the tube runs at that spot), **Along edge** (the nearest decal outline or the centre line) or **Along X / Y / Z** (an axis, laid flat onto the surface); **Turn** turns it from there. The preview shows the direction as a short line from the centre, and says what it follows.
- **Snap to edge** puts the shape's centre onto the nearest decal outline or the centre line close by, for example a circle exactly on a pill's edge or a seam.
- **Centre on mirror** (mirror mode only) snaps the shape's centre onto the centre plane, so it sits exactly in the middle.

After drawing, each decal is unwrapped flat automatically. The stretch badge in the list tells you how well it lies.

---

## 5. Editing points

Choose **Edit** and click a decal to select it.

### Selecting
- Click a point to select it. Shift-click adds or removes points; Shift-drag draws a selection box. Ctrl+A selects all points of the decal.
- **F** zooms to the selection.

### Changing the outline
- **Drag** points to move them; hold Shift for fine moves; arrow keys nudge.
- **Ctrl-click** on the line or the model adds a point; **Alt-click** a point deletes it.
- Drop a point onto its neighbour to merge them, or select several and press **M** (*Merge*).
- **Straighten** (**S**): select two or more points; the line from the first selected point to the last becomes one straight line, and the points in between go onto it. On a closed outline it takes the way round that holds the selected points (for two points: the shorter way). The two ends keep their curve on the outer side.
- **Delete** removes the selected points.
- **Split:** with two points of a closed outline selected — split it into two pieces between them.

### Point types
- **Auto** — handles follow the neighbouring points (smooth, automatic).
- **Smooth** — editable handles that stay in line.
- **Broken** — handles move independently, for a kink.
- **Corner** — sharp corner without handles.

Drag the pink handles to bend the curve; Alt-drag breaks them apart.

### Point tools
- **Smooth curve / Smooth all** — evens out wobbly points and gives them automatic handles. Click again to smooth more.
- **Round corners / Round all** with radius **r** in mm.
- **Simplify / Simplify all** with tolerance **±** in mm — removes points the shape does not need (decimate). Useful after freehand drawing or SVG import.

### Live unwrap
**Live unwrap** is off by default: edits only redraw the outline, the decal shows **not unwrapped**, and it stays off the sheet until you press **Unwrap** (key **U**) once the shape is done. Turn **Live unwrap** on (key **L**) to unwrap after every change, handy for small tweaks but slower on big frames. The first time you switch to Edit, a note explains this (tick *Don't show again* to hide it). Opening the Sheet tab, exporting, combining decals and relief cuts unwrap anything still waiting on their own. With a decal selected, **Unwrap** does only that one; the other changed decals wait until you press Unwrap with nothing selected (exporting unwraps them anyway). Many decals are unwrapped one after another with a progress note, so the browser does not think the page has stopped.

**Esc** stops an unwrap that is running (for example while a project opens). Decals that were finished keep their unwrap; the others show *not unwrapped* until you press **Unwrap**.

---

## 6. Moving, turning and sizing

In Edit mode the selected decal shows a **gizmo**:

- **Centre handle** — drag to move.
- **Knob** (or the dashed ring) — drag to turn. Shift: 15° steps.
- **Corner squares** — drag to size. Shift: 5% steps.

You can also drag inside the selected decal to move it, use **Ctrl + scroll** to turn and **Alt + scroll** to size.

With **two or more points selected**, the gizmo and the scroll shortcuts act on just those points.

**Size along** (in the Decal panel) sets which way the corner squares and Alt + scroll size: **All** (every direction), **Tube** (only along the tube: a band round it stays once round instead of winding round it), **Around** (only round the tube), **Length** and **Width** (along or across the decal's own long side), or **X**, **Y**, **Z** (front to back, side to side, vertical).

**Measurements.** While you drag, a label next to the pointer shows the numbers: for a decal, how far it moved along the surface, the angle, the size in % and its flat size in mm; for a point, how far it moved (with the X / Y / Z parts) and the distance to its neighbouring points; for a handle, its length. While drawing with the Pen, the label shows the length of the next segment and of the whole line.

### Move along
*Free | X | Y | Z* in the point bar. Free moves over the surface; X, Y or Z locks the move to that axis (a dashed guide line shows it). While dragging a decal or points you can press **X**, **Y** or **Z** to lock, and the same key again to free it.

### Turn around
*View | Surface | X | Y | Z* in the point bar.

- **View** — turns the decal as you see it, around the line of sight, and lays it back on the surface.
- **Surface** — turns it on the surface around the surface normal at its centre. Keeps the true size.
- **X / Y / Z** — turns it around that world axis through the middle of the tube under it. Turning around the tube's own axis slides the decal around the tube.

Moving and *Surface* turning keep the decal's real size on a tube. *View*, *X*, *Y* and *Z* project the decal back onto the surface, which can change its real size on a curved tube — check the stretch badge.

### The Decal panel
In Edit mode, with a closed decal selected, the **Decal** panel lets you type exact values:

- **Move X / Y / Z** — moves the decal by these distances in mm, following the surface.
- **Start / end** (frames made from geometry) — the gap from the decal to each end of the tube it sits on (measured along the tube's centre line). Type a new value to slide the decal along the tube.
- **Turn ° / Size %** — turns (around the axis chosen in *Turn around*) and sizes the decal by the typed amounts.
- **Offset → Grow / Shrink** — moves the whole outline outwards or inwards by the distance, along the surface. Curves stay smooth; corners stay sharp.
- **Snap to decals** with an **offset** (or press **N**) — while you drag a decal, its edge snaps to a neighbouring decal at exactly that offset and slides along it; push on through to let go. In **Edit**, a point you drag snaps onto another decal's point first (a yellow ring), else onto its outline (a yellow diamond), at the offset from it on the side you drag from. Offset 0 puts it right on it.
- **Save to library** — keeps the decal as a template you can place again on any frame (see *Saving projects*).

---

## 7. Mirror mode

**Mirror** is on by default. Decals get a mirrored copy on the other side of the frame. Each decal keeps its own setting: **Mirror** (M) or the Mirror button in its row turns it on or off for the selected decal only. With nothing selected, Mirror sets whether new decals get a copy.

- **Plane** chooses the mirror plane (auto, left | right, front | back, top | bottom). **Auto** finds the plane the model is mirror-symmetric across: the width of a bike frame, and also the width of a car, which is not its narrowest side.
- Points near the pink centre plane snap to it and join their mirror there. **Snap** sets the distance in mm.
- **Seam snap** (key **J**) turns that off: points stay exactly where you put them near the seam; they only stop at the plane instead of crossing it. A point already on the plane comes off when you drag it further than the snap distance (at least 3 mm).
- **Join** (in the decal's row) decides whether the two sides are one piece across the centre line or two separate mirrored pieces that only meet there.
- A shape that goes all the way around a tube is never closed into a ring: it joins along one stretch of the centre line and stays open along the other, so it always unwraps into one flat piece.
- Whenever a piece closes around a tube, FitFlat asks where the seam should go (underneath, on top, the far side or the near side) and marks it on the model as a dashed line. **Seam** in the decal's row changes it later.
- Where a mirrored decal runs along the centre line, each stretch it runs along is an **edge** with a small numbered tag on the model: a link means **joined** (both sides are one piece there), scissors mean **seam** (the film is cut open there, dashed line). Click a tag to switch it. On a decal that goes round the tube, at least one edge has to stay open (by default the one underneath); all the others can stay joined, and openings between them are cut out like holes. If you join the last open edge, FitFlat asks where the seam should go: the window sits at the bottom right so the model stays in view, each edge gets its number on the model, and each row says where it is (front or rear end, on top, underneath) and how long it is. Ticking a box shows the change on the model straight away; hover a row to see its edge light up. Cut every edge open and you get two separate pieces.
- A shape that sits on the tube with openings along the centre line (it doesn't go round the tube) is free: every edge starts joined and each opening is cut out like a Subtract hole. Make any edge a seam, one, several or none; a seam just opens the film there.
- The Cut tool cuts seams too: a cut along the centre line splits a joined decal into its two sides, and they stay apart until you press **Join**.
- A decal that starts and ends on the centre plane becomes **one symmetric decal** across the middle — you edit one half, the other follows.
- A shape or pen outline that crosses the centre plane is cut there and becomes a symmetric decal (no overlapping copies).
- **Apply** (in the decal list) turns the mirrored part into a real outline you can edit separately.

---

## 8. Cut

Choose **Cut** and click points in the view — on or off the model.

- A line **across a decal** splits it. Draw past the edges.
- Click the **first point again** to close a loop: *Apply cut* cuts that area out of the decals it overlaps, or leaves a hole if it lies inside one.
- **Cut through** (on by default, key **T**) cuts every surface under the line, front and back. Off: only the visible side. It is only available with **Mirror** off: with Mirror on, it cuts the side you see and the cut is mirrored to the other side.
- In mirror mode cuts are mirrored to the other side; a cut that starts or ends at the centre line continues across it.
- **Apply cut** (Enter) applies it, **Clear** (Esc) removes the line, Backspace removes the last point of the cut line.
- Locked decals are not cut.

### Bumps (cable stops and bosses)

Film can go over a cable stop or a small boss on a tube if it is cut to open over it. Choose **Bumps** and click on top of one:

- FitFlat finds the bump's size and **fills it for the unwrap**: the film's shape is worked out as if the tube ran smoothly underneath, so pieces round it (and holes or pills you draw round it) unwrap evenly. The model you see is filled there too; the 3D file itself is not changed.
- **How it fills:** the area works like a mask. What is under it is ignored, and the surface around it is carried on across it: FitFlat fits the curvature of the ring of surface around the area (a round or oval tube, a cone, a curved panel) and lays the area onto it, joining the surface exactly at its edge. On a round tube a filled area comes out as the tube itself. Where the surface around isn't one even curve (right at a junction), it falls back to a smooth fill between the edges. Drawing round an area by hand in Bumps mode does the same. **Original** shows the surface as it was, in orange, to compare; it is off to start with.
- **Cuts** sets whether FitFlat also cuts the film for it: **No cut** (the default: make your own cuts with the knife or Subtract), **Star** (slits from the middle, 6 by default; **Slits** sets how many), **Cross**, **Slit** (one line along the tube) or **Hole** (a hole round the bump). The cuts appear on the flat pieces and in the SVG and DXF, as part of every decal that covers the bump.
- **Ø** is the width across the tube, **L** the length along it (for a long cable stop), **Turn** turns the outline and the slits. They change the filled area and the slit length.
- Click a marked bump to select it; **Remove** (Delete) brings the original surface back there. With no bump selected, **Cuts** sets what new bumps get.
- Bumps are saved with the project.
- **Flatten** (next to *Bumps* in the bar) is a brush that works on a decal instead of on the model: paint over a bump, a screw hole or a weld on a decal and its unwrap ignores the surface under the paint; the film follows the curve of the surface round it, not a flat patch. **Size** is the brush's radius. **Feather** makes its rim soft: in the middle the surface is ignored fully, and towards the rim the unwrap blends back to the real surface (0 % is a hard edge; the brush shows a second, inner ring where the full flattening ends). **Erase** (or hold Alt) takes paint away, **Clear** removes all of it. The paint belongs to that decal and is saved with it; the model is not changed. The tool remembers whether you last used Bumps or Flatten.

**Fill under** (in the *Selected decal* panel) does the same for any shape: draw an outline round a lump that isn't round (a long cable stop, two bosses with a strip between them) with any drawing tool, then click **Fill under**. The surface inside the outline is filled for the unwrap; nothing is cut. Keep the decal to cut with (for example Subtract it from a bigger decal), or delete it: the fill stays. Draw the outline round the whole raised part, with a little room: the fill joins the surface where the outline runs. To take a fill away, choose **Bumps**, click inside the area and **Remove**. It works best on tubes and gentle curves, not across a junction.

### Area (a surface or tube as a decal)

**Area** (in the tool rail, or **A**) makes a decal from the surface under the pointer, without drawing:

- Move over the model: the area under the pointer turns blue, with its outline. Click to see it as a decal first: it is made and unwrapped just as it would be (mirror, other side, seam, stretch colours), as a **preview**. **Apply** (Enter) keeps it, **Cancel** (Esc) takes it away again and leaves nothing in the history. Changing **Edge**, **Gap**, **Seam** or **Seam gap** while the preview shows makes it again from the same spot. A card at the bottom of the view says what the preview is (wrap length and seam, or surface; mirrored or not) and its peak stretch, with **Cancel** and **Apply**; the decal list marks it with a dashed outline. Only **Apply** keeps it: clicking another spot previews that one instead, and leaving the tool takes the preview away. A preview still showing when you download is reported by the check before cutting.
- **On a surface** (a car panel, a fairing, a flat face): the area runs across the surface until it meets an edge sharper than **Edge** (30° to start with), a hole or the end of the model. The outline sits **Gap** in from those edges (1 mm to start with). Holes in the surface, like a window opening, become holes in the decal. A body panel made as its own part of the model (a door, a bonnet) is found as a whole too. The area also stops where the surface folds away, even round a soft edge, like a door skin turning into the channel round its window or a bonnet rolling under at its vents: only the panel itself becomes film, and its openings stay openings in the piece, with no seam. Where the surface still bends a lot round an opening (a deep air scoop), the stretch colours show it; add a cut there if needed.
- **On a round or oval tube**, where the joints are rounded and there are no sharp edges: the decal wraps all the way round the tube, between its joints, stopping short of where each joint starts to round out. It has one straight seam. **Seam** says where it goes: *Auto* puts it on the centre line for a tube on the centre plane (underneath, or facing into the frame on an upright tube), and on the inside, facing the wheel, for a tube beside it (chainstay, seatstay, fork leg); *Centre line* and *Inside* choose one of these, the others a side. While you hover, an orange line shows where the seam will be, also through the tube, and a note under the options says why. **Seam gap** is the gap between the two edges at the seam.
- **With Mirror on**, the other side gets the decal too. An area that runs across the centre line, like a bonnet, is made as one piece joined at the centre. A tube that sits on the centre line (top tube, down tube, seat tube) wraps whole, with nothing to mirror. A chainstay or seatstay gets its twin on the other side. Where the two sides of the model differ (a brake mount on one fork leg, a scanned frame), or the mirrored copy can't be unwrapped well there, the other side gets its own wrap, named "… other side". It covers the same length as your side, laid onto the other side's own surface with its own seam; where that side has something yours hasn't (a hose port, a boss), the seam keeps clear of it and the **Holes** card offers a hole round it after Apply. The inside of a hole is never counted as film: the unwrap and the stretch leave it out.
- After that it is an ordinary decal: edit its points, unwrap it, cut it.
- **Seam gap**: on a round tube, how far apart the two edges sit at the seam. 0 (the default) lets them meet.
- **Choose the seam…** (in the decal's **⋯** menu) moves a tube wrap's seam afterwards, to the same places as **Seam**; holes stay where they are.
- A tube wrap goes on past details on the tube (a boss, a bottle-cage mount, a screw hole, a cable port) instead of stopping at them; it still stops at a joint. The preview says how many it went past.

**Holes round details.** After **Apply**, the Area tool looks for details on the new decal: bumps, bosses, recesses and screw holes. Each one gets a suggested hole, outlined in orange on the model and numbered. In the card that appears:
- **Shape**: **Auto** (a block gets a rectangle, a round detail a circle, a long one a pill), or **Rectangle** (corners rounded a little), **Pill** or **Circle** for all of them.
- **Cut** or **Smooth over**: cut a hole round the detail, or let the film run over it as if it weren't there. Smooth over paints smooth paint on the decal over the shape (with its offset), like the Bump tool does on the model: the unwrap carries the surface round it across, and the model stays as it is. Openings can only be cut. Smoothed details show green.
- **Offset**: how far the hole's edge stays out from the detail (2 mm to start with).
- **Orient**: **Auto** turns each hole to its detail's own long side; **X**, **Y** or **Z** lines the rectangle's sides, or the pill's length, up with that axis of the model (front to back, side to side, vertical), laid on the surface there. Where the axis points straight out of the surface, that hole stays on Auto.
- **Steeper than**: a detail is where the surface turns more sharply than this angle (20° to start with). Lower finds gentler bumps. Steps under 0.5 mm high are left alone; the film lies over them.
- **Pick which holes to add:** tick them in the card's list (**All**, **None**), or click a number on the model to add that hole or leave it out. Holes left out show thin and grey.
- Click a hole's name in the list to set that hole on its own: it turns blue, and the card's Shape, Orient and Offset are for it alone. **All holes** (or Esc) goes back to setting all of them; a setting changed for all holes replaces what single holes had for it.
- The shape of a shaped tube itself (the tight front edge of an aero fork leg) is not a detail: on a tube, only what isn't there a few millimetres before and after it is listed.
- On a mirrored decal, a detail found on one side only gets its hole on that side only. Details on both sides get one mirrored hole.
- A red **!** marks a detail on the seam or too close to the decal's edge for a hole: cut round it by hand. On a tube wrap the seam turns a little by itself to miss a detail it would run through.
- **Add holes** (Enter) cuts them; **Skip** (Esc) leaves the decal as it is. Holes the area already had (round bumps it stopped at) are listed too, greyed: they keep their exact outline unless you click one and pick a shape.

### Petals (domed areas)

A piece that covers part of a dome (the top of a helmet, a rounded lug) can't lie flat in one: the film would have to stretch too much. **Petals** (in the tool rail, or **Petals…** on a piece's row) cuts it into petals that stay joined in the middle:

- Click a piece: yellow lines show the cuts. Click inside it again to move the centre. **Petals** sets how many (3–16), **Turn** rotates them, **Centre** how much stays uncut in the middle. **Apply** (Enter) cuts.
- The cuts open as far as the surface needs, with curved sides, like the gores of a globe: closed at the tip and widening towards the edge, more on a rounder dome. The cut line on the sheet follows those curved sides, with a small round hole at each tip so the film doesn't tear on.
- On an almost flat piece the cuts stay closed slits: there's nothing to open.
- More petals means less stretch. A 45° dome, for example, comes down from about 9.5% stretch in one piece to about 3.5% with 6 petals and about 1.5% with 12.

---

## 9. Combining decals

Select a decal, then **Shift-click** more decals (on the model or in the list). The extra ones show in blue, and the **Options** panel shows the first name and how many others, with the buttons below.

- **Union** joins all of them into one shape.
- **Subtract** cuts all the blue shapes out of the first one (**Swap** switches which one is cut).
- **Intersect** keeps only the area all of them share.

The three buttons are shown as icons; hover one for its name. Shapes on one tube are combined in the tube's own coordinates, along it and round it, which takes a few seconds: bands and wraps that go all the way round, with patches on them or with each other (a band subtracted from another leaves the rest; a patch over a wrap's seam stays one piece).

After each combination FitFlat asks:

- **Keep editable**: the originals stay inside the result. Select the combined piece and its parts appear under it in the list (and as thin lines on the model); change one and the result follows. **Apply** on the row fixes it, **Separate** gives you the originals back. Editing the combined piece's own points also fixes it.
- **Apply**: the result becomes one ordinary outline straight away.

Tick **Don't ask again** to keep your choice. To be asked again, or to change the stored choice, use **Settings › After a boolean** (Ask every time, Keep editable or Apply). New points are added only where the outlines cross. Shapes with holes (like a donut) are kept as a decal with a hole. In mirror mode the drawn halves are combined and the result stays mirrored, so both sides match. A one-sided shape used on a mirrored decal acts on both sides; if it runs across the centre line, its part on the far side is mirrored onto your side. Several shapes at once work too: Union joins them all, Subtract cuts all of them out, Intersect keeps only what all of them share.

---

## 10. Importing SVG artwork

**Import SVG** (or drop an `.svg`). Each closed shape becomes an editable decal; holes are kept.

1. Set the real **width/height** (keep proportions) and **rotation**.
2. Choose **Wrap onto the surface** (keeps true sizes, like film laid on the tube — best for decals) or **Project from the view** (looks right from this angle but stretches on curves).
3. Optionally **mirror** to the other side.
4. Move over the model to see the orange preview, click to place it. Alt + scroll sizes, Ctrl + scroll turns (Shift for bigger steps, snapping to the steps you choose). **Apply** (Enter) adds it; click elsewhere to move it.

Convert live text to outlines in your design app first.

---

## 11. The decal list

Each row shows the decal's colour (click the dot to pick one from the palette, any colour, or a hex code; *Use for new decals* makes new decals take it too; holes keep their decal's colour), its name (click to rename), its flat size in mm and its **peak stretch**, the most stretched point of the piece (click it to show that point):

- green — lies flat without stretching;
- amber — slight stretch, usually fine for film;
- red — too much stretch: the film may lift or tear there; add a cut or split the decal.

The peak stretch badge counts only where the film has to stretch (the red in the stretch map). Too much film, which wrinkles, is the peak folds badge (the blue).

- a purple **peak folds** badge — the area where the flat piece is most bigger than the frame: the film has too much material there and may wrinkle (click it to show that area).

Both numbers are the **worst spot** of the piece, not an average over it (hover the badge to see the average). **Click a badge** to fly the view to that spot; with **Hints** on, a ring marks it for a moment.

**Stretch** in the view bar colours each decal on the model, and each piece on the sheet, in two scales: green → yellow → red where the film has to **stretch**, green → light blue → dark blue where it has too much material and may **fold**. Folds count from half the stretch limit, because film handles them worse. Folds belong to bulges: a V-notch or **Pull film tight** takes them out.

In the **Glass** style the row shows **Mirror**, **Invert** and **Petals…**; the other actions (Apply mirror, Join, Seam, Remove relief cuts, Duplicate, Delete) are in its **⋯** menu. On a mirrored decal whose two sides are apart (two fork legs), Apply mirror reads **Split into two decals**: each side becomes its own decal, with its own holes and flatten paint. To combine decals, select two or more: the combine buttons appear by themselves.

Row buttons: **Mirror**, **Apply** (mirror), **Invert** (the film covers the area outside the outline instead of inside, e.g. around a tube end), **Detach** (make a hole a separate piece), **Duplicate**, **👁 Show/Hide**, **🔒 Lock**, **Delete**.

**Duplicate** (or **Ctrl+D**) copies the decal with its holes and mirror setting and puts the copy right next to it on the surface, on the same side of the mirror. The copy is selected, so you can drag it into place with the gizmo straight away. Duplicating again lines up further copies.

**Suggested cuts** appear when a decal has too much film somewhere. FitFlat finds those spots on the unwrapped (flat) decal and plans each cut there, as a straight cut in from the edge at a right angle, like on a pre-cut kit sheet. They show as red dashed lines on the sheet (and on the model while the Cut tool is on):
- **V-notch** (red tag, e.g. *V 9°*) where the film is too big and would wrinkle, typically on bulges and tube ends. The film gets a cut from the edge that opens into a clean V on the cut sheet and closes up again on the frame, so nothing is left uncovered.
- **Saddles get no suggestion.** Where the frame is saddle-shaped, like the fillet where two tubes meet, it needs more film than a flat sheet has: a V would only take film away and a slit would leave a gap. There the edge comes out a little short and is stretched into place (red). If that's more than your film can take, split the decal there yourself with the Cut tool.

Each V-notch tag shows the V's opening in degrees and how wide it is at the edge in mm, and the V is drawn on the model. Click a suggestion on the sheet to make that cut. **Every cut closes on the frame:** both sides of the V meet again when the film goes on, so nothing is left uncovered. On the sheet it opens as a V, and the width of that V is how much film comes out. FitFlat picks the width for each new cut by trying several and keeping the one that leaves the least stretch and excess around it, measured against the film's limits. Change it yourself on the sheet: drag the yellow dot at the V's corner to open or close it (the label shows the V's base, the film that comes out at the edge, in mm; fully closed is a plain slit). The colours show the result right away: too narrow leaves red (stretch), too wide takes out too much and turns blue (excess). To place a V-notch yourself, take the **Cut** tool and draw a line that starts just outside the decal and stops inside it, then press Apply cut (Enter), or cut on the sheet (see Sheet). On a mirrored decal the cuts come in mirror-image pairs with the same width: they're planned on your side and copied to the other. Every cut ends in a small round hole (part of the same cut line) so the film doesn't tear on, and a suggested cut is only kept if it really lowers the stretch around its spot; the message tells you how much it changed and which suggestions were left out. **Editing cuts:** select the decal in Edit mode and every cut gets handles: drag the **square** to move where it starts on the edge, drag the **round** end to change its length and direction (the cut stays straight on the sheet; its width is picked again), and **×** deletes it. On a mirrored decal the mirror image follows. Every change can be undone (Ctrl+Z); **Remove cuts** in the list takes all of them out.

**Lock** makes a decal unselectable and uneditable on the model, so you can draw over it. The Cut tool leaves locked decals alone.

**Hide** (the eye) takes a decal out of the work without deleting it: it is not drawn on the model, not unwrapped with the others, and not on the sheet or in the SVG/DXF export. Its holes are hidden with it; a hidden hole is not cut. Click the eye again to show it (Ctrl+Z works too). Hidden decals are saved with the project.

### History
**History** in the sidebar lists every step with its name and time. Click a step to go back to it, or forward again; Ctrl+Z / Ctrl+Shift+Z still work as usual.

---

## 12. Sheet and export

- **Width, Height, Gap** of the sheet in mm. The preview shows how the pieces are packed and how many there are.
- **Smooth colours:** the stretch and excess colours blend smoothly across the surface, on the model, on the sheet and in the export, instead of showing each triangle.
- **Unwraps are kept:** every unwrap is also kept in this browser. Opening a project again, or reloading the page, takes the unwraps from there, so only decals that changed are unwrapped again. The browser keeps the last 300.
- **Stretch map in the export:** tick **Stretch map** in the Sheet settings and the SVG gets an extra layer under the cut lines: every piece in its stretch and excess colours, the suggested V-notches as red dashed lines and a legend under the sheet with the film and its limits. Open it in Illustrator, Inkscape or Affinity to plan cuts by hand. Hide or delete that layer before sending the file to the cutter.
- **Suggested cuts are shown on the flat sheet** (for the selected decal, or all decals with Stretch on), and as dashed lines on the model while the **Cut** tool is on, so you can draw along them. Click one on the sheet to make it.
- **Suggested V-notches:** where a piece has too much film, red dashed lines on the sheet show suggested V-notches. Click one to cut it: FitFlat makes the cut on the frame, unwraps again and shows the result on the sheet and on the model, where you can adjust it with its handles in Edit mode. Ctrl+Z undoes it.
- **Centre on selection (F):** fills the view with the selected decal's pieces. **Names** (the T button) shows or hides the decal names on the sheet; the export keeps its own Labels setting.
- **Ruler (R):** the ruler button above the sheet (or **R** in the big sheet view) measures on the flat pieces: drag from one point to another. The ends snap to the corners of the pieces (hold Alt to place them freely), Shift keeps the line to 15° steps. It shows the length in mm, the width and height of the span and its angle. Esc clears it. Without a licence the web preview is not to scale, so the ruler is off there.
- **Notch tool (V):** the **V** button above the sheet preview turns on the notch tool. It has two modes at the top of its panel. **Add notch** (crosshair cursor, key **A** switches): click a piece near its edge, the outer edge or the edge of a hole in it, to cut a V-notch with a rounded tip there; a yellow preview shows where it goes. After one notch the tool goes back to **Select**, so a stray click doesn't cut another; Shift-click to keep adding. A click right beside an existing notch picks that notch instead of cutting a second one. In **Select**, only a click on a notch does something to notches; a click on a piece selects its decal (so you can turn it), and dragging elsewhere moves the sheet. Set **Width** (at the edge), **Length** (into the piece) and **Tip r** (radius of the round tip, so the film does not tear) below the preview, or pick a template (Small V, Medium V, Long V, Wide V, Slit). **Save as template** keeps your own numbers in this browser. **Esc**, a click on the empty sheet or **Add notch** lets go of the selected notch; with no notch selected, the panel's numbers are the ones new notches get. In Select, click a notch to select it, then drag it along the edge or slide it with the arrow keys (1 mm, Shift: 5 mm), change its numbers, or press Delete. **Tail** is how far the V runs on out past the edge of the piece: its sides keep going and widening, so the cut clears the edge cleanly, also where it meets the edge at a slant (0: a little, by the width). **Turn** tilts the notch away from square to the edge, in degrees (counter-clockwise on the sheet): type it, drag the yellow knob just past the tip of the selected notch (Shift: 5° steps), or press **[** and **]** (1°, Shift: 5°). The notch turns about its mouth on the edge, on the frame too, and keeps its turn when you slide it along the edge. With no notch selected, Tail and Turn are what new notches get. **Enlarge** shows the pieces big to work on them. **Count in stretch** (on by default) makes the unwrap treat the notch as a slit along its centre line: the film may open or close there as the frame needs, so the stretch colours and numbers include the notch, and a note shows the stretch before and after. A notch in a hole's edge is only cut out of the flat piece, so it does not count in the stretch. The V is then cut out around that slit, and its round end reaches the slit's end, so no hairline cut is left past the tip. If the slits would make the stretch worse, the unwrap keeps the film closed at the notches and says so. On the model each notch is drawn as its V laid onto the surface. While the notch tool is on, the suggested V-notches on the sheet are only a guide: clicking near one places a notch, it doesn't make that cut. Turn it off for a selected notch (or for new ones, with none selected) to cut the notch out of the finished flat piece only. Either way the notch is cut on the sheet and in the SVG/DXF export; it is anchored on the frame, so it stays in place when the decal is unwrapped again, and a mirrored decal's other piece gets the same notch. If a notch reaches through the piece, FitFlat warns you: only the bigger part would be kept.
- **Notch handles:** a selected notch has handles on the sheet besides the yellow turn knob: the white **square** on top, at the tip, sets its length; the white **dot** beside the mouth sets its width (both sides open or close together); the blue **diamond** below the mouth, outside the piece, sets the tail. Hold Shift for whole millimetres; Ctrl+Z undoes a change.
- **Edit first, then Apply:** changing a notch (its handles, numbers, turn, sliding it, Count in stretch) only redraws it; the piece is unwrapped once you're done: click **Apply** in the Notches panel or press **Enter**. It also happens by itself when you let go of the notch, pick another one, close the notch tool, press Unwrap or export.
- **Suggested spots (H):** while the notch tool is on, the places where a cut would ease the stretch show as blue dashed lines. Click one to place a notch there, along that line, as long as the line and as wide as the V it needs (your Tip r, Tail and Count in stretch settings apply). A spot that already has a notch is no longer shown. **Suggested spots** in the Notches panel, or the key **H**, turns the helpers on or off; the choice is remembered.
- **Sheet edit (E):** shows the cut sheet over the whole window, for placing notches comfortably (**Sheet edit** in the Notches panel, the ⤢ button, or the key **E**; **Esc** goes back). The piece and notch panels float in a small dock: drag it by its top bar, and it snaps to a corner or side when you let go near one. It stays where you put it.
- **V width:** each cut opens as a V on the sheet and closes on the frame; with the decal selected its corner has a yellow dot: drag it to make the V wider or narrower, down to a plain slit.
- **Background:** under the sheet settings, **Background** sets how the sheet looks here: a grid, dots or nothing, on cutting-mat green, white (like the film), dark grey or a colour of your own. It is a setting of this computer, not of the project, and doesn't change the export.
- **Zoom:** scroll over the preview to zoom in where the pointer is, drag to move around, double-click (or **Fit**) to see the whole sheet again. **⤢** opens a big view over the screen; Esc closes it.
- **Name labels**, **Sheet outline**, **Mirror pieces** (for cutting from the back).
- **Clean curves** exports smooth Bézier curves with few nodes. **±** sets how far exported curves may stray from the unwrapped outline (default 0.1 mm); higher gives fewer, smoother nodes.
- **Roll** — cut from a roll: the sheet gets as long as the pieces need; Height is ignored.
- **Registration marks** — three print-and-cut marks in the corners; pieces keep clear of them.
- **Weeding boxes** — a cut box around each piece and the sheet, so the waste film comes off in strips. Where two boxes meet, the shared line is in the file once, so the knife doesn't cut it twice.
- **Test square** (on by default) — a 50 mm square cut with the pieces, in a free spot (top right first; on a roll it makes the roll longer if needed). Measure it after cutting: it must be exactly 50 mm. If not, the cutter software read the file at the wrong scale; the check below says what each wrong size means.
- **Download SVG** or **DXF**. Cut lines are on a `cut` layer in millimetres; labels, the sheet outline, registration marks and weeding boxes are on their own layers so you can hide or use them in the cutter software.
- **Check before cutting:** every download (SVG, DXF, Print PNG and PDF) first checks exactly what goes into the file; **Check** next to DXF shows the same report without downloading. If it finds a problem, it opens before anything is saved, with **Show** beside each finding to zoom the sheet to it:
  - *Problems* (the cut would go wrong): a stretch of line that would be cut twice (through the liner), pieces lying on each other, a hole crossing its outline, an outline crossing itself, a broken path, a piece past the edge of the sheet or on a registration mark, a weeding line running through a piece.
  - *Check* (probably not what you meant): a decal left out because it is hidden, not closed or could not be unwrapped; two pieces of exactly the same size and shape from different decals (a copy meant to go?); pieces closer than 1 mm; no room for the test square.
  - *Film* hints, which don't stop the download: strips narrower than the film's **Narrowest strip**, inside corners tighter than its **Inside corner r**, holes too small to weed, and stretch along a cut edge above half the film's limit (stretched edges shrink back and lift).
  - It also says the size the sheet must have in your cutter software, and a table for the test square: 37.5 mm means the file was read at 72 dpi (set the import to 96 dpi or use the DXF), 66.7 mm the other way round, 46.9 or 53.3 mm at 90 dpi, 13.2 mm with the millimetres ignored, 500 or 1270 mm a DXF read as centimetres or inches, and half a millimetre or so off the cutter's own feed calibration.
  - With Layout *By hand*, **Arrange the sheet** packs the pieces again. After the download the note under the buttons says what the check found.

The preview shows the sheet size, the number of pieces, how much of the film is used and the area. With **Stretch** on, the flat pieces are coloured by stretch too.

If a piece is larger than the sheet, increase the sheet or split the decal.

### Pieces on the sheet
FitFlat lays the pieces out by itself: each is turned so the box around it is as small as possible (long side across), then they are packed in rows. Several orders and lying/standing turns are tried, and the layout that needs the least film wins. To turn a piece yourself, select its decal (click it on the sheet or in the list): under the preview, **↔** lays it flat (long side across) and **↕** stands it up, and it stays that way when the sheet is packed; **⟲ 90°** / **⟳ 90°** turn it, the **°** box takes any angle (arrow keys: 1°, Shift: 15°), and **Auto** gives the turn back to FitFlat (which may then stand it up if that packs better). A mirrored decal's other piece turns the opposite way, so both stay mirror images. The turn is saved with the project and can be undone.

### Layout: automatic or by hand
**Layout** in the Sheet settings: **Auto** (the default) packs the pieces as described above. **By hand** keeps every piece where you put it: drag the pieces on the sheet (Shift: 5 mm steps); new pieces start where packing would put them. **Arrange** packs them again (in By hand they then stay there, ready to move). The cut file and the print file use the same layout.

### Images on decals (printing)
A decal can carry an image (PNG, JPEG or WebP) or vector artwork (SVG: text, logos, shapes with fill and outline) that is printed on the film. Select the decal, open the Sheet tab, and click **Add image…** in the piece panel.

- **Vector artwork (SVG)** stays vector: it is distorted the same way as an image, so it looks right on the frame, and the Print PDF has it as sharp vector shapes. A logo, lettering or an image with see-through parts starts as big as fits inside the piece, along it; a photo starts covering the piece. **Fit inside** puts it back to that size at any time.

- **On the model** (the default): the image lies on the model true to size and shape, like a sticker. FitFlat lays out the decal's surface once more without film tension or cuts and puts the image there, then carries it over onto the film's flat piece. The print comes out pre-distorted, so on the frame the image looks undistorted, also across cuts and petals.
- **As printed:** the image goes onto the flat piece exactly as it is printed. The model then shows how the film's stretch bends it, and cuts and petals interrupt it.
- **From view:** the image is shone onto the model from the current view, like a projector. It looks right from that angle; the print is pre-distorted to match. Parts of the piece facing away from the view get none.
- **Adjust:** drag the image (over the model, or on the sheet for As printed), **Alt + scroll** sizes it, **Ctrl + scroll** turns it (Shift: bigger steps). With From view, turning the view moves the projector until you click Adjust again. **Cover** sizes the image to cover the whole piece and its bleed, upright as you see the model. Width and turn can also be typed in.
- **Mirrored decals:** the other side gets the image too. By default it reads the right way round (text and logos); tick **Exact mirror on the other side** for a true mirror image.
- **Replace…** swaps the image and keeps the placement; **Remove** takes it off.

### Print files
- **Bleed:** how far each piece's image runs on past its cut line (2 mm to start with), so a slightly off cut never shows a white edge.
- **DPI:** the print resolution (300 to start with). A very large sheet is saved at a lower DPI if the computer can't hold it at full size; FitFlat says so.
- **Print PNG:** the sheet with each piece's image and bleed, at print size, with the resolution written into the file. **Cut lines in PNG** draws the cut lines in thin magenta for checking.
- **Print PDF:** each sheet a page at real size, the print as an image, and the cut lines as a vector path in the spot colour **CutContour**, which print-and-cut software (RIPs) reads as the cut.
- **Registration marks** (Sheet settings) are printed too, in the same places as in the cut file, so a print-and-cut machine finds the sheet. The print and the SVG cut file share one layout and line up.
- With **Mirror pieces** on, the print is mirrored with the pieces (for printing on the back of clear film).

### Film
Pick your film in **Film**: PPF gloss, PPF matte, thick bike PPF (9–10 mil), extra-thick tape (12–15 mil), cast vinyl, calendered vinyl, or Custom. Under the list, a card shows what the makers publish for that kind of film (thickness, elongation at break, shrinkage, heat, notes), with links to the data sheets and bulletins it comes from (XPEL, 3M, Avery Dennison, ORAFOL, RideWrap, invisiFRAME).

Each preset sets:
- **Max stretch** — where the stretch colours turn red, the badges warn and relief cuts are suggested. Makers allow much more during an install on complex areas (3M: not more than 15 % for its Protection Wrap Film; Avery: under 10 % for its PVC protection film), but a pre-cut piece must land on its line, so the presets stay well below that: 4 % for gloss PPF, 3 % for matte and thick PPF and cast vinyl, 2 % for extra-thick tape, 1.5 % for calendered vinyl.
- **Along the cut edge**, half of Max stretch counts: 3M says stretching film at the edges should be avoided, because stretched edges shrink back and lift. The check before downloading points out edges above that.
- **Narrowest strip** and **Inside corner r** — the narrowest strip and the tightest inside corner the film takes. For vinyl they are 3M's recommended minimum cutting sizes (wrap film with air-release adhesive: 6.35 mm and 3.18 mm; thin vinyl on a paper liner: 1.02 mm and 0.61 mm). Makers publish none for PPF, so for PPF they are FitFlat's starting points (3 mm and 1.5 mm, more for thicker film). The check before downloading uses them.
- **Pull film tight** — on for PPF and cast vinyl, off for calendered vinyl, which keeps a memory and lifts the most when stretched (3M).

Changing a number makes the preset *Custom*. All of these are starting points; check your film's data sheet.

The **outline is never longer than on the frame.** Film that is too long at the edge would wrinkle, so where the frame bulges the edge keeps its true length and the extra film shows up as excess (blue), the place for a V-notch: its base is the film that comes out. Where the frame is saddle-shaped, the edge may come out a little shorter than the frame, within the film's stretch limit, and the installer stretches it to the line (red at the edge instead of false blue inside). With **Pull film tight** off, the outline keeps exactly its true length everywhere.

**Pull film tight** (on by default) unwraps the way an installer applies film: where the frame curves, the cut piece may come out a little smaller than the surface (up to 60% of Max stretch), never bigger. The curve then goes into tension, which the film handles, instead of extra film that wrinkles. Straight tubes stay true to size. Turn it off for exact sizes everywhere.

### Sizes (grading)
For frames built from a geometry preset or chart with several sizes, **Sizes** lists them. Draw the decals once on one size; they are moved onto the other sizes along each tube — **keeping the gap to the nearer tube end** (decals stay put at the joints) or **scaling with the tube length**. **Show size** loads another size with the decals moved onto it. **Download all sizes** unwraps the decals on every ticked size and saves one SVG with a labelled block per size, or **one file per size**.

---

## 13. Saving projects

Your work is kept **in this browser** (on this computer). The project name in the top bar shows a dot while there are unsaved changes; click it to open **Projects**.

- **Save** (Ctrl+S): the first time it asks for a name, then for the **folder** to keep the project in (your computer's own folder window). It writes *name*.fitflat.json there, and every later Save updates that file, without asking again. **Save to another folder…** (in the Save menu) picks a new folder for it; **Save as a new project** asks for a name and a folder again. **Rename…** renames the file in its folder too. A copy also stays under Projects. (Firefox and Safari have no folder window: there Save keeps the project under Projects, and **Download** gives you the file.)
- **Projects** lists your saved projects with a picture, the frame and the number of decals. Search and sort them; **Open**, **Rename**, **Duplicate**, **Download** (a `.json` file) or **Delete**.
- **Autosave**: a copy is saved as *Last session* about two seconds after every change, when you switch away from the tab or close it, and every half minute. After a reload or a crash FitFlat offers it straight away: **Restore** brings it back (it also stays in Projects). Reloading or closing the tab with unsaved changes makes the browser ask first (*Leave site?*), and right-clicking in FitFlat no longer opens the browser menu with its *Reload*.
- **Starting points** are a frame with the decals you always use on it (for example one bike model). **Save current as starting point**, then **New from it** opens a copy as a new project; the starting point itself never changes.
- **Decal templates** are single decals saved with *Save to library* in the Decal panel. **Place** one on any frame like SVG artwork: move over the model, click, adjust, Apply. **Download** saves one template as an SVG file in mm, **Download all** saves them all in one file, and **Add from files…** loads SVG files (each with closed outlines, in mm) or such a file.
- **Templates folder…** (in the Decal templates tab) loads and keeps templates in a folder of their own, for example a shared folder on the company network, separate from where your projects are. Every template there is one SVG file, and any SVG you copy into that folder shows up as a template. **Stop using this folder** goes back to keeping templates with your projects.
- **Unwraps are kept in the project.** Opening a project (or a downloaded `.json`) shows every decal unwrapped at once, without working them out again. Only when the frame or the app's unwrapping has changed since are they unwrapped again.
- **Open** in the top bar still opens files: models (.glb, .obj, .stl, .fbx, .ply, .3mf, .dae, point clouds, .blend), projects (.json) and SVG artwork.

Browser storage belongs to this browser on this computer. To move work to another computer, or as a backup, use **Download** and open the file there.

### Keeping projects in a folder

On first use FitFlat asks where to keep your projects: **Choose a folder…** or **Keep in this browser**. Change it any time in **Settings → Projects**, or in **Projects** with **Use a folder…** / **Change folder…**.

By default everything stays in the browser. In **Projects**, **Use a folder…** keeps projects, starting points and decal templates as files in a folder you choose instead: on your disk, on a USB stick or on a company network drive.

- Each project is one `.fitflat.json` file named after the project; it also opens with **Open**. Starting points go into a *Starting points* subfolder, the last session into *Autosave*, decal templates into *FitFlat templates.json*.
- Rename, duplicate and delete in Projects change the files in the folder.
- **Copy browser projects here** copies what you saved in the browser into the folder. **Use this browser** switches back; the folder stays as it is.
- The browser asks once for permission to use the folder. After a restart it may ask again: open Projects and click **Reconnect**.
- Folders work in Chrome and Edge. Firefox and Safari keep projects in the browser; use Download and Open there.

---

## 14. Panels and language

- Every panel has a **grip** (⋮⋮) and a **pin**. Drag a panel anywhere; drop it near an edge or a corner to pin it there. The pin button frees a pinned panel or pins a floating one to the nearest edge.
- Panels never overlap: a panel that is in the way moves aside. Drop a panel next to another one and it snaps to it, so you can stack panels.
- Every panel has a **turn** button to switch between a row and a column, and a **collapse** button (⌄) that folds it down to its name; click it again to open the panel.
- Pinned to the left or right edge, a panel stands as a column; pinned to the top or bottom, it lies along a row (unless you turned it yourself).
- **Layout** in the top bar switches between panel arrangements: *Drawing*, *Editing* and *Clean*. Arrange the panels as you like and choose *Keep current…* to store that arrangement in the layout shown.
- **Reset panels** (in the View panel) puts everything back. Your layout is remembered.
- **EN | DE** switches the language. German browsers start in German.

---

## 15. Keyboard shortcuts

| Key | Action |
|---|---|
| D / V / K / A | Draw / Edit / Cut / Area |
| Ctrl+Z / Ctrl+Shift+Z (Ctrl+Y) | Undo / redo |
| Enter | Close shape · apply cut · apply placement |
| Esc | Stop drawing · clear cut line · stop unwrapping · cancel |
| Backspace / Delete | Delete selected points · with no points selected, the selected decal · remove last cut-line or outline point |
| Ctrl+A | Select all points of the decal |
| Ctrl+D | Duplicate the selected decal |
| M | Merge selected points |
| S | Straighten the line from the first selected point to the last |
| F | Zoom to selection |
| L | Live unwrap on / off |
| U or Shift+Space | Unwrap changed decals (when Live unwrap is off) |
| Arrow keys (Shift) | Nudge selected points |
| X / Y / Z (while dragging) | Lock the move to an axis |
| Ctrl + scroll / Alt + scroll | Turn / size the decal or selection (Shift: bigger steps) |
| Alt + scroll / drag (nothing selected in Edit) | Precision: zoom, turn and slide the view at a fifth of the speed |
| T | Cut: cut through on/off |
| J | Mirror: seam snap on/off |
| 1 … 3 | Panels: Decal, Sheet, View |
| Alt+1 / 3 / 7 or Numpad 1 / 3 / 7 | Right / front / top view (Ctrl: left / back / bottom) |
| Alt+4 / 6, 8 / 2 or Numpad | Turn / tilt the view by 45° |
| Alt+5 or Numpad 5 | Perspective / ortho |
| Tab (hold) | Glass style: pie menu of the panels and tools; a quick tap goes back to the last panel |
| ` (hold) | Glass style: pie menu of the views |
| 0 (Home) | Fit the frame |
| G | Grid on/off |
| Alt+Z | Frame see-through on/off |
| R, [ , ] | SVG placement: rotate, smaller, larger |
| Space + drag | Turn the view (also over the model) |

On a Mac use ⌘ instead of Ctrl.

**Your own shortcuts:** **Help › Keyboard shortcuts** (or **Settings › Shortcuts › Change…**) lists every key. Click a key, then press the one you want (Esc keeps the old one). A key that is already used for something else is refused, with a note saying for what; give that one another key first. The new key replaces the built-in one, and Shift still works with it where the action uses Shift (such as R / Shift R). Keys for placing artwork, the Cut tool and the notch tool only apply there, so they can share keys with each other. ↺ next to a key brings back the built-in one, **Reset all** all of them. Mouse gestures, the arrows, Enter, Esc and Delete keep their jobs. Your keys are kept in this browser.

---

## 16. Tips and troubleshooting

- **"The outline jumps onto a separate part of the model"** — keep each decal on one connected surface (one tube).
- **"This shape wraps all the way around a tube"** — leave a small gap so the film can lie flat.
- **High stretch (red)** — turn on *Stretch* to see where relief cuts belong, press *Relief cuts* in the list, make the decal narrower around the tube, or split it with the Cut tool.
- **Model looks tiny or huge, or zooming feels wrong** — the unit is wrong. Choose the right one in *Model units* (top bar) or open the model again.
- **Too many points** — use *Simplify*. For the export, raise the **±** tolerance under *Clean curves*.
- **Can't click a decal because another one is on top** — lock the one in the way.
- **Draw on the far side** — make the frame see-through (Alt+Z), or turn the view.
- The tool runs fully in your browser; nothing is uploaded.

---

© 2026 Maksym Soldatkin. All rights reserved. FitFlat may be used only with a valid licence or written permission; see the [terms of use](https://fitflat.app/terms/).
