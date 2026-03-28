from tkinter import *
import Zenith

class maingui:
    def startexec():
        # Zenith.wishme()
        print("yo")

    window = Tk()
    window.title('App')
    window.geometry('1000x800')
    frame1 = Frame(window, width=1000, height=800, bg="red")
    frame1.place(x=0,y=0)
    b1 = Button(frame1,text = "RUN", COMMAND=startexec())  
    b1.place(x=50,y=50)
    window.mainloop()

if(__name__=="__main__"):
    x=maingui();     