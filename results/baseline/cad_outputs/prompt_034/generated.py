OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_034/output.stl"

import cadquery as cq

# Parameters
wire_radius = 2.58 / 2  # Convert diameter to radius
coil_diameter = 82
free_length = 39
pitch = 6

# Number of coils
num_coils = free_length / pitch

# Create a single coil
coil = cq.Workplane("XY").circle(wire_radius).extrude(pitch)

# Create the spring by sweeping the coil along a helix path
result = (
    cq.Workplane("XY")
    .circle(wire_radius)
    .sweep(
        cq.Workplane("XZ")
        .polyline([(0, 0), (coil_diameter / 2, num_coils * pitch)])
        .close()
        .edges("|Z"),
        makeSolid=False,
        isFrenet=True
    )
)

# Finalize the result
result = result.close().solid()

cq.exporters.export(result, OUTPUT_STL)
