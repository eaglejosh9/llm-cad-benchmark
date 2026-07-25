OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_028/output.stl"

import cadquery as cq

# Define dimensions
outer_length = 100
outer_width = 50
outer_height = 30
inner_length = 80
inner_width = 30
inner_height = 20
hole_diameter = 10
protrusion_length = 10
protrusion_width = 5
protrusion_height = 10

# Create the outer rectangular prism
outer_prism = cq.Workplane("XY").box(outer_length, outer_width, outer_height)

# Create the inner block with a central hole
inner_block = (
    cq.Workplane("XY")
    .box(inner_length, inner_width, inner_height)
    .faces(">Z")
    .circle(hole_diameter / 2)
    .cutThruAll()
)

# Create side protrusions
protrusion_left = (
    cq.Workplane("YZ")
    .rect(protrusion_width, outer_height)
    .extrude(protrusion_length)
    .translate((-outer_length / 2 - protrusion_length / 2, 0, inner_height / 2))
)

protrusion_right = (
    cq.Workplane("YZ")
    .rect(protrusion_width, outer_height)
    .extrude(protrusion_length)
    .translate((outer_length / 2 + protrusion_length / 2, 0, inner_height / 2))
)

# Combine all parts
result = (
    outer_prism
    .cut(inner_block)
    .union(protrusion_left)
    .union(protrusion_right)
)

cq.exporters.export(result, OUTPUT_STL)
