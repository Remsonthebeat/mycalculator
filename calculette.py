import customtkinter as ctk
from datetime import datetime
import json

window = ctk.CTk()
window.title("Calculatrice")
window.geometry("408x455")
window.resizable(False, False)
window._set_appearance_mode("white")

calculator= []

button_style = {"width" :20, "height" :45, "corner_radius" :70,"fg_color" :"#3B82F6","bg_color" :"skyblue",
                "hover_color" :"#2563EB", "text_color" :"white", "font" : ("Arial", 20)}

second_button_style = {"width" :20, "height" :45, "corner_radius" :70,"fg_color" :"green","bg_color" :"skyblue",
                "hover_color" :"darkgreen", "text_color" :"white", "font" : ("Arial", 20)}

third_button_style = {"width" :20, "height" :45, "corner_radius" :70,"fg_color" :"red","bg_color" :"skyblue",
                "hover_color" :"darkred", "text_color" :"white", "font" : ("Arial", 20)}

fourth_button_style = {"width" :20, "height" :45, "corner_radius" :70,"fg_color" :"yellow","bg_color" :"skyblue",
                "hover_color" :"orange", "text_color" :"red", "font" : ("Arial", 20)}


############ RECUPERERATION ET AFFICHAGE A L'INPUT #############
            #######################################

def recuperer_donnees(_input):
    entree.insert(index=ctk.INSERT, string=_input)

########### CALCUL ET AFFICHAGE DU RESULTAT ###########
            #################################

def afficher_resultat():
    calcul = entree.get()
    resultat = eval(calcul)
    calculator.append(resultat)
    print( f" Le resultat du calcul est {resultat}")
    label.configure(text=f"= {resultat}")

def effacer_input():
    index = entree.index(ctk.INSERT) -1
    entree.delete(index)

def nettoyer_ecran():
    entree.delete(0, "end")

timelabel = ctk.CTkLabel(window, width=400, height=50,text="",text_color = "dark blue",
                     fg_color="white",bg_color="lavender", font=("times new roman",25))
timelabel.pack(expand = True)

def watch_time():
    time = datetime.now().strftime("%H:%M:%S") #### date.now gets the current time, strftime format it
    timelabel.configure(text= time)
    window.after(1000, watch_time) ### after(1000, watch_time) updates the time
watch_time()

def chargement_calculs():
    try:
        with open("calculator", "r") as file:
           calculator = json.load(file)
    except FileNotFoundError:
                            calculator = []

def stocker_calculs():
      with open("calculator", "w") as file:
            json.dump(calculator, file, indent=2)
      

entree = ctk.CTkEntry(window, width=400, height=100, fg_color="white",bg_color="lavender",
                      font=("brokklyn", 35), border_width=0) 
entree.pack(expand = True)

label = ctk.CTkLabel(window, width=400, height=50,text="",
                     fg_color="white",bg_color="lavender", font=("times new roman",25))
label.pack(expand = True)

frame = ctk.CTkFrame(window,height=400, width=400,fg_color="skyblue", border_color="skyblue")
frame.pack(fill = "both",expand = True)

bouton_9 = ctk.CTkButton(frame, **button_style, text="9", command=lambda:recuperer_donnees(_input='9'))
bouton_9.grid( row = 0, column = 0, padx = 5)

bouton_8 = ctk.CTkButton(frame, **button_style, text="8",command=lambda:recuperer_donnees(_input='8'))
bouton_8.grid(row = 0, column = 1, padx = 5, pady = 10 )

bouton_7 = ctk.CTkButton(frame, **button_style, text="7",command=lambda:recuperer_donnees(_input='7'))
bouton_7.grid(row = 0, column = 2, padx = 5, pady = 10 )

bouton_6 = ctk.CTkButton(frame, **button_style, text="6",command=lambda:recuperer_donnees(_input='6'))
bouton_6.grid(row = 1, column = 0, padx = 10, pady = 10 )

bouton_5 = ctk.CTkButton(frame, **button_style, text="5",command=lambda:recuperer_donnees(_input='5'))
bouton_5.grid(row = 1, column = 1, padx = 10, pady = 10 )

bouton_4 = ctk.CTkButton(frame, **button_style, text="4",command=lambda:recuperer_donnees(_input='4'))
bouton_4.grid(row = 1, column = 2, padx = 10, pady = 10 )

bouton_3 = ctk.CTkButton(frame, **button_style, text="3",command=lambda:recuperer_donnees(_input='3'))
bouton_3.grid(row = 2, column = 0, padx = 10, pady = 10)

bouton_2 = ctk.CTkButton(frame, **button_style, text="2",command=lambda:recuperer_donnees(_input='2'))
bouton_2.grid(row = 2, column = 1, padx = 10, pady = 10 )

bouton_1 = ctk.CTkButton(frame, **button_style, text="1",command=lambda:recuperer_donnees(_input='1'))
bouton_1.grid(row = 2, column = 2, padx = 10, pady = 10 )

bouton_0 = ctk.CTkButton(frame, **button_style, text="0",command=lambda:recuperer_donnees(_input='0'))
bouton_0.grid(row = 3, column = 0, padx = 10, pady = 10 )

############### BOUTON EGAL ####################

egal = ctk.CTkButton(frame, **second_button_style, text="=", command=afficher_resultat)
egal.grid(row = 0, column = 3, padx = 5, pady = 10 )

############### BOUTON EFFACER #################

clean = ctk.CTkButton(frame, **third_button_style, text="DEL", command=effacer_input)
clean.grid(row = 0, column = 4, padx = 5, pady = 10 )

cls_button= ctk.CTkButton(frame, **third_button_style, text="CLS", command=nettoyer_ecran)
cls_button.grid(row = 3, column = 2, padx = 5, pady = 10 )


############### SIGNES ARITHMETIQUES ###############

plus = ctk.CTkButton(frame, **fourth_button_style, text="+", command=lambda:recuperer_donnees(_input = '+'))
plus.grid(row = 1, column = 3, padx = 5, pady = 10 )

minus = ctk.CTkButton(frame, **fourth_button_style, text="-", command=lambda:recuperer_donnees(_input = '-'))
minus.grid(row = 1, column = 4, padx = 5, pady = 10 )

times = ctk.CTkButton(frame, **fourth_button_style, text="*", command=lambda:recuperer_donnees(_input = '*'))
times.grid(row = 2, column = 3, padx = 5, pady = 10 )

divide = ctk.CTkButton(frame, **fourth_button_style, text="/", command=lambda:recuperer_donnees(_input = '/'))
divide.grid(row = 2, column = 4, padx = 5, pady = 10 )

bouton_point = ctk.CTkButton(frame, **button_style, text=".",command=lambda:recuperer_donnees(_input='.'))
bouton_point.grid(row = 3, column = 1, padx = 10, pady = 10 )







window.mainloop()