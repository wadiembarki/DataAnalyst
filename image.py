import matplotlib.pyplot as plt
import matplotlib.image as img


image = img.imread("Colorblk.jpg")
print(image.shape)
print(image.size)
plt.imshow(image)
plt.show()