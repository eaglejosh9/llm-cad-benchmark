OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_046/output.stl"

import cadquery as cq

# Create the main wrench body
wrench_body = (
    cq.Workplane("XY")
    .circle(20)
    .extrude(10)
    .faces(">Z")
    .workplane()
    .rect(30, 5)
    .cutThruAll()
)

# Create the inner wrench part
inner_wrench = (
    cq.Workplane("XY")
    .circle(10)
    .extrude(10)
    .faces(">Z")
    .workplane()
    .rect(20, 3)
    .cutThruAll()
)

# Position the inner wrench on top of the main wrench
wrench_with_inner = (
    wrench_body
    .union(inner_wrench.translate((0, 0, 10)))
)

# Create the handle of the wrench
handle = (
    cq.Workplane("XY")
    .rect(5, 20)
    .extrude(3)
    .translate((0, -15, 15))
)

# Combine all parts to form the final wrench
result = wrench_with_inner.union(handle)

cq.exporters.export(result, OUTPUT_STL)
