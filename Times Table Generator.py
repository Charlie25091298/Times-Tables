import tkinter
import tkinter.ttk

screen = tkinter.Tk()
screen.geometry("600x600")
screen.title("Times Tables")
numbers = tuple(range(1,13))
mathtableLabel = tkinter.Label(screen,text="Times Table")
numberLabel = tkinter.Label(screen,text="Number and Range:")
numberCombobox = tkinter.ttk.Combobox(screen)
numberCombobox["values"] = numbers
timestablerange = tkinter.IntVar()
rangeRadiobutton1 = tkinter.ttk.Radiobutton(screen,text="10",variable=timestablerange,value=10)
rangeRadiobutton2 = tkinter.ttk.Radiobutton(screen,text="20",variable=timestablerange,value=20)
rangeRadiobutton3 = tkinter.ttk.Radiobutton(screen,text="30",variable=timestablerange,value=30)
timestableLabel = tkinter.Label(screen)

def generate() :
    timestablesnumber = int(numberCombobox.get())
    timestablerangerange = int(timestablerange.get())
    timestableslist = ""
    
    for i in range(1,timestablerangerange+1) :
        timestableanswer = timestablesnumber * i
        timestableslist += f"{timestablesnumber}*{i} ={timestableanswer}\n"
    timestableLabel.config(text=timestableslist)
        
        

generateButton = tkinter.Button(screen,text="Generate",command=generate)

mathtableLabel.place(x=300,y=10)
numberLabel.place(x=100,y=100)
numberCombobox.place(x=300,y=100)
rangeRadiobutton1.place(x=470,y=100)
rangeRadiobutton2.place(x=470,y=125)
rangeRadiobutton3.place(x=470,y=150)
generateButton.place(x=300,y=150)
timestableLabel.place(x=100,y=130)
screen.mainloop()