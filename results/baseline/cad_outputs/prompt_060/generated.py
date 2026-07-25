OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_060/output.stl"

import cadquery as cq

# Define dimensions
length = 50
width = 20
height = 10
large_hole_radius = 8
small_hole_radius = 4
large_hole_offset = 10
small_hole_offset = 30

# Create the teardrop shape
teardrop = (
    cq.Workplane("XY")
    .ellipse(width, height)
    .revolve(axisStart=(0, 0, 0), axisEnd=(0, 0, 1))
)

# Add large hole near the broader end
teardrop = (
    teardrop
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .moveTo(large_hole_offset, 0)
    .circle(large_hole_radius)
    .cutThruAll()
)

# Add small hole near the narrower end
teardrop = (
    teardrop
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .moveTo(-small_hole_offset, 0)
    .circle(small_hole_radius)
    .cutThruAll()
)

result = teardrop

cq.exporters.export(result, OUTPUT_STL)
