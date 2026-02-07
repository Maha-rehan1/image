import cv2
import matplotlib.pyplot as plt 

imagepath = 'iiii.png'
image = cv2.imread(imagepath)
imagergb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

height,width, _ = imagergb.shape
width1 , height1 = 150, 150
topleft1 = (20,20)
bottomr1 = (topleft1[0] + width1, topleft1[1] + height1)
cv2.rectangle(imagergb, topleft1, bottomr1, (98,141,117), 3)

width2, height2 = 200,150
topl2 = (width - width2  - 20, height - height2 - 20)
bottomr2 = (topl2[0] + width2, topl2[1] + height2)
cv2.rectangle(imagergb, topl2, bottomr2, (255,0,255), 3)

centre1x = topleft1[0] + width1 // 2 
centre1y = topleft1[1] + height1 // 2
centre2x = topl2[0] + width2 // 2 
centre2y = topl2[1] + height2 // 2

cv2.circle(imagergb, (centre1x,centre1y), 15, (0,255,0) ,-1)
cv2.circle(imagergb, (centre2x,centre2y), 15, (0,255,0) ,-1)

cv2.line(imagergb, (centre1x, centre1y), (centre2x, centre2y), (0,255,0), 3)

font = cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(imagergb, 'region1', (topleft1[0], topleft1[1] - 10) , font, 0.7, (0,255,255), 2, cv2.LINE_AA)
cv2.putText(imagergb, 'region2', (topl2[0], topl2[1] - 10) , font, 0.7, (0,255,255), 2, cv2.LINE_AA)
cv2.putText(imagergb, 'Center 1', (centre1x - 40, centre1y + 40) , font, 0.6 ,(0,255,0) , 2 , cv2.LINE_AA)
cv2.putText(imagergb, 'Center 2', (centre2x - 40, centre2y + 40) , font, 0.6 , (0,255,0) , 2 , cv2.LINE_AA)

arrowstart = (width - 50, 20)
arrowend = (width - 50, height - 20)

cv2.arrowedLine(imagergb, arrowstart, arrowend, (255,255,0), 3, tiplength = 0.05)
cv2.arrowedLine(imagergb, arrowend, arrowstart, (255,255,0), 3, tiplength = 0.05)

heightlp = (arrowstart[0] - 150, (arrowstart[1] + arrowend[1])//2)
cv2.putText(imagergb, f'Height: {height}px', heightlp, font, 0.8, (255,255,0), 2, cv2.LINE_AA)

plt.figure(figsize=(12,8))
plt.imshow(imagergb)
plt.title('Annotation')
plt.axis('off')
plt.show()