import gdstk as gds
import numpy as np

# Creates the library for the GDSII file
lib = gds.Library()

# Creates cell
cell = lib.new_cell("First")
# Create some text
text = gds.text("GDSTK", 4, (0, 0))

# Create a rectangle extending the text's bounding box by 1
rect1 = gds.rectangle((-1, -1), (6 * 4 * 9 / 16 + 1, 4 + 1))

# Create a rectangle extending the text's bounding box by 1
rect2 = gds.rectangle((-1, -1), (5 * 4 * 9 / 16 + 1, 4 + 1))

# Subtract the text from the rectangle



# cell.add(rect2)

# cell.add(rect1)

inv = gds.boolean(rect1, rect2, "not")

cell.add(*inv)

# Save the library in a GDSII file
lib.write_gds("boolean_tests.gds")