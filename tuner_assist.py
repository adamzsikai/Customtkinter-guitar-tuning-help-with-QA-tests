import customtkinter as ctk
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

notes1 =["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
notes2 =["C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"]
notes = notes1



def markingtype():
    global notes
     

    valuess = marking.get()
    
    if valuess == False:

        notes = notes1


        
        
        
        #option_menu = ctk.CTkOptionMenu(win, variable=tunechose, width=130,height=20,values = notes,corner_radius=10,button_color="#FEE715",button_hover_color="red",fg_color="#FEE715",text_color="black")
        #option_menu.place(x=270, y=105)
        option_menu.configure(values=notes)

    elif valuess == True:

        notes = notes2

        
        
        #option_menu = ctk.CTkOptionMenu(win, variable=tunechose, width=130,height=20,values = notes,corner_radius=10,button_color="#FEE715",button_hover_color="red",fg_color="#FEE715",text_color="black")
        #option_menu.place(x=270, y=105)
        option_menu.configure(values=notes)


def main_logic():
    

    input1 = tunechose.get()
    input2= dropornot.get()
    
    index1 = notes.index(input1)

    steps1 = [5,5,5,4,5]
    steps2 = [7,5,5,4,5]
    
    
    if input2 ==False:
        steps = steps1
        

    elif input2 == True:
        steps = steps2
        

    labelindex=1

    labels= [string1,string2,string3,string4,string5,string6]
    string1.set(input1)
    for i in steps:
        
        index1 = (index1+i) % len(notes)
        labels[labelindex].set(notes[index1])
        labelindex+=1
    

    

win = ctk.CTk()
win.geometry("500x380")
win.title("TUNE ASSIST")
win.resizable(False,False)


ctk.CTkLabel(win, text= "TONE:",text_color="#FEE715",corner_radius=10).place(y=100,x=190)

button = ctk.CTkButton(win,command=main_logic,text="EXECUTE",width=150,height=60,text_color="black",font=("Consolas",15,"bold"),fg_color="#FEE715",corner_radius=20,hover_color="red")
button.place(x=260,y=260)


#slidingbuttons
dropornot=ctk.BooleanVar()
dropornots=ctk.CTkSwitch(win,variable=dropornot,text="DROP",text_color="red",font=("Consolas",15,"bold"),fg_color="#FEE715",progress_color="red",button_color="#FEE715",button_hover_color="red")
dropornots.place(x=300, y=25)
ctk.CTkLabel(win, text= "STANDARD",font=("Consolas",15,"bold"),text_color="#FEE715",corner_radius=10).place(y=23,x=208)

marking=ctk.BooleanVar()
markings=ctk.CTkSwitch(win,command =markingtype,variable=marking,text="b",text_color="red",font=("Consolas",15,"bold"),fg_color="#FEE715",progress_color="red",button_color="#FEE715",button_hover_color="red")
markings.place(x=80, y=25)
ctk.CTkLabel(win, text= "#",font=("Consolas",15,"bold"),text_color="#FEE715",corner_radius=10).place(y=23,x=50)

tunechose = ctk.StringVar(value="CHOSE TUNE")
option_menu = ctk.CTkOptionMenu(win, variable=tunechose, width=130,height=20,values = notes1,corner_radius=10,button_color="#FEE715",button_hover_color="red",fg_color="#FEE715",text_color="black")
option_menu.place(x=270, y=105)




ctk.CTkLabel(win, text= "STRING 1",text_color="#FEE715",corner_radius=10).place(y=100,x=60)
string1 = ctk.StringVar()
label = ctk.CTkLabel(win.master, textvariable=string1,text_color="#FEE715",corner_radius=10,fg_color="#343638",width = 30,height = 30)
label.place(x=140,y=100)

ctk.CTkLabel(win, text= "STRING 2",text_color="#FEE715",corner_radius=10).place(y=140,x=60)
string2 = ctk.StringVar()
label2 = ctk.CTkLabel(win.master, textvariable=string2,text_color="#FEE715",corner_radius=10,fg_color="#343638",width = 30,height = 30)
label2.place(x=140,y=140)

ctk.CTkLabel(win, text= "STRING 3",text_color="#FEE715",corner_radius=10).place(y=180,x=60)
string3 = ctk.StringVar()
label3 = ctk.CTkLabel(win.master, textvariable=string3,text_color="#FEE715",corner_radius=10,fg_color="#343638",width = 30,height = 30)
label3.place(x=140,y=180)

ctk.CTkLabel(win, text= "STRING 4",text_color="#FEE715",corner_radius=10).place(y=220,x=60)
string4 = ctk.StringVar()
label4 = ctk.CTkLabel(win.master, textvariable=string4,text_color="#FEE715",corner_radius=10,fg_color="#343638",width = 30,height = 30)
label4.place(x=140,y=220)

ctk.CTkLabel(win, text= "STRING 5",text_color="#FEE715",corner_radius=10).place(y=260,x=60)
string5 = ctk.StringVar()
label5 = ctk.CTkLabel(win.master, textvariable=string5,text_color="#FEE715",corner_radius=10,fg_color="#343638",width = 30,height = 30)
label5.place(x=140,y=260)

ctk.CTkLabel(win, text= "STRING 6",text_color="#FEE715",corner_radius=10).place(y=300,x=60)
string6 = ctk.StringVar()
label6 = ctk.CTkLabel(win.master, textvariable=string6,text_color="#FEE715",corner_radius=10,fg_color="#343638",width = 30,height = 30)
label6.place(x=140,y=300)


win.mainloop()