OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_072.stl"

import cadquery as cq

# Parameters
pressure = 1.0  # Internal pressure in MPa
allowable_stress = 100.0  # Allowable stress in MPa
thickness = 1.0  # Thickness of the cylinder wall in mm

# Calculate minimum diameter using the hoop stress formula
# σ_h = Pd / (2t)
# Rearranging for d: d = 2σ_ht / P
min_diameter = (2 * allowable_stress * thickness) / pressure

# Create the cylinder
result = (
    cq.Workplane("XY")
    .circle(min_diameter / 2)
    .extrude(10.0)  # Extruding to a height of 10 mm for demonstration
)

# The result is assigned to the variable 'result'

cq.exporters.export(result, OUTPUT_STL)
