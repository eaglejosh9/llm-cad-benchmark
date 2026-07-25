OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_039/output.stl"

import cadquery as cq

# Create the main body of the camera
body = (
    cq.Workplane("XY")
    .box(50, 30, 20)
    .edges("|Z")
    .fillet(5)
)

# Create the lens
lens = (
    cq.Workplane("XY", origin=(0, 0, 10))
    .cylinder(radius=15, height=10)
    .translate((0, 0, -5))
)

# Create the viewfinder
viewfinder = (
    cq.Workplane("XY", origin=(-20, 0, 10))
    .box(10, 30, 5)
    .edges("|Z")
    .fillet(1)
)

# Combine all parts
result = body.union(lens).union(viewfinder)

cq.exporters.export(result, OUTPUT_STL)
