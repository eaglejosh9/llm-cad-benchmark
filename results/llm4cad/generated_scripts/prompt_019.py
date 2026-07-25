OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_019.stl"

import cadquery as cq

# Define the dimensions of the hexagonal prism
hex_side_length = 10.0  # Length of one side of the hexagon
height = 50.0           # Height of the prism

# Create a hexagonal cross-section
hexagon = cq.Workplane("XY").polygon(6, hex_side_length)

# Extrude the hexagonal cross-section to form a prism
prism = hexagon.extrude(height)

# Hollow out the center by creating a smaller hexagonal prism and subtracting it
hollow_radius_ratio = 0.5  # Ratio of the hollow radius to the outer radius
hollow_side_length = hex_side_length * hollow_radius_ratio

# Create the hollow hexagonal cross-section
hollow_hexagon = cq.Workplane("XY").polygon(6, hollow_side_length)

# Extrude the hollow hexagonal cross-section
hollow_prism = hollow_hexagon.extrude(height)

# Subtract the hollow prism from the solid prism to create the hollow center
result = prism.cut(hollow_prism)

cq.exporters.export(result, OUTPUT_STL)
