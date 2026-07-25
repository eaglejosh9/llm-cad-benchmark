OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_072/output.stl"

import cadquery as cq

# Define the material properties and load
material_yield_strength = 100e6  # 100 MPa in Pascals
load = 1000  # Example load in Newtons

# Calculate the required cross-sectional area to withstand the load
# Using the formula: Area = Load / (Yield Strength * Safety Factor)
# Assuming a safety factor of 2 for conservative design
safety_factor = 2
required_area = load / (material_yield_strength * safety_factor)

# Calculate the diameter of the cylinder
# Area of a circle is πr^2, so r = sqrt(Area / π)
import math
radius = math.sqrt(required_area / math.pi)
diameter = 2 * radius

# Create the cylinder using CadQuery
result = cq.Workplane("XY").cylinder(d=diameter, h=10)  # Height is arbitrary and can be adjusted

cq.exporters.export(result, OUTPUT_STL)
