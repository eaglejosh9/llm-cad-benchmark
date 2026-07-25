OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_009.stl"

import cadquery as cq

# Define dimensions
sheet_width = 10
sheet_height = 5
sheet_thickness = 2
spacing_between_sheets = 3

# Create one rectangular sheet
sheet = cq.Workplane("XY").box(sheet_width, sheet_height, sheet_thickness)

# Position the sheets vertically with equal spacing
result = (
    sheet
    .translate((0, 0, 0))  # First sheet at z=0
    .union(sheet.translate((0, 0, sheet_thickness + spacing_between_sheets)))  # Second sheet
    .union(sheet.translate((0, 0, 2 * (sheet_thickness + spacing_between_sheets))))  # Third sheet
)

# The final object is assigned to 'result'

cq.exporters.export(result, OUTPUT_STL)
