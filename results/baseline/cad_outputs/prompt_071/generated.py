OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_071/output.stl"

import cadquery as cq

# Define the material properties and load
material_yield_strength = 10e6  # 10 MPa in Pascals
load = 1000  # Example load in Newtons

# Calculate the required cross-sectional area to withstand the load
# Using the formula: Area = Load / Yield Strength
required_area = load / material_yield_strength

# Assuming a circular cross-section, calculate the radius
import math
radius = math.sqrt(required_area / math.pi)

# Create the cylinder using CadQuery
result = cq.Workplane("XY").circle(radius).extrude(10)  # Extruding to a height of 10 units

cq.exporters.export(result, OUTPUT_STL)
