OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_073.stl"

import cadquery as cq

# Define parameters
diameter = 100  # Diameter of the cylinder in mm
height = 500    # Height of the cylinder in mm
material_yield_strength = 250  # Yield strength of the material in MPa (example for steel)

# Calculate required wall thickness based on yield strength and safety factor
safety_factor = 1.5
required_stress = 10  # Required stress to withstand in MPa
wall_thickness = (material_yield_strength / safety_factor - required_stress) * diameter / (2 * material_yield_strength)

# Ensure the calculated wall thickness is not less than a minimum value
min_wall_thickness = 2  # Minimum wall thickness in mm
if wall_thickness < min_wall_thickness:
    wall_thickness = min_wall_thickness

# Create the cylinder with the calculated wall thickness
result = (
    cq.Workplane("XY")
    .circle(diameter / 2 - wall_thickness)
    .extrude(height)
)

# The result is now a CadQuery object representing the optimized metal cylinder pillar

cq.exporters.export(result, OUTPUT_STL)
