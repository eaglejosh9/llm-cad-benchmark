OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_055.stl"

import cadquery as cq

# Dimensions of each sheet
length = 10  # mm
width = 10   # mm
thickness = 1  # mm

# Create a single rectangular sheet
sheet = cq.Workplane("XY").box(length, width, thickness)

# Stack three sheets vertically with equal spacing
result = (
    sheet
    .union(sheet.translate((0, 0, thickness + 1)))  # Second sheet
    .union(sheet.translate((0, 0, 2 * (thickness + 1))))  # Third sheet
)

# The final object is assigned to the variable 'result'

cq.exporters.export(result, OUTPUT_STL)
