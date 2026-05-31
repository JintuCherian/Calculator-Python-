from tkinter import *

window = Tk()
window.geometry("500x500")
window.title("Calculator")
window.configure(background="white")

#function to add number to screen

def button_click(number):
    current = screen.get()
    screen.delete(0, END)
    screen.insert(0,current+str(number))

def button_clear():
    screen.delete(0,END)

def button_equal():
    expression = screen.get()
    screen.delete(0,END)
    result = eval(expression)
    screen.insert(0,result)

#textbox
screen = Entry(window, width=40,borderwidth=5,font=("Arial",18))
screen.grid(row=0, column=0, columnspan=4,padx=10,pady=10)

#number buttons

button1=Button(window,text="1",width=9,height=3,command=lambda:button_click(1))
button2=Button(window,text="2",width=9,height=3,command=lambda :button_click(2))
button3=Button(window,text="3",width=9,height=3, command=lambda :button_click(3))
button4=Button(window,text="4",width=9,height=3,command=lambda:button_click(4))
button5=Button(window,text="5",width=9,height=3,command=lambda:button_click(5))
button6=Button(window,text="6",width=9,height=3,command=lambda:button_click(6))
button7=Button(window,text="7",width=9,height=3,command=lambda:button_click(7))
button8=Button(window,text="8",width=9,height=3,command=lambda:button_click(8))
button9=Button(window,text="9",width=9,height=3,command=lambda:button_click(9))
button0=Button(window,text="0",width=9,height=3,command=lambda:button_click(0))

#operator button

button_add=Button(window,text="+",width=9,height=3,command=lambda :button_click("+"))
button_sub=Button(window,text="-",width=9,height=3,command=lambda:button_click("-"))
button_mul=Button(window,text="*",width=9,height=3,command=lambda:button_click("*"))
button_div=Button(window,text="/",width=9,height=3,command=lambda:button_click("/"))
button_eq=Button(window,text="=",width=9,height=3,bg="green",fg="white",command=button_equal)
button_clr=Button(window,text="CLR",width=9,height=3,bg="red",fg="white",command=button_clear)


#placing buttons in rows and columns
button1.grid(row=1,column=0 ,padx=3,pady=5)
button2.grid(row=1,column=1,padx=3,pady=5)
button3.grid(row=1,column=2,padx=3,pady=5)
button4.grid(row=2,column=0,padx=3,pady=5)
button5.grid(row=2,column=1,padx=3,pady=5)
button6.grid(row=2,column=2,padx=3,pady=5)
button7.grid(row=3,column=0,padx=3,pady=5)
button8.grid(row=3,column=1,padx=3,pady=5)
button9.grid(row=3,column=2,padx=3,pady=5)
button0.grid(row=4,column=1,padx=3,pady=5)

#placing operator button

button_add.grid(row=1,column=3,padx=0,pady=1)
button_sub.grid(row=2,column=3,padx=0,pady=1)
button_mul.grid(row=3,column=3,padx=0,pady=1)
button_div.grid(row=4,column=3,padx=1,pady=1)
button_eq.grid(row=4,column=2,padx=1,pady=1)
button_clr.grid(row=4,column=0,padx=1,pady=1)

window.mainloop()


