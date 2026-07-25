OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_055/output.stl"

import cadquery as cq

# Define the dimensions of a single rectangular sheet
length = 10.0  # mm
width = 5.0    # mm
height = 6.0   # mm

# Calculate the number of sheets needed to achieve the total volume of 300 mm^3
total_volume = length * width * height
num_sheets = 300 / total_volume

# Since we need three identical sheets, adjust the height accordingly
sheet_height = height * num_sheets / 3

# Create a single rectangular sheet
sheet = cq.Workplane("XY").box(length, width, sheet_height)

# Create three identical sheets and arrange them vertically
result = (
    sheet
    .union(sheet.translate((0, 0, sheet_height)))
    .union(sheet.translate((0, 0, 2 * sheet_height)))
)

cq.exporters.export(result, OUTPUT_STL)
