

from turtle import *
from minecraft import *
import random
import time
block=64
turtle.setup(1920,1080)               
wind = turtle.Screen()                
wind.title("wythoff")

#On creer les ensembles
nba=random.randint(8,13)
nbb=random.randint(8,13)
nb_aa=random.randint(8,13)
nb_bb=random.randint(8,13)

#liste vide pour plus tards mettre les ensembles dedans ou bien les choix de lutilisateur
jeumap=[['-' for _ in range(9)] for _ in range(3)]
choixmap=[['-' for _ in range(9)] for _ in range(3)]
jeumap2=[['-' for _ in range(9)] for _ in range(3)]
choixmap2=[['-' for _ in range(9)] for _ in range(3)]

#choix de lutilisateur
cB=0
cA=0
cAA=0
cBB=0

choisis=0 #pour choisir entre les 2 type densemble

#les regles
option_regle=[2,3,4,5,6,7]
nombre_option=random.randint(2,4)
regle=random.sample(option_regle,nombre_option)
regle.sort()#il faut savoir le plus petits options possible pour plus tard savoir quand il est impossible de jouer (donc maintenant regle[0] est forcement le plus petit)

#distribue les ensembles dedans les listes
distribue=0
positioobj=0
while distribue<nba:
    positioobj+=1
    if random.randint(0,10)==1 and jeumap[int(positioobj//9)%3][positioobj%9]=="-":
        jeumap[int(positioobj//9%3)][positioobj%9]="A"
        distribue+=1
distribue=0
while distribue<nbb:
    positioobj+=1
    if jeumap[int(positioobj//9)%3][positioobj%9]=="-" and random.randint(0,10)==1:
        jeumap[int(positioobj//9)%3][positioobj%9]="B"
        distribue+=1
distribue=0
while distribue<nb_aa:
    positioobj+=1
    if random.randint(0,10)==1 and jeumap2[int(positioobj//9)%3][positioobj%9]=="-":
        jeumap2[int(positioobj//9%3)][positioobj%9]="A"
        distribue+=1
distribue=0
while distribue<nb_bb:
    positioobj+=1
    if jeumap2[int(positioobj//9)%3][positioobj%9]=="-" and random.randint(0,10)==1:
        jeumap2[int(positioobj//9)%3][positioobj%9]="B"
        distribue+=1

#puis on melanges les listes 
random.shuffle(jeumap) 
random.shuffle(jeumap2)
for i in range(len(jeumap)):
    random.shuffle(jeumap[i])

# le décor dessiné avec la tortue t
def decor(t):
    turtle.tracer(0)
    for m in range(4):
        for i in range(30-2*m):
            dessinendstone(-15*block+64*i+64*m,-5*block-64*m,t)
    
    tourobs(-10*block,-4*block,t)
    tourobs(8*block,-4*block,t)
    inventaire(-13*block,-2*block,t)
    inventaire(5*block,-2*block,t)
    crystal(-9*block,6*block,t)
    crystal(9*block,6*block,t)
    middlebedrock(-2*block,-4*block,t)
    steve(-3*block+32,-1*block+40,t)
    chest(-9*block-6,-4*block,t)
    chest(9*block-6,-4*block,t)
    turtle.update()
    turtle.tracer(1)

# dessine les objets avec la tortue t
def dessineobjet(jeumap,t):
    turtle.tracer(0) #pour etre plus rapide

    for i in range(len(jeumap)):
        for m in range(len(jeumap[i])):
            if jeumap[i][m] =="A": #chaque fois qu'il y a un A on dessine le a
                dessineObjetA((m-13)*64,i*-1*64,t)
            elif jeumap[i][m] =="B":
                dessineObjetB((m-13)*64,i*-1*64,t)
    for i in range(len(jeumap2)):
        for m in range(len(jeumap2[i])):
            if jeumap2[i][m] =="A":
                dessineObjet_AA((m+5)*64,i*-1*64,t)
            elif jeumap2[i][m] =="B":
                dessineObjet_BB((m+5)*64,i*-1*64,t)
    turtle.update()
    turtle.tracer(1)
    
def dessineObjetA(x,y,t):
    hache(x+8,y+4,t)
    
def dessineObjetB(x,y,t):
    sword(x+2,y+4,t)

def dessineObjet_AA(x,y,t):
    fleche(x+4,y+8,t)

def dessineObjet_BB(x,y,t):
    arc(x+32,y+8,t)

#pour dessiner les case vert autour des choix
def dessinecadre(l,c,t,choix,choix2):
    turtle.tracer(0)
    for ligne in range(len(choix)):
        for colonne in range(len(choix[ligne])):
            if choix[ligne][colonne]=="x":
                t.up()
                t.goto((colonne-13)*64,(ligne*-1)*64)
                t.down()
                t.color(c)
                t.width(10)
                for i in range(4):
                    t.forward(l)
                    t.left(90)
    for ia in range(len(choix2)):
        for ma in range(len(choix2[ia])):
            if choix2[ia][ma]=="x":
                t.up()
                t.goto((ma+5)*64,(ia*-1)*64)
                t.down()
                t.color(c)
                t.width(10)
                for i in range(4):
                    t.forward(l)
                    t.left(90)
    turtle.update()
    turtle.tracer(1)

#pour calculer la position de clique du souris
def pos(x,y):
    global jeumap,choixmap,cA,cB,cAA,cBB,jeumap2,choixmap2,choisis,fin
    if not fin: #Si le jeu est fini on a pas besoin de continuer
        xpos=int(x//block)
        ypos=int(y//block)
        if (xpos<=-5 and xpos>=-13) and (ypos>=-2 and ypos<=0)and choixmap[ypos*-1][xpos+13] !="x" and choisis!=2: 
            choisis=1
            if jeumap[ypos*-1][xpos+13] =="A":
                cA+=1
                choixmap[ypos*-1][xpos+13] ="x"

            if jeumap[ypos*-1][xpos+13] =="B":
                cB+=1
                choixmap[ypos*-1][xpos+13] ="x"
            
        if (xpos<=13 and xpos>=5) and (ypos>=-2 and ypos<=0) and choixmap2[ypos*-1][xpos-5] !="x" and choisis !=1:
                choisis=2
                if jeumap2[ypos*-1][xpos-5] =="A":
                    cAA+=1
                    choixmap2[ypos*-1][xpos-5] ="x"

                if jeumap2[ypos*-1][xpos-5] =="B":
                    cBB+=1
                    choixmap2[ypos*-1][xpos-5] ="x"
        dessinecadre(62,(0,255,0),toutline,choixmap,choixmap2)
        terrortxt.clear()
        tcompteur.clear()
        tcompteur.write(f"A:{max(cA, cAA)} B:{max(cB,cBB)}",font=("Arial", 16, "normal")) #Pour afficher le nombre de a et b choisis (max pour choisir lensemble correcte)

def quitter():
    wind.bye()

#compter le nombre de a et b qui reste
def compteur(jeu):
    a=0
    b=0
    for m in jeu:
        for j in m:
            if j=="A":
                a+=1
            elif j=="B":
                b+=1
    return a,b

#initialiser les pen
def inits(t):

    t.reset()
    t.speed(0)
    t.penup()
    t.goto(-60,0)
    t.pendown()
    t.hideturtle()

#La bulle de texte pour steve
def bubblespeech(t):

    t.penup()
    t.forward(-10)
    t.left(90)
    t.forward(35)
    t.right(90)
    t.pendown()
    t.fillcolor(255,255,255)
    t.begin_fill()
    for i in range(2):
        t.forward(300)
        t.right(90)
        t.forward(60)
        t.right(90)
    t.end_fill()
    t.begin_fill()
    t.right(90)
    t.forward(60)
    t.right(20)
    t.forward(50)
    t.left(140)
    t.forward(100)
    t.right(50)
    t.end_fill()
    t.penup()
    t.goto(-60,-20)
    t.pendown()

#Quand çest la tour de lordinateur
def tourordi():
        global jeumap,jeumap2,fin
                            
        #compte les a et b restant des 2 ensembles                    
        nombre_de_a,nombre_de_b=compteur(jeumap)  
        nombre_de_aa,nombre_de_bb=compteur(jeumap2)

        #si il y a aumoins un ensemble non vide dans les 2 types densembles    
        if (nombre_de_aa>=regle[0] or nombre_de_bb>=regle[0]) and (nombre_de_a>=regle[0] or nombre_de_b>=regle[0]):
                if random.randint(0,1)==0:
                    #lordinateur decide combien en prendre
                    ordicha,ordichb=ordiJoue(nombre_de_a,nombre_de_b,regle)

                    #on mets a jour le map avec les choix de lordinateur
                    while ordicha>0 or ordichb>0:
                        for m in range(len(jeumap)):
                            for n in range(len(jeumap[m])):
                                if jeumap[m][n]=="A"and ordicha>0:
                                    jeumap[m][n]="-"
                                    ordicha-=1
                                elif jeumap[m][n]=="B"and ordichb>0:
                                    jeumap[m][n]="-"
                                    ordichb-=1
                else:
                    ordicha,ordichb=ordiJoue(nombre_de_aa,nombre_de_bb,regle)
                    while ordicha>0 or ordichb>0:
                        for m in range(len(jeumap)):
                            for n in range(len(jeumap2[m])):
                                if jeumap2[m][n]=="A"and ordicha>0:
                                    jeumap2[m][n]="-"
                                    ordicha-=1
                                elif jeumap2[m][n]=="B"and ordichb>0:
                                    jeumap2[m][n]="-"
                                    ordichb-=1
        elif nombre_de_a>=regle[0] or nombre_de_b>=regle[0]: #Si la deuxieme ensemble est vide 
            ordicha,ordichb=ordiJoue(nombre_de_a,nombre_de_b,regle)
            while ordicha>0 or ordichb>0:
                for m in range(len(jeumap)):
                    for n in range(len(jeumap[m])):
                        if jeumap[m][n]=="A"and ordicha>0:
                            jeumap[m][n]="-"
                            ordicha-=1
                        elif jeumap[m][n]=="B"and ordichb>0:
                            jeumap[m][n]="-"
                            ordichb-=1
        elif (nombre_de_aa>=regle[0] or nombre_de_bb>=regle[0]): #Si la premiere ensemble est vide 
                    ordicha,ordichb=ordiJoue(nombre_de_aa,nombre_de_bb,regle)
                    while ordicha>0 or ordichb>0:
                        for m in range(len(jeumap)):
                            for n in range(len(jeumap2[m])):
                                if jeumap2[m][n]=="A"and ordicha>0:
                                    jeumap2[m][n]="-"
                                    ordicha-=1
                                elif jeumap2[m][n]=="B"and ordichb>0:
                                    jeumap2[m][n]="-"
                                    ordichb-=1
                        
        else:
                fin=True #fin donc on le met a true
                wind.clear() #on efface tout dans la fenetre
                victoire() 
       

        nombre_de_a,nombre_de_b=compteur(jeumap) 
        nombre_de_aa,nombre_de_bb=compteur(jeumap2)

        #si il n'est plus possible de joeur apres que lordinateur a joeur on a perdu
        if not(nombre_de_a>=regle[0] or nombre_de_b>=regle[0]) and not(nombre_de_aa>=regle[0] or nombre_de_bb>=regle[0]):
                fin=True
                wind.clear()
                perte()
def attaque():
    global temps_debut,regle,cA,cB,choixmap,choisis,choixmap2,cAA,cBB,fin
    if not fin:
        orditxt.clear()
        if time.time()-temps_debut>1: # sans cette delais lutilisateur peut casser le jeu si il spam "l"
            temps_debut=time.time()
            inits(terrortxt)
            if not(cA not in regle and cA!=0) and not((cB !=cA and cB!=0 and cA!=0) or cB==cA==0 or (cB not in regle and cB!=0)): #si le choix de lutilisateur respecte les regles
                for m in range(len(choixmap)):
                    for n in range(len(choixmap[m])):
                        if choixmap[m][n]=="x":
                            jeumap[m][n]="-"
                tourordi()#on lance le tour de lordinateur
            elif not(cAA not in regle and cAA!=0) and not((cBB !=cAA and cBB!=0 and cAA!=0) or cBB==cAA==0 or (cBB not in regle and cBB!=0)):
                
                for m in range(len(choixmap2)):
                    for n in range(len(choixmap2[m])):
                        if choixmap2[m][n]=="x":
                            jeumap2[m][n]="-"
                tourordi()
            else: #si les regles ne sont pas respecter
                if ((cAA not in regle and cAA!=0) or (cBB not in regle and cBB!=0)) or ((cA not in regle and cA!=0) or (cB not in regle and cB!=0)): #si l'utilisateur a pas choisis dans les regles
                    bubblespeech(terrortxt)
                    terrortxt.write(f"Tu peux seulement choisir \nentre {regle}!",font=("Arial", 15, "normal"))
                elif (cBB==cAA==0) or  (cB==cA==0): #si l'utilisateur na pas choisis
                    bubblespeech(terrortxt)
                    terrortxt.write('Choisis!',font=("Arial", 30, "normal"))
                elif (cBB !=cAA and cBB!=0 and cAA!=0) or (cB !=cA and cB!=0 and cA!=0): #si lutilisateur a choisis un nombre different de a et b 
                    bubblespeech(terrortxt)
                    terrortxt.write("si tu choisis les 2 chosis \nun nombre egale",font=("Arial", 15, "normal"))    
            
            #on remet les choix a 0
            choisis=0
            cA=0
            cB=0
            cAA=0
            cBB=0
            choixmap=[['-' for _ in range(9)] for _ in range(3)]
            choixmap2=[['-' for _ in range(9)] for _ in range(3)]
            choisis=0
            updt() #on refait les image pour effacer les objets choisis

def updt():
    tc.clear()
    dessineobjet(jeumap,tc)
    toutline.clear()
    
#lordinateur decide comment joeur
def ordiJoue(nombre_de_a,nombre_de_b,regle):
    apossible=True #variable que indique si a est possible
    bpossible=True
    inits(orditxt)
    if nombre_de_a<regle[0]: #si on a moin de A restant que le plus petit choix possible alors a deviens impossible
        apossible=False
    if nombre_de_b<regle[0]:
        bpossible=False
    if  bpossible and apossible:
        if random.randint(0,1)==1:  #on fait un random randint si cest 1 alors on prend de a et de b (on regarde aussi si cela est possible)
            possibilite=[] #on creer une liste avec tous les choix possible

            for i in regle:
                if i<=nombre_de_a and i<=nombre_de_b:
                    possibilite.append(i)

            cA=random.choice(possibilite)#lordinateur choisis une de cest choix
            cB=cA #puisque a et b sont identique on mets cb=ca
            bubblespeech(orditxt)
            orditxt.write(f"lordinateur prend {cA} de A et de B",font=("Arial", 15, "normal"))


        else:
            if random.randint(0,1)==1:
                possibilite=[]

                for i in regle:
                    if i<=nombre_de_a:
                        possibilite.append(i)

                cA=random.choice(possibilite)
                cB=0
                bubblespeech(orditxt)
                orditxt.write(f"lordinateur prend {cA} de A",font=("Arial", 15, "normal"))
            else: 
                possibilite=[]

                for i in regle:
                    if i<=nombre_de_b:
                        possibilite.append(i)

                cB=random.choice(possibilite)
                cA=0 
                bubblespeech(orditxt)
                orditxt.write(f"lordinateur prend {cB} de B",font=("Arial", 15, "normal"))
    elif bpossible:  
        possibilite=[]

        for i in regle:
            if i<=nombre_de_b:
                possibilite.append(i)

        cB=random.choice(possibilite)
        cA=0 
        bubblespeech(orditxt)
        orditxt.write(f"lordinateur prend {cB} de B",font=("Arial", 15, "normal")) 

    else:
        possibilite=[]

        for i in regle:
            if i<=nombre_de_a:
                possibilite.append(i)

        cA=random.choice(possibilite)
        cB=0
        bubblespeech(orditxt)
        orditxt.write(f"lordinateur prend {cA} de A",font=("Arial", 15, "normal"))
        
    return (cA,cB)

#tout les stylo
temps_debut=time.time()
td = Turtle()
tc = Turtle()
toutline=Turtle()
terrortxt=Turtle()
orditxt=Turtle()
tcompteur=Turtle()

#poue pouvoir utiliser les valeur rgb
turtle.colormode(255)

#couleur de fond d'ecrans
turtle.bgcolor((85,63,85))

#initialisations des stylo
inits(toutline)
inits(td)
inits(tc)
inits(tcompteur)
inits(terrortxt)
inits(orditxt)


tcompteur.penup()
tcompteur.goto(0,7*block)
tcompteur.pendown()

#dessine les object et le decor
decor(td)
dessineobjet(jeumap,tc)

#Steve annonce les regles
bubblespeech(terrortxt)
terrortxt.write(f"Tu peux seulement choisir entre \n{regle}! Utilise L pour attaquer!",font=("Arial", 14, "normal"))

fin=False


wind.onclick(pos) #capte les cliques
wind.onkey(quitter,"Escape") #capte escape
wind.onkey(attaque,"l") #capte l
wind.listen() 
turtle.mainloop() #le loop de turtle (tout les onclick onkey sont en loop)


