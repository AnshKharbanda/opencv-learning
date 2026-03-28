import cv2

imagepath=input("give path")

image=cv2.imread(imagepath)
if image is None:
    print("not found")
    exit()
    

gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

saveorshow=input("want to save or show")

if saveorshow=="save":
    savename=input("name to save(with extension)")
    cv2.imwrite(savename,gray)
elif(saveorshow=="show"):
    cv2.imshow("output",gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("invalid")