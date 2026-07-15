import cv2

aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)

marker = cv2.aruco.generateImageMarker(aruco_dict, 0, 400)

cv2.imwrite("marker0.png", marker)

print("Marker saved as marker0.png")