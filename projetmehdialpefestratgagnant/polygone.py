import turtle,math

#pour dessiné des polygone (utilisé seulement pour faire des carré dans ce programme)
#cette fonction est copié collé (De notre reponse) d'une exercice sur turtle ou il etait demander de faire une polygone
def dessinpolygone(nbcote,l,color,x,y,t):
    distance=l

    degree=180-(nbcote-2)*180//nbcote
    t.hideturtle()
    t.speed(0)
    turtle.colormode(255)
    t.width(2)
    t.pencolor(10,10,10)
    t.fillcolor(color)
    t.up()
    t.goto(x,y)
    t.down()
    t.begin_fill()
    for i in range(nbcote):
            t.forward(distance)
            t.left(degree)
    t.end_fill()
    t.forward(distance)

#pour faire des rectangles
def rect(Long,larg,color,x,y,t):
    degree=90
    t.hideturtle()
    t.speed(0)
    turtle.colormode(255)
    t.pencolor("black")
    t.width(0)
    t.fillcolor(color)
    t.pencolor(color)
    t.up()
    t.goto(x,y)
    t.down()
    t.begin_fill()
    for i in range(2):
            t.forward(Long)
            t.left(degree)
            t.forward(larg)
            t.left(degree)
    t.end_fill()
    t.width(0)
    t.forward(Long)

#utilisé pour faire les crystal
#nbcote=nombre de triangle pour faire 
def pizza(nbcote,l,color,x,y,t):
    degree=360//nbcote
    t.speed(1)
    turtle.colormode(255)
    t.pencolor(color)
    t.width(2)
    t.up()
    t.goto(x,y)
    t.down()
    t.left(180)
    for i in range(nbcote):
            for m in range(3):#fais des triangles
                t.forward(l)
                t.left(120)
            t.left(degree)   
    t.up() 
    t.home()
    t.down()