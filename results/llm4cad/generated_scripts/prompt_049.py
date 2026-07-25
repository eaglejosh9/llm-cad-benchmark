OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_049.stl"

import cadquery as cq

# Define dimensions
base_length = 100
base_width = 80
base_height = 5
column_radius = 4
column_height = 70
roof_thickness = 2

# Create the base
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Create columns
columns = (
    cq.Workplane("XY")
    .circle(column_radius)
    .extrude(column_height)
    .translate((column_radius + (base_length - 2 * column_radius) / 3, column_radius + (base_width - 2 * column_radius) / 3, base_height))
)

for i in range(3):
    columns = (
        columns
        .union(
            cq.Workplane("XY")
            .circle(column_radius)
            .extrude(column_height)
            .translate((column_radius + (base_length - 2 * column_radius) / 3 * (i + 1), column_radius + (base_width - 2 * column_radius) / 3, base_height))
        )
    )

for i in range(3):
    columns = (
        columns
        .union(
            cq.Workplane("XY")
            .circle(column_radius)
            .extrude(column_height)
            .translate((column_radius + (base_length - 2 * column_radius) / 3, column_radius + (base_width - 2 * column_radius) / 3 * (i + 1), base_height))
        )
    )

# Create the roof
roof = (
    cq.Workplane("XY")
    .box(base_length, base_width, roof_thickness)
    .translate((0, 0, base_height + column_height))
)

# Combine all parts into one object
result = base.union(columns).union(roof)

# The result is ready to be exported as an STL file using 

cq.exporters.export(result, OUTPUT_STL)
