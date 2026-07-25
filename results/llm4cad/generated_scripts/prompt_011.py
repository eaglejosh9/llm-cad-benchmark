OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_011.stl"

import cadquery as cq

# Define dimensions
base_length = 10.0  # Length of the base triangle side
height = 20.0       # Height of the triangular face
thickness = 2.0     # Thickness of the walls

# Create a hollow triangular prism
def create_hollow_triangular_prism(base_length, height, thickness):
    # Calculate vertices for the outer triangle
    outer_vertices = [
        (0, 0),
        (base_length, 0),
        (base_length / 2, height)
    ]
    
    # Create the outer triangular prism
    outer_triangle = cq.Workplane("XY").polyline(outer_vertices).close().extrude(height)
    
    # Calculate vertices for the inner triangle
    inner_base_length = base_length - 2 * thickness
    inner_height = height - 2 * thickness
    inner_vertices = [
        (thickness, thickness),
        (base_length - thickness, thickness),
        (base_length / 2 + thickness, inner_height)
    ]
    
    # Create the inner triangular prism (hollow part)
    inner_triangle = cq.Workplane("XY").polyline(inner_vertices).close().extrude(inner_height)
    
    # Subtract the inner prism from the outer prism to create the hollow effect
    hollow_prism = outer_triangle.cut(inner_triangle)
    
    return hollow_prism

# Assign the result to a variable named 'result'
result = create_hollow_triangular_prism(base_length, height, thickness)

cq.exporters.export(result, OUTPUT_STL)
