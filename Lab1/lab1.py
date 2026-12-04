import numpy as np
import os
import cv2
import matplotlib
from matplotlib import pyplot as plt

filename = "./tilef.jpg"
tilef = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tilef.jpg")

fig8 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig1_6c.jpg")

# img = cv2.imread(ilename, cv2.IMREAD_GRAYSCALE)
img = cv2.imread(ilename)
print(img)

plt.imshow(img ,cmap = 'gray')

plt.show()