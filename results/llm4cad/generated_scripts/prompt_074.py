OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_074.stl"

import cadquery as cq

# Define parameters
diameter = 10  # Diameter of the cylinder in mm
height = 50    # Height of the cylinder in mm
wall_thickness = 2  # Wall thickness in mm
fillet_radius = 1.0  # Radius of the fillet in mm

# Create the cylinder
result = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(height)
)

# Hollow out the cylinder to create a wall
result = result.faces(">Z").shell(-wall_thickness)

# Select and apply fillets to the appropriate edges
edges_to_fillet = []
for edge in result.edges("|Z"):
    if abs(edge.Center().z - height / 2) < 1e-6:
        edges_to_fillet.append(edge)
result = result.edges(lambda e: e in edges_to_fillet).fillet(fillet_radius)

# The final object is now stored in 'result'

cq.exporters.export(result, OUTPUT_STL)
