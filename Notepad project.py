from tkinter import *
import tkinter.messagebox as msg
from tkinter.filedialog import askopenfilename, asksaveasfilename
import os
def newFile():
    global file
    root.title("Untitled - NOTEPAD")
    file=None
    textarea.delete(1.0,END)
def openFile():
    global file
    file=askopenfilename(defaultextension=".txt",
                         filetypes=[("All Files","*.*"),
                                    ("Text Documents","*.txt")])
    if file==" ":
        file=None
    else:
        root.title(os.path.basename(file)+ "-NOTEPAD by AM")
        textarea.delete(1.0,END)
        f=open(file,"r")
        textarea.insert(1.0,f.read())
        f.close()
def saveFile():
    global file
    if file==None:
        file= asksaveasfilename(initialfile='Untitled.txt',defaultextension=".txt",
                                 filetypes=[("All Files","*.*"),
                                    ("Text Documents","*.txt")])
        if file ==" ":
            file=None
        else:
            f=open(file,"w")
            f.write(textarea.get(1.0,END))
            f.close()
            root.title(os.path.basename(file) + "-Notepad")
    else:
        f=open(file,"w")
        f.write(textarea.get(1.0,END))
        f.close()
                                
def quitApp():
    root.destroy()
def cut():
    textarea.event_generate(("<<Cut>>"))
def copy():
    textarea.event_generate(("<<Copy>>"))
def paste():
    textarea.event_generate(("<<Paste>>"))
def about():
    msg.showinfo("Hey!", "This is your personal Notepad -Safe :)")
if __name__=="__main__":
    root =Tk()
    root.title("NOTEPAD by AM")
    root.geometry("700x600")
    icon_image =PhotoImage(file="notepad.png")
    # Set the window icon using iconphoto()
    root.iconphoto(False, icon_image)
    textarea=Text(root,font="lucida 14")
    file=None
    textarea.pack(expand=True,side=BOTTOM,fill=BOTH)
    MenuBar=Menu(root)
    FileMenu=Menu(MenuBar,tearoff=0)
    FileMenu.add_command(label="New",command=newFile)
    FileMenu.add_command(label="Open",command=openFile)
    FileMenu.add_command(label="Save",command=saveFile)
    FileMenu.add_separator()
    FileMenu.add_command(label="Exit",command=quitApp)
    MenuBar.add_cascade(label="File",menu=FileMenu)
    EditMenu=Menu(MenuBar,tearoff=0)
    EditMenu.add_command(label="Cut",command=cut)
    EditMenu.add_command(label="Copy",command=copy)
    EditMenu.add_command(label="Paste",command=paste)
    MenuBar.add_cascade(label="Edit",menu=EditMenu)
    HelpMenu=Menu(MenuBar,tearoff=0)
    HelpMenu.add_command(label="About NotePad",command=about)
    MenuBar.add_cascade(label="Help",menu=HelpMenu)
    root.config(menu=MenuBar)
    scrollbar=Scrollbar(textarea)
    scrollbar.pack(side=RIGHT,fill=Y)
    scrollbar.config(command=textarea.yview)
    textarea.config(yscrollcommand=scrollbar.set)
    root.mainloop()
