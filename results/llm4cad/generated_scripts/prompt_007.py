OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_007.stl"

import cadquery as cq

# Define dimensions
base_length = 100  # Length of the square base
base_width = 100   # Width of the square base
cylinder_radius = 20  # Radius of each cylinder
cylinder_height = 50  # Height of each cylinder

# Create a workplane at the origin
wp = cq.Workplane("XY")

# Define positions for the cylinders
positions = [
    (base_length / 4, base_width / 4),          # Top-left corner
    (base_length * 3 / 4, base_width / 4),       # Top-right corner
    (base_length / 4, base_width * 3 / 4),      # Bottom-left corner
    (base_length * 3 / 4, base_width * 3 / 4)   # Bottom-right corner
]

# Create the cylinders and combine them into a single object
result = cq.Workplane("XY").box(base_length, base_width, 1)  # Base plate
for pos in positions:
    result = result.union(
        cq.Workplane("XY")
        .center(pos[0], pos[1])
        .cylinder(cylinder_radius, cylinder_height)
    )

# The final object is now stored in the variable 'result'

cq.exporters.export(result, OUTPUT_STL)
