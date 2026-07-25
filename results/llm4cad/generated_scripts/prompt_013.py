OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_013.stl"

import cadquery as cq

# Define dimensions
width = 10
height = 20
thickness = 3

# Create the vertical bar
vertical_bar = (
    cq.Workplane("XY")
    .box(width, thickness, height)
)

# Create the top horizontal bar
top_horizontal_bar = (
    cq.Workplane("XY", origin=(width / 2, width / 2, height))
    .box(width, width, thickness)
)

# Combine the vertical and horizontal bars to form the inverted T-shape
result = vertical_bar.union(top_horizontal_bar)

# The result is now ready for export as an STL file

cq.exporters.export(result, OUTPUT_STL)
