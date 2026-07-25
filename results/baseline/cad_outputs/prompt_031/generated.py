OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_031/output.stl"

import cadquery as cq

# Define dimensions
block_length = 100
block_width = 50
block_height = 30
plate_thickness = 2
num_plates = 10
plate_spacing = (block_height - plate_thickness * num_plates) / (num_plates + 1)

# Create the base block
result = cq.Workplane("XY").box(block_length, block_width, block_height)

# Add parallel plates extending from one side
for i in range(num_plates):
    z_position = plate_spacing * (i + 1) + plate_thickness * i
    result = result.union(
        cq.Workplane("XY")
        .rect(block_length, plate_thickness)
        .extrude(-block_width / 2)
        .translate((0, block_width / 2, z_position))
    )

# Final object named 'result'

cq.exporters.export(result, OUTPUT_STL)
