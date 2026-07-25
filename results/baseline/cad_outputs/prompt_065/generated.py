OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_065/output.stl"

import cadquery as cq

# Define the parameters for the gears
module = 2.0
teeth1 = 20
teeth2 = 30
pressure_angle = 20

# Create the first gear
gear1 = (
    cq.Workplane("XY")
    .cylinder(radius=module * teeth1 / 2, height=module)
    .faces(">Z")
    .workplane()
    .gear(module=module, teeth=teeth1, pressure_angle=pressure_angle)
)

# Create the second gear
gear2 = (
    cq.Workplane("XY")
    .cylinder(radius=module * teeth2 / 2, height=module)
    .faces(">Z")
    .workplane()
    .gear(module=module, teeth=teeth2, pressure_angle=pressure_angle)
)

# Position the second gear to fit perfectly with the first
gear2 = gear2.translate((0, module * (teeth1 + teeth2) / 2, 0))

# Combine the gears into a single object
result = gear1.union(gear2)

cq.exporters.export(result, OUTPUT_STL)
