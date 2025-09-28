from tkinter import *
root = Tk()
root.title("simple calculator")
root.geometry("305x345")
root.resizable(width=False, height=False)
root.configure(bg="black")
font1="Arial 20 bold"

def click(number):
    e.insert(END, number)

def clear():
    e.delete(0, END)

def equal():
    r = eval(e.get())
    clear()
    e.insert(END, r)

e=Entry(root,bd=10, width=18, font="Arial 22", bg="lightGrey")
e.grid(row=0, column=0, columnspan=4, pady=(0, 5))

bnt1=Button(root,text="7", font=font1, bg="grey", bd=10, height=1, width=3, command= lambda : click(7))
bnt1.grid(row=1, column=0)

bnt2=Button(root,text="6", font=font1, bg="grey", bd=10, height=1, width=3, command= lambda : click(6))
bnt2.grid(row=2, column=2)

bnt3=Button(root,text="5", font=font1, bg="grey", bd=10, height=1, width=3, command= lambda : click(5))
bnt3.grid(row=2, column=1)

bnt4=Button(root,text="4", font=font1, bg="grey", bd=10, height=1, width=3, command= lambda : click(4))
bnt4.grid(row=2, column=0)

bnt5=Button(root,text="3", font=font1, bg="grey", bd=10, height=1, width=3, command= lambda : click(3))
bnt5.grid(row=3, column=2)

bnt6=Button(root,text="2", font=font1, bg="grey", bd=10, height=1, width=3, command= lambda : click(2))
bnt6.grid(row=3, column=1)

bnt7=Button(root,text="1", font=font1, bg="grey", bd=10, height=1, width=3, command= lambda : click(1))
bnt7.grid(row=3, column=0)

bnt8=Button(root,text="0", font=font1, bg="grey", bd=10, height=1, width=3, command= lambda : click(0))
bnt8.grid(row=4, column=0)

bnt9=Button(root,text="8", font=font1, bg="grey", bd=10, height=1, width=3, command= lambda : click(8))
bnt9.grid(row=1, column=1)

bnt10=Button(root,text="9", font=font1, bg="grey", bd=10, height=1, width=3, command= lambda : click(9))
bnt10.grid(row=1, column=2)

bnt11=Button(root,text="C", font=font1,height=1, width=3, bd=10, bg="Crimson", command=clear)
bnt11.grid(row=4, column=1)

bnt12=Button(root,text="=", font="Arial 18 bold",height=1, width=3, bd=10,pady=5, bg="khaki",command=equal )
bnt12.grid(row=4, column=2)

bnt13=Button(root,text="-", font=font1,height=1, width=3, bd=10, bg="seaGreen", command= lambda : click("-") )
bnt13.grid(row=2, column=3)

bnt14=Button(root,text="x", font=font1,height=1, width=3, bd=10, bg="seaGreen", command= lambda : click("*"))
bnt14.grid(row=3, column=3)

bnt15=Button(root,text="÷", font=font1, height=1, width=3, bd=10, bg="seaGreen", command= lambda : click("/") )
bnt15.grid(row=4, column=3)


bnt16=Button(root,text="+", font=font1,height=1, width=3, bd=10, bg="seaGreen", command= lambda : click("+") )
bnt16.grid(row=1, column=3)








root.mainloop()