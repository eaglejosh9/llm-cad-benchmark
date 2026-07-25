OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_066/output.stl"

import cadquery as cq

# Define the parameters for the gears
module = 2.0
teeth1 = 20
teeth2 = 40
teeth3 = 60
height = 10.0

# Create the first gear
gear1 = (
    cq.Workplane("XY")
    .cylinder(radius=module * teeth1 / 2, height=height)
    .faces(">Z")
    .workplane()
    .gear(module=module, teeth=teeth1, pressureAngle=20)
)

# Create the second gear
gear2 = (
    cq.Workplane("XY")
    .cylinder(radius=module * teeth2 / 2, height=height)
    .faces(">Z")
    .workplane()
    .gear(module=module, teeth=teeth2, pressureAngle=20)
)

# Create the third gear
gear3 = (
    cq.Workplane("XY")
    .cylinder(radius=module * teeth3 / 2, height=height)
    .faces(">Z")
    .workplane()
    .gear(module=module, teeth=teeth3, pressureAngle=20)
)

# Position the gears to mesh together
gear2 = gear2.translate((module * (teeth1 + teeth2) / 2, 0, 0))
gear3 = gear3.translate((module * (teeth1 + teeth2 + teeth3) / 2, 0, 0))

# Combine the gears into a single object
result = gear1.union(gear2).union(gear3)

cq.exporters.export(result, OUTPUT_STL)
