# Two worked recipes: interior and exterior

Both come from the owner's Overdot build (`D:\coding\claude\blender\scripts\`). Paths below are relative to that folder. Both scripts `exec` `build_world.py` minus its `main()` call to reuse helpers, materials and render setup (`build_interior.py:21-22`, `build_outside.py:17-18`), and both end with a `--no-main` guard (`build_interior.py:421`, `build_outside.py:109`).

## Shared foundation (`build_world.py`)

| Piece | Evidence |
|---|---|
| Args after `--`: root, `--render`, `--views=a,b` | `:23-25`, `:1015-1016` |
| Clean scene each run, seeded randomness | `:58-59`, `:53` |
| `textured(name, tex, tint, normal_strength, flat_color)`: Poly Haven PBR, normal/rough as Non-Color, rough downscaled to 1k; `flat_color` keeps relief but replaces the grubby scan albedo with clean colour | `:189-224` |
| `flat(name, color, rough, metallic)` for paint, metal, glow | `:227-234` |
| `soften()`: angle-limited bevel (harden normals, arc miter) + weighted normal, applied | `:93-104` |
| `cyl_uv()` unrolls curved walls by arc length so normals do not streak; `cube_uv()` for boxes | `:107-137` |
| `boolean_diff()`: cutters in a temp collection, EXACT solver, then cutters deleted | `:352-362` |
| `round_outline()` / `cusped_outline()` arch shapes, extruded by `prism_xz()` | `:242-272` |
| Render: Cycles 96 samples + denoise, 1600x900, AgX "Punchy", HDRI world at 1.15, warm sun 4.5 with 1.2 degree angle | `:968-988` |
| Camera views as `(loc, target, lens)`, aimed with `to_track_quat("-Z","Y")` | `:1001-1025` |
| Export GLB: Draco level 6, WEBP q80, no lights or cameras; triangle count printed first | `:1058-1073` |

## Recipe A: exterior monument (`build_outside.py`)

**Structure.** One ring wall 15 m high (`:25`) with 16 round arches 5.2 m wide springing at 7.4 m (`:26`), cut radially. The ring is a custom annulus of 384 segments with no bevel pass, because bevel plus smooth over 512 segments streaked the v1 ring (`:31-63`); shading is `shade_smooth_by_angle(25 deg)` so facets blend while arch reveals stay crisp (`:59-61`). Court floor, sea bed displaced with Clouds noise (strength 1.6), amphitheatre terraces and plinths come from `build_f1` (`build_world.py:365-456`). Gateways are deleted after build (`:76-78`).

**Anchors.** `ARCH_k` empties sit on each opening, facing out to sea, with custom props `w`, `h`, `angle`; the web fills them with portal light (`:79-87`).

**Materials.** Five only (`:69-73`): plaster (white_plaster_rough_02, flat colour 0.92/0.90/0.87, normal 1.3), stucco floor, marble treads (tint, normal 0.5), oxide-red sill as the single accent, matte sea-green bed (rough 0.95).

**Lighting.** HDRI sky (kloofendal partly cloudy, 2k) plus one warm sun at 50 deg elevation, -35 deg azimuth (`build_world.py:976-988`). A 600 m preview water plane: transmission 0.88, IOR 1.33, roughness 0.03 (`:990-998`).

**Camera.** Approach at (0,-92,9) looking at ring centre z=15 with a 30 mm lens; aerial at 30 mm; inside views at 18 to 22 mm (`build_world.py:1008-1014`).

**Why it looks good.** One white material carrying strong normal relief reads as real lime plaster under a raking sun; repetition of 16 identical arches gives rhythm; a single saturated accent (oxide sill) against white and sea green; water reflection doubles the arcade; long lens from far away keeps verticals straight.

## Recipe B: interior sequence (`build_interior.py`)

**Structure.** Three rooms on the +Y axis (`:5-12`): HALL 22 x 18 m, 12.5 m high; GALLERY 10 x 40 m, 8.5 m high; CONTACT room offset to x=300 so only one is ever in frame (`:28-30`). Walls via `wall_x` / `wall_y`: a box, round-headed openings as `(centre, width, sill, spring)` tuples, boolean cut, weighted normals, box UV 3.5 (`:59-88`). Gallery barrel vault built in bmesh with a gap at the crown as a skylight, solidified 0.3 m (`:138-160`). Twelve marble stair treads with brass nosings, maths so the top tread meets the landing (`:108-118`). Props built procedurally: petal lounge chair (11 upholstered petals on an arc, splayed legs), marble side table, three hanging globe lamps, fluted wall of 0.36 m cylinders, round moon window (`:172-298`). Second chair is `chair.copy()` so the mesh exports once (`:280`).

**Anchors.** `CARD_k` (rz +-90 so local -Y faces the nave), `PORTAL`, `*_glow`, and camera path empties `CAM_nn`/`LOOK_nn` with `t` in 0..1 (`:165-169`, `:301-358`).

**Materials** (`:325-350`): the same plaster, with normal 1.3 for large walls and 0.45 for the close-up room so it reads as fine lime, not stucco; marble with flat colour and normal 0.12; floor marble with Coat 0.6 / coat roughness 0.08; trim marble Coat 0.8 / 0.05; brushed brass metallic rough 0.28; black iron; boucle from velour_velvet with normal 1.1; near-black still pool rough 0.03; emissive globes at strength 8.

**Lighting.** World HDRI from `setup_render`, sea plane removed indoors (`:383-384`). Four large warm-white AREA lights stand in for the portal and skylight glow the web renders live: 3 to 10 m size, 900 to 1800 W (`:386-394`). Daylight through real openings (arch to the sea, slot window, sky door) does the shaping.

**Camera.** Eye height 1.7 to 1.8 m; 16 mm for the hall establishing shot, 18 mm elsewhere (`:415`); each view targets one subject (stair, arch, pearl, card) (`:302-319`, `:399-407`).

**Why it looks good.** Big, soft area lights plus daylight through deep openings give gradual falloff on matte plaster; clear-coated marble floors pick up those openings as reflections; a near-monochrome warm-white palette with small brass and black iron accents; real-scale props (chair seat 0.37 m, table 0.5 m) make the rooms read huge; every frame has one focal object.

## Reuse checklist

1. Copy the shared helpers (or `scripts/scene_skeleton.py`), set `ROOT` from args.
2. Fetch textures and HDRI with `scripts/fetch_assets.py` (see `references/free-assets.md`).
3. Exterior: HDRI + one sun, long lens, one hero material, one accent. Interior: HDRI + 2 to 4 large area lights, 16 to 18 mm at 1.7 m, coat on floors.
4. Preview at 640 px / 32 samples, then the 96-sample 1600x900 pass the owner uses.
