import tkinter as tk

first_number=second_number=operator=None
root=tk.Tk()
root.title("Calculator")
root.geometry("300x465")
root.maxsize(300,465)
root.minsize(300,465)
root.iconbitmap("C:\\Users\\Lenovo\\OneDrive\\Desktop\\github pushed codes\\GUi using python\\Pictures inserted\\download.jpg")
root.config(bg="#1C1C1C")

def get_digit(digit):
    current=display["text"]
    if current==0:
        display.config(text=digit)
    else:
        display.config(text=str(current)+str(digit))

def clear_display():
    display.config(text=0)

def del_digit():
    current=str(display["text"])
    if current!=0:
        display.config(text=current[:-1])
    else:
        display.config(text=0)

def get_operator(op):
    global first_number,operator
    first_number=float(display["text"])
    operator=op
    display.config(text=0)

def calculate():
    global first_number,second_number,operator
    second_number=float(display["text"])
    if operator=="+":
        result=first_number+second_number
    elif operator=="-":
        result=first_number-second_number
    elif operator=="×":
        result=first_number*second_number
    elif operator=="÷":
        if second_number==0:
            display.config(text="Error")
            return
        else:
            result=first_number/second_number

    if result==int(result):
        result=int(result)
    display.config(text=str(result))
    first_number=second_number=operator=None
    

border1=tk.Frame(root,bg="grey",height=150,width=290,highlightbackground="white",highlightthickness=2,relief="solid")
border1.pack(padx=10,pady=10)
border1.grid_propagate(False)


border2=tk.Frame(root,bg="white",height=347,width=277,highlightbackground="white",highlightthickness=2,relief="solid")
border2.pack(padx=10,pady=(0,10))
border2.grid_propagate(False)

display=tk.Label(border1,text=0,bg="grey",fg="black")
display.grid(row=1,column=0,pady=90)
display.config(font=("verdana",30,"bold"))

btn7=tk.Button(border2,text=7,bg="grey",fg="black",height=2,width=3,command=lambda: get_digit(7))
btn7.grid(row=1,column=0)
btn7.config(font=("verdana",16,"bold"))


btn8=tk.Button(border2,text=8,bg="grey",fg="black",height=2,width=3,command=lambda: get_digit(8))
btn8.grid(row=1,column=1)
btn8.config(font=("verdana",16,"bold"))

btn9=tk.Button(border2,text=9,bg="grey",fg="black",height=2,width=3,command=lambda: get_digit(9))
btn9.grid(row=1,column=2)
btn9.config(font=("verdana",16,"bold"))

btn_del=tk.Button(border2,text="del",bg="#FF6B6B",fg="black",height=2,width=3,command=lambda:del_digit())
btn_del.grid(row=1,column=3)
btn_del.config(font=("verdana",16,"bold"))

btn_ac=tk.Button(border2,text="C",bg="#FFB347",fg="black",height=2,width=3,command=lambda:clear_display())
btn_ac.grid(row=1,column=4,padx=(0,10))
btn_ac.config(font=("verdana",16,"bold"))

btn4=tk.Button(border2,text=4,bg="grey",fg="black",height=2,width=3,command=lambda: get_digit(4))
btn4.grid(row=2,column=0)
btn4.config(font=("verdana",16,"bold"))

btn5=tk.Button(border2,text=5,bg="grey",fg="black",height=2,width=3,command=lambda: get_digit(5))
btn5.grid(row=2,column=1)
btn5.config(font=("verdana",16,"bold"))

btn6=tk.Button(border2,text=6,bg="grey",fg="black",height=2,width=3,command=lambda: get_digit(6))
btn6.grid(row=2,column=2)
btn6.config(font=("verdana",16,"bold"))

btn_mul=tk.Button(border2,text="×",bg="#64B5F6",height=2,width=3,command=lambda: get_operator("×"))
btn_mul.grid(row=2,column=3)
btn_mul.config(font=("verdana",16,"bold"))

btn_div=tk.Button(border2,text="÷",bg="#64B5F6",height=2,width=4,command=lambda: get_operator("÷"))
btn_div.grid(row=2,column=4,padx=0)
btn_div.config(font=("verdana",16,"bold"))

btn1=tk.Button(border2,text=1,bg="grey",height=2,width=3,command=lambda: get_digit(1))
btn1.grid(row=3,column=0)
btn1.config(font=("verdana",16,"bold"))

btn2=tk.Button(border2,text=2,bg="grey",height=2,width=3,command=lambda: get_digit(2))
btn2.grid(row=3,column=1)
btn2.config(font=("verdana",16,"bold"))

btn3=tk.Button(border2,text=3,bg="grey",height=2,width=3,command=lambda: get_digit(3))
btn3.grid(row=3,column=2)
btn3.config(font=("verdana",16,"bold"))

btn0=tk.Button(border2,text=0,bg="grey",height=2,width=3,command=lambda: get_digit(0))
btn0.grid(row=4,column=0)
btn0.config(font=("verdana",16,"bold"))

btn_point=tk.Button(border2,text=".",bg="grey",height=2,width=3,command=lambda: get_digit("."))
btn_point.grid(row=4,column=1)
btn_point.config(font=("verdana",16,"bold"))

btn_minus=tk.Button(border2,text="-",bg="#64B5F6",height=2,width=3,command=lambda: get_operator("-"))
btn_minus.grid(row=3,column=3)
btn_minus.config(font=("verdana",16,"bold"))

btn_plus=tk.Button(border2,text="+",bg="#64B5F6",height=5,width=4,command=lambda: get_operator("+"))
btn_plus.grid(row=3,column=4,rowspan=2)
btn_plus.config(font=("verdana",16,"bold"))

btn_equal=tk.Button(border2,text="=",bg="#81C784",height=2,width=7,command=lambda:calculate())
btn_equal.grid(row=4,column=2,columnspan=2,pady=0)
btn_equal.config(font=('verdana',16,'bold'))

root.mainloop()