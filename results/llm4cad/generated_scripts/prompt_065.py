OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_065.stl"

import cadquery as cq

# Parameters for the gears
num_teeth = 20
module = 1
pressure_angle = 20

# Function to create a gear using CadQuery's built-in gear function
def make_gear(num_teeth, module, pressure_angle):
    return cq.Workplane("XY").gear(module=module, teeth=num_teeth, pressureAngle=pressure_angle)

# Create two gears with different rotations to interlock them
gear1 = make_gear(num_teeth, module, pressure_angle)
gear2 = make_gear(num_teeth, module, pressure_angle).rotate((0, 0, 0), (0, 0, 1), 90)

# Combine the gears into a single object
result = gear1.union(gear2)

cq.exporters.export(result, OUTPUT_STL)
