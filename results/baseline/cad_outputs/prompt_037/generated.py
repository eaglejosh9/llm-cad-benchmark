OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_037/output.stl"

import cadquery as cq

# Create the main body of the stapler
body = (
    cq.Workplane("XY")
    .box(50, 30, 10)
    .faces(">Z")
    .workplane()
    .rect(40, 20)
    .cutThruAll()
)

# Create the handle of the stapler
handle = (
    cq.Workplane("YZ")
    .box(10, 50, 10)
    .translate((30, -15, 0))
)

# Create the staple mechanism
staple_mechanism = (
    cq.Workplane("XY")
    .rect(20, 10)
    .extrude(-5)
    .faces("<Z")
    .workplane()
    .circle(3)
    .cutThruAll()
    .translate((15, -5, 0))
)

# Combine all parts
result = body.union(handle).union(staple_mechanism)

cq.exporters.export(result, OUTPUT_STL)
