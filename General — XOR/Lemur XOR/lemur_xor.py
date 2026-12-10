import cv2

img1 = cv2.imread('lemur.png')
img2 = cv2.imread('flag.png')
dest_xor = cv2.bitwise_xor(img1, img2, mask=None)
cv2.imwrite('here_is_the_flag.png', dest_xor)
