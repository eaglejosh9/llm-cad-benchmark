OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_037.stl"

import cadquery as cq

# Define dimensions
body_length = 100
body_width = 30
body_height = 50
tray_length = 80
tray_width = 20
tray_height = 10
mechanism_diameter = 10
mechanism_height = 40

# Create the body of the stapler
body = cq.Workplane("XY").box(body_length, body_width, body_height)

# Create the staple tray
tray = (
    cq.Workplane("XY")
    .rect(tray_length, tray_width)
    .extrude(-tray_height)  # Extrude downwards to create a tray
)

# Position the tray relative to the body
tray_positioned = tray.translate((0, -body_width / 2 + tray_width / 2, -tray_height))

# Create the mechanism (a simple cylinder for demonstration)
mechanism = (
    cq.Workplane("XY")
    .circle(mechanism_diameter / 2)
    .extrude(mechanism_height)
)

# Position the mechanism relative to the body
mechanism_positioned = mechanism.translate((0, -body_width / 4, body_height))

# Combine all parts into one object
result = (
    body
    .union(tray_positioned)
    .union(mechanism_positioned)
)

# The result variable now holds the final 3D model of the stapler

cq.exporters.export(result, OUTPUT_STL)
