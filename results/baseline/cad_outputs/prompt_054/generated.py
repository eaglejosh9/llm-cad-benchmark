OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_054/output.stl"

import cadquery as cq

# Calculate the base area of the cuboid
base_area = 40.0  # in mm^2
height = 10000.0  # in mm (10m)

# Calculate the side lengths of the base rectangle
side_a = 8.0  # in mm
side_b = 5.0  # in mm

# Create the cuboid
result = cq.Workplane("XY").box(side_a, side_b, height)

cq.exporters.export(result, OUTPUT_STL)
