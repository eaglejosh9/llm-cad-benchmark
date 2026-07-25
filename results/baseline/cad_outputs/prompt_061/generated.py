OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_061/output.stl"

import cadquery as cq

# Create an ice cube
ice_cube = cq.Workplane("XY").box(10, 10, 10)

# Create a metal ball bigger than the ice cube
metal_ball = cq.Workplane("XY").sphere(15)

# Combine the ice cube and metal ball
result = ice_cube.union(metal_ball)

cq.exporters.export(result, OUTPUT_STL)
