import tkinter as tk
from PIL import ImageTk,Image
import os

counter=1
def next_image():
    global counter
    img_label.config(image=img_array[counter%length])
    counter=counter+1
         
   
    
root=tk.Tk()
root.title("Wallpaper viewer app")
root.geometry("300x500")
root.minsize(300,500)
root.maxsize(300,500)
root.configure(bg="light blue")

picture=os.listdir("C:\\Users\\Lenovo\\OneDrive\\Desktop\\github pushed codes\\GUi using python\\Pictures inserted")
img_array=[]
for i in picture:
    img=Image.open(os.path.join("C:\\Users\\Lenovo\\OneDrive\\Desktop\\github pushed codes\\GUi using python\\Pictures inserted",i))   
    resized=img.resize((200,250))
    img_array.append(ImageTk.PhotoImage(resized))

length=len(img_array)
img_label=tk.Label(root,image=img_array[0])
img_label.pack(pady=10)

btn=tk.Button(root,text="Next",font=("Times new roman",10),command=next_image)
btn.pack(anchor="center")

root.mainloop()