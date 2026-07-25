OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_076/output.stl"

import cadquery as cq

# Define the airfoil shape using NACA 0012 parameters
def naca_0012(t, c):
    x = [i * c / 100 for i in range(0, 101)]
    y_upper = [t / (0.2 * c) * (0.2969 * (x[i] / c)**0.5 - 0.1260 * (x[i] / c) -
                               0.3516 * (x[i] / c)**2 + 0.2843 * (x[i] / c)**3 - 0.1015 * (x[i] / c)**4)
               for i in range(len(x))]
    y_lower = [-y_upper[i] for i in range(len(x))]

    points = [(x[i], y_upper[i]) for i in range(len(x))] + \
             [(x[i], y_lower[i]) for i in reversed(range(len(x)))]

    return cq.Workplane("XY").polyline(points).close()

# Create the airfoil
t = 0.12  # Maximum thickness as a fraction of chord length
c = 1.0   # Chord length

result = naca_0012(t, c)

cq.exporters.export(result, OUTPUT_STL)
