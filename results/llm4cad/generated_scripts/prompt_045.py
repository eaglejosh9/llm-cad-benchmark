OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_045.stl"

import cadquery as cq

# Define dimensions
arm_length = 50
arm_diameter = 10
central_length = 30
central_diameter = 20

# Create the left arm of the T-fitting
left_arm = (
    cq.Workplane("front")
    .circle(arm_diameter / 2)
    .extrude(arm_length)
)

# Create the right arm of the T-fitting
right_arm = (
    cq.Workplane("front")
    .moveTo(0, arm_diameter)
    .circle(arm_diameter / 2)
    .extrude(arm_length)
)

# Create the central section of the T-fitting
central_section = (
    cq.Workplane("front")
    .moveTo(-arm_diameter / 2, arm_diameter / 2)
    .circle(central_diameter / 2)
    .extrude(central_length)
)

# Combine all parts into one assembly
result = left_arm.union(right_arm).union(central_section)

# The result is now ready to be exported as an STL file using 

cq.exporters.export(result, OUTPUT_STL)
