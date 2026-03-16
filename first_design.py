import gdstk as gds
import numpy as np

# Creates the library for the GDSII file
lib = gds.Library()

# Creates cell
cell = lib.new_cell("First")

# Create a geometry with a single rectangle
# rect = gds.rectangle((0, 0), (2, 1))
# points = [(0, 0), (2, 2), (2, 6), (-6, 6), (-6, -6), (-4, -4), (-4, 4), (0, 4)]
# Poly = gds.Polygon(points)
# cell.add(Poly)

# Path defined by a sequence of points and stored as a GDSII path
fp1 = gds.FlexPath(
    [(0, 0), (3, 0), (3, 2), (5, 3), (3, 4), (0, 4)], 1, simple_path=True
)

fp1.arc(2, -0.5 * np.pi, 0.5 * np.pi, rotation=0.5*np.pi,)

fp1.segment([(4, 3), (5, 1)], 1, relative=True)


# Multiple parallel paths separated by 0.5 with different widths,
# end caps, and joins.  Because of the join specification, they
# cannot be stared as GDSII paths, only as polygons.

fp2 = gds.FlexPath(
    [(12, 0), (8, 0), (8, 3), (10, 2)],
    [0.3, 0.2, 0.4],
    0.5,
    ends=["extended", "flush", "round"],
    joins=["bevel", "miter", "round"],
)
fp2.arc(2, -0.5 * np.pi, 0.5 * np.pi)
fp2.arc(1, 0.5 * np.pi, 1.5 * np.pi)

cell.add(fp1)
cell.add(fp2)

# Save the library in a GDSII file
lib.write_gds("first.gds")