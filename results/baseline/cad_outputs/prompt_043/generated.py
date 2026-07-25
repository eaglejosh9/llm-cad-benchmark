OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_043/output.stl"

import cadquery as cq

# Create a circular disc with a central hole and four smaller surrounding holes
disc_radius = 50
hole_radius = 10
small_hole_radius = 3
small_hole_distance = 20

# Create the main disc
result = cq.Workplane("XY").circle(disc_radius).extrude(1)

# Cut out the central hole
result = result.faces(">Z").workplane().circle(hole_radius).cutBlind(-1)

# Add four smaller holes around the central hole
for angle in range(0, 360, 90):
    result = (
        result.faces(">Z")
        .workplane()
        .transformed(offset=(small_hole_distance, small_hole_distance), rotate=(0, 0, angle))
        .circle(small_hole_radius)
        .cutBlind(-1)
    )

cq.exporters.export(result, OUTPUT_STL)
