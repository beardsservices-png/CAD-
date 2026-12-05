// examples.js — prebuilt drawings that ship with the app, used as worked
// tutorials. Each entry names the features it demonstrates so the Examples
// dialog can teach as well as load.
export const EXAMPLES = [
  {
    id: "covered-patio-plan",
    file: "examples/covered-patio-plan.json",
    name: "Covered Patio — 24 ft, 2/12 shed roof",
    blurb:
      "A complete real job: existing rock wall and house, four 4×4 posts, a doubled 2×6 beam " +
      "with staggered joints, 2×6 double joists, T&G pine ceiling, underlayment, skip boards, " +
      "snap-lock metal, trim and flashing, gutter, and an 18\" soffit.",
    teaches: [
      "Build steps — press ‹ › at the bottom right to assemble it one stage at a time",
      "Existing (reference only) — the house and rock wall are ghosted and never counted",
      "Materials — the button up top itemises everything, with hardware suggestions",
      "Layers — turn Ceiling, Roofing or Trim off to see what's underneath",
      "Labels — every piece is named, which is what makes the takeoff readable",
    ],
  },
  {
    id: "l-shaped-porch-windows",
    file: "examples/l-shaped-porch-windows.json",
    name: "Giles Porch — plan (overhead)",
    blurb:
      "Jesse & Doree Giles, Phase 3 porch enclosure. Overhead view of the stone-wall porch: a 58\" × 91\" open walkway (no door) at the wall corner, two windows split by a cedar mullion in the 65\" " +
      "front opening, and three on the 90\" long side.",
    teaches: [
      "Existing (reference only) — house, stone wall, posts and beam are ghosted and never counted",
      "Build steps — ‹ › shows the walkway trim, the mullion, then the windows",
      "3D Preview — windows sit on the cap at 37\" and stop at the beam",
    ],
  },
  {
    id: "l-shaped-porch-long-side",
    file: "examples/l-shaped-porch-long-side.json",
    name: "Giles Porch — long side (elevation)",
    blurb:
      "Jesse & Doree Giles, Phase 3 porch enclosure. The 90\" side seen from outside: three windows on the stone cap, and the triangle between the beam " +
      "and the roof framed in 2×4, wrapped in cedar and glazed with one layer of plexiglass.",
    teaches: [
      "Elevation view — canvas up is height, so this is how the wall will actually look",
      "Build steps — mullion, triangle framing, windows, then the triangle plexiglass",
      "Materials — itemises the framing, windows and plexiglass for this side",
    ],
  },
  {
    id: "collins-picket-fence-plan",
    file: "examples/collins-picket-fence-plan.json",
    name: "Collins Picket Fence — plan (overhead)",
    blurb:
      "Charlotte Collins, back-yard picket fence replacement, 3 ft tall, same footprint as the old fence: 38 ft across the back, " +
      "24 ft down each side, one 4 ft gate in the middle of the back run. 86 ft of run, 82 ft of fence plus the gate. " +
      "Hand framed on site from 2×4 rails and 6 ft pickets cut in half, 3½–4 in between pickets. Old fence line ghosted.",
    teaches: [
      "Existing (reference only) — the deck and the old fence line are ghosted and never counted",
      "Build steps — posts, then the sections, then the gate",
      "Materials — counts the posts, bays and gate for the materials list",
    ],
  },
  {
    id: "collins-picket-fence-back",
    file: "examples/collins-picket-fence-back.json",
    name: "Collins Picket Fence — back run (elevation)",
    blurb:
      "Charlotte Collins. The 38 ft back run seen from the yard: 3 ft pickets on two 2×4 rails, " +
      "posts every 67 in, and the 4 ft gate in the middle (three bays each side).",
    teaches: [
      "Elevation view — canvas up is height, so this is how the fence will actually look",
      "Build steps — posts, sections, then the gate",
    ],
  },
  {
    id: "backstop-plan",
    file: "examples/backstop-plan.json",
    name: "Range Backstop — plan (overhead)",
    blurb:
      "Shooting range backstop: four 8 ft railroad-tie sections, 8 courses (56 in) high, with dirt banked in front. " +
      "End sections angle forward 28°, the two middle sections kink back 6 in at the center joint (the M), " +
      "rebar through every course into the ground, kickers on the back at each joint and end.",
    teaches: [
      "Build steps — ‹ › shows the tie wall, then rebar and kickers, then the dirt",
      "Materials — counts the ties, rebar and kicker pieces",
      "3D Preview — the courses stack and the angled sections show",
    ],
  },
  {
    id: "backstop-rear",
    file: "examples/backstop-rear.json",
    name: "Range Backstop — rear view (elevation)",
    blurb:
      "The backstop seen from behind: eight courses of 7×9 ties per section, two rebar per section " +
      "(dashed where they are in the ground) and a kicker at each joint and end.",
    teaches: [
      "Elevation view — canvas up is height",
      "Materials — the tie count here is the shopping list",
    ],
  },
  {
    id: "backstop-section",
    file: "examples/backstop-section.json",
    name: "Range Backstop — side section",
    blurb:
      "Cut through the wall: dirt face sloping out from near the top of the ties, rebar through every course " +
      "into the ground, and a 45° kicker braced against the back.",
    teaches: [
      "Elevation view — shooter on the left, kicker on the right",
    ],
  },
  {
    id: "church-stairs-path-plan",
    file: "examples/church-stairs-path-plan.json",
    name: "Church Deck Stairs + Stepping Stones — plan (overhead)",
    blurb: "Dennis Church (23 Nov 2026, from photos): 4 ft wide stairs off the end of the deck built to match the stairs on the other side, 7 risers about 7 1/8 in, rails both sides, set on a hidden concrete footing; then 11 stamped rounds, each 3 ft 6 in, almost touching in an S, about 40 ft to the pea gravel garden.",
    teaches: ["Circles for round pours (area per round in the panel)", "Stringers dashed under the treads", "Existing deck, rail and garden ghosted"],
  },
  {
    id: "church-stairs-path-side",
    file: "examples/church-stairs-path-side.json",
    name: "Church Deck Stairs + Stepping Stones — side view (elevation)",
    blurb: "Dennis Church: side view of the deck stairs. 50 in rise (from photos) in 7 risers, 6 treads of 10 1/2 in, cut 2x12 stringer hung on the rim and seated on a hidden concrete footing, guard 36 in over the nosings with a brown 2x6 cap; the 3 ft 6 in rounds 4 in thick, about 1 in above the grass.",
    teaches: ["A cut stringer drawn as one polygon", "Rake rails as slanted polygons", "Elevation: up is negative"],
  },
  {
    id: "seger-steps-a-plan",
    file: "examples/seger-steps-a-plan.json",
    name: "Seger Front Steps - as poured 19 Nov, concrete record — plan (overhead)",
    blurb: "John Seger front steps as formed (19 Nov): three 8 in step-downs. 72 x 36 upper landing 1 in below the door, 12 in middle step, lower landing 8 in up running 12 in past the old slab at the front and on the window side. Old slab, little landing and brick steps stay under the pour (ghosted). The railing is in the railing (steel) drawings; the upper landing really runs to the window edge.",
    teaches: ["Existing (reference only) is ghosted", "3D Preview shows the four 6 in levels"],
  },
  {
    id: "seger-steps-a-front",
    file: "examples/seger-steps-a-front.json",
    name: "Seger Front Steps - as poured 19 Nov, concrete record — front view (elevation)",
    blurb: "John Seger front steps as formed (19 Nov): three 8 in step-downs. 72 x 36 upper landing 1 in below the door, 12 in middle step, lower landing 8 in up running 12 in past the old slab at the front and on the window side. Old slab, little landing and brick steps stay under the pour (ghosted). The railing is in the railing (steel) drawings; the upper landing really runs to the window edge.",
    teaches: ["Existing (reference only) is ghosted", "3D Preview shows the three 8 in levels"],
  },
  {
    id: "seger-railing-plan",
    file: "examples/seger-railing-plan.json",
    name: "Seger Front Steps A - railing (steel) — plan (overhead)",
    blurb: "John Seger front steps railing (3 Dec 2026): RELIABILT black sand steel, 36 in rail kits on brackets, five 2 x 2 in x 3 ft posts surface-mounted to the new concrete, nothing on the house. Window side: a level panel on the upper landing from the house end (P0) to P1, a stair panel down the step-down (P1 to P2), a level panel to the corner (P3); front: one full 6 ft panel to P4, garage end left open.",
    teaches: ["Build steps: posts first, then the panels", "Existing (reference only): the poured steps are ghosted"],
  },
  {
    id: "seger-railing-front",
    file: "examples/seger-railing-front.json",
    name: "Seger Front Steps A - railing (steel) — front view (elevation)",
    blurb: "John Seger front steps railing (3 Dec 2026): RELIABILT black sand steel, 36 in rail kits on brackets, five 2 x 2 in x 3 ft posts surface-mounted to the new concrete, nothing on the house. Window side: a level panel on the upper landing from the house end (P0) to P1, a stair panel down the step-down (P1 to P2), a level panel to the corner (P3); front: one full 6 ft panel to P4, garage end left open.",
    teaches: ["Build steps: posts first, then the panels", "Existing (reference only): the poured steps are ghosted"],
  },
  {
    id: "seger-railing-side",
    file: "examples/seger-railing-side.json",
    name: "Seger Front Steps A - railing (steel) — window side (elevation)",
    blurb: "John Seger front steps railing (3 Dec 2026): RELIABILT black sand steel, 36 in rail kits on brackets, five 2 x 2 in x 3 ft posts surface-mounted to the new concrete, nothing on the house. Window side: a level panel on the upper landing from the house end (P0) to P1, a stair panel down the step-down (P1 to P2), a level panel to the corner (P3); front: one full 6 ft panel to P4, garage end left open.",
    teaches: ["Build steps: posts first, then the panels", "Existing (reference only): the poured steps are ghosted"],
  },
  {
    id: "giles-transom-windows-elevation",
    file: "examples/giles-transom-windows-elevation.json",
    name: "Giles Porch — transom windows (elevation)",
    blurb:
      "Jesse & Doree Giles, Phase 3 porch enclosure. Three hinged transom windows above the beam, over the walkway and the two front windows: " +
      "cedar picture frames with 1/4\" plexiglass clamped between, bottom hinges, gas struts and a pole-operated quarter-turn latch. " +
      "Bay widths are estimated from a photo.",
    teaches: [
      "Existing (reference only) — beam, posts, rafters and the windows below are ghosted",
      "Build steps — cedar frames, plexiglass, then hinges, struts and latch",
      "Materials — counts the trim pieces, glazing and hardware for the three units",
    ],
  },
  {
    id: "firewood-shed-8x4-plan",
    file: "examples/firewood-shed-8x4-plan.json",
    name: "Firewood Shed 8x4 — plan (overhead)",
    blurb: "Open-sided firewood shed, 8 ft x 4 ft, loaded from both long sides. Pressure-treated on three 4x6 skids laid flat on asphalt, slatted 2x6 floor, six 4x4 posts with doubled 2x6 beams and 45 degree knee braces, five site-built 2x4 trusses at 6/12, purlins and ribbed metal. Slatted gable ends for airflow. Optional centre divider with a kindling shelf on its own layer.",
    teaches: ["Build steps: skids and floor frame, floor, posts and braces, trusses, roof, end slats, optional divider", "3D View: the whole shed in 3D, sloped rafters and roof included", "Layers: hide OPTIONAL divider + shelf to drop it; hide the roof to see the framing"],
  },
  {
    id: "firewood-shed-8x4-side",
    file: "examples/firewood-shed-8x4-side.json",
    name: "Firewood Shed 8x4 — side (elevation)",
    blurb: "Open-sided firewood shed, 8 ft x 4 ft, loaded from both long sides. Pressure-treated on three 4x6 skids laid flat on asphalt, slatted 2x6 floor, six 4x4 posts with doubled 2x6 beams and 45 degree knee braces, five site-built 2x4 trusses at 6/12, purlins and ribbed metal. Slatted gable ends for airflow. Optional centre divider with a kindling shelf on its own layer.",
    teaches: ["Elevation: the open long side with its two bays, knee braces and the roof edge", "Materials: the full takeoff (every view carries the whole shed)", "Build steps play back the same order as the plan"],
  },
  {
    id: "firewood-shed-8x4-end",
    file: "examples/firewood-shed-8x4-end.json",
    name: "Firewood Shed 8x4 — end (elevation)",
    blurb: "Open-sided firewood shed, 8 ft x 4 ft, loaded from both long sides. Pressure-treated on three 4x6 skids laid flat on asphalt, slatted 2x6 floor, six 4x4 posts with doubled 2x6 beams and 45 degree knee braces, five site-built 2x4 trusses at 6/12, purlins and ribbed metal. Slatted gable ends for airflow. Optional centre divider with a kindling shelf on its own layer.",
    teaches: ["Elevation: the slatted gable end, 6/12 pitch, 12 in eave overhangs, skids on the asphalt line", "Gable slats are cut to the roof line", "3D View: the roof panels, purlins and trusses in place"],
  },
];
