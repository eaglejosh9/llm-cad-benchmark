OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_028.stl"

import cadquery as cq

# Define dimensions
length = 100
width = 50
height = 30
wall_thickness = 5
hole_diameter = 20
protrusion_length = 10

# Create the outer box
outer_box = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Create the inner hollow part
inner_hollow = (
    cq.Workplane("XY")
    .box(length - 2 * wall_thickness, width - 2 * wall_thickness, height - 2 * wall_thickness)
    .translate((wall_thickness, wall_thickness, wall_thickness))
)

# Create the central hole
central_hole = (
    cq.Workplane("XY")
    .circle(hole_diameter / 2)
    .extrude(height - 2 * wall_thickness)
    .translate((length / 2, width / 2, wall_thickness))
)

# Create side protrusions
protrusion_height = height - 2 * wall_thickness
protrusion_width = 5

left_protrusion = (
    cq.Workplane("XY")
    .box(protrusion_length, protrusion_width, protrusion_height)
    .translate((wall_thickness + protrusion_length / 2, width / 2, wall_thickness))
)

right_protrusion = (
    cq.Workplane("XY")
    .box(protrusion_length, protrusion_width, protrusion_height)
    .translate((length - (wall_thickness + protrusion_length / 2), width / 2, wall_thickness))
)

# Combine all parts
result = outer_box.cut(inner_hollow).cut(central_hole).add(left_protrusion).add(right_protrusion)

# The result is ready to be exported as an STL file using 

cq.exporters.export(result, OUTPUT_STL)
