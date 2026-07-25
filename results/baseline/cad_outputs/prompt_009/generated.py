OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_009/output.stl"

import cadquery as cq

# Define the dimensions of the rectangular sheets
width = 10
height = 5
thickness = 1

# Create a single rectangular sheet
sheet = cq.Workplane("XY").box(width, height, thickness)

# Define the spacing between the sheets
spacing = 2

# Combine three identical sheets placed vertically and evenly spaced
result = (
    sheet
    .union(sheet.translate((0, 0, height + spacing)))
    .union(sheet.translate((0, 0, 2 * (height + spacing))))
)

cq.exporters.export(result, OUTPUT_STL)
