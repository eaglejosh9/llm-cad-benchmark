OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_039.stl"

import cadquery as cq

# Define dimensions
body_length = 50
body_width = 30
body_height = 20
lens_diameter = 15
lens_thickness = 5
viewfinder_size = 8

# Create the camera body
camera_body = (
    cq.Workplane("XY")
    .box(body_length, body_width, body_height)
)

# Create the lens
lens = (
    cq.Workplane("XY", origin=(0, 0, body_height))
    .cylinder(lens_diameter / 2, lens_thickness)
)

# Create the viewfinder
viewfinder = (
    cq.Workplane("XY", origin=(-body_length / 4, -body_width / 4, body_height + lens_thickness))
    .box(viewfinder_size, viewfinder_size, viewfinder_size)
)

# Combine all parts into one assembly
result = camera_body.union(lens).union(viewfinder)

cq.exporters.export(result, OUTPUT_STL)
