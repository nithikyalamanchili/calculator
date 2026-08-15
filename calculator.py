import tkinter as tk
import math as m
expression=""
def press(key):
    entry.insert(tk.INSERT,str(key))
def calculate():
    global expression
    try:
        convert=entry.get().replace("X","*").replace("÷","/").replace("x²","**").replace("√","m.sqrt")
        result=str(eval(convert))
        inputtext.set(result)
        entry.delete(0,tk.END)
        entry.insert(0,result)
    except:
        inputtext.set("Error")
        entry.delete(0,tk.END)
def clear():
    global expression
    expression=""
    inputtext.set("")
    entry.delete(0,tk.END)
def back():
    currenttext=entry.get()
    entry.delete(0,tk.END)
    entry.insert(0,currenttext[:-1])
window=tk.Tk()
window.title("Calculator")
window.geometry("350x500")
window.config(bg="gray")
inputtext=tk.StringVar()
entryframe=tk.Frame(window)
entryframe.pack(padx=10,pady=10,fill="x")
entry=tk.Entry(entryframe,textvariable=inputtext,font=("Arial",24,"bold"),bd=5,relief="ridge",justify="right")
entry.pack(side="top",fill="x",expand=True)
scrollx=tk.Scrollbar(entryframe,orient="horizontal",command=entry.xview)
scrollx.pack(side="bottom",fill="x")
entry.config(xscrollcommand=scrollx.set)
bf=tk.Frame(window)
bf.pack(padx=10,pady=10)
tk.Button(bf,text="0",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("0")).grid(row=0,column=0,sticky="nsew")
tk.Button(bf,text="1",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("1")).grid(row=0,column=1,sticky="nsew")
tk.Button(bf,text="2",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("2")).grid(row=0,column=2,sticky="nsew")
tk.Button(bf,text="3",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("3")).grid(row=0,column=3,sticky="nsew")
tk.Button(bf,text="4",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("4")).grid(row=1,column=0,sticky="nsew")
tk.Button(bf,text="5",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("5")).grid(row=1,column=1,sticky="nsew")
tk.Button(bf,text="6",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("6")).grid(row=1,column=2,sticky="nsew")
tk.Button(bf,text="7",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("7")).grid(row=1,column=3,sticky="nsew")
tk.Button(bf,text="8",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("8")).grid(row=2,column=0,sticky="nsew")
tk.Button(bf,text="9",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("9")).grid(row=2,column=1,sticky="nsew")
tk.Button(bf,text="+",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("+")).grid(row=2,column=2,sticky="nsew")
tk.Button(bf,text="-",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("-")).grid(row=2,column=3,sticky="nsew")
tk.Button(bf,text="X",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("X")).grid(row=3,column=0,sticky="nsew")
tk.Button(bf,text="÷",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("÷")).grid(row=3,column=1,sticky="nsew")
tk.Button(bf,text="x²",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("x²")).grid(row=3,column=2,sticky="nsew")
tk.Button(bf,text="√",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=lambda:press("√")).grid(row=3,column=3,sticky="nsew")
tk.Button(bf,text="=",font=("Arial",16),width=5,height=2,activebackground="gray",activeforeground="white",command=calculate).grid(row=4,column=2,sticky="nsew")
tk.Button(bf,text="back",font=("Arial",16),width=5,height=2,activebackground="black",activeforeground="white",command=back).grid(row=4,column=1,sticky="nsew")
tk.Button(bf,text="clear",font=("Arial",16),width=5,height=2,activebackground="black",activeforeground="white",command=clear).grid(row=4,column=0,sticky="nsew")
window.mainloop()

# make button better like with font=('Arial', 16), width=5,height=2