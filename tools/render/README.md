# How the pictures and models were made

These are the working scripts, kept for reference. They are not a finished pipeline, and nothing here is needed to run or edit the atlas.

1. Download the [BodyParts3D](https://doi.org/10.18908/lsdba.nbdc00837-000) release 3.0 parts as STL files, with the parts list, from https://github.com/Kevin-Mattheus-Moerman/BodyParts3D.
2. `groups.py` sorts the parts into organs. `prep.py` simplifies them for rendering.
3. `web.py`, `webskin.py` and `addparts.py` write the light 3D models that the page loads.
4. `plates.py` and `new.py` render the close-ups in Blender (Cycles, through the `bpy` package), with help from `bl.py` and `proc.py`. `proc.py` also builds the parts modelled by hand.
5. `pins.py` converts the renders to WebP and writes `js/pins.js`.

Set `ATLAS_WORK` to your working folder. The scripts expect `anat/`, `atlas/` and `old/` inside it.
