import turtle,polygone
#dessine polygone pour avoir un carré avec contour et rect pour une rectangle sans contour
def dessinendstone(x,y,t):
    polygone.dessinpolygone(4,62,(247, 233, 163),x,y,t)
    polygone.dessinpolygone(4,12,(197, 190, 139),x+40,y+16,t)
    polygone.dessinpolygone(4,10,(197, 190, 139),x+10,y+40,t)
    polygone.dessinpolygone(4,8,(197, 190, 139),x+10,y+10,t)
def obsidien(x,y,t):
    polygone.dessinpolygone(4,62,(0,3,4),x,y,t)
    polygone.rect(16,10,(53,43,75),x+6,y+46,t)
    polygone.rect(10,6,(53,43,75),x+28,y+52,t)
    polygone.rect(10,6,(53,43,75),x+46,y+52,t)
    polygone.rect(20,14,(53,43,75),x+12,y+24,t)
    polygone.rect(8,8,(53,43,75),x+40,y+34,t)
    polygone.rect(8,8,(53,43,75),x+50,y+22,t)
    polygone.rect(8,12,(53,43,75),x+2,y+8,t)
    polygone.rect(24,8,(53,43,75),x+22,y+6,t)
def crystal(x,y,t):
    polygone.dessinpolygone(4,78,(182,103,204),x-10,y-10,t)
    polygone.pizza(6,64,(255,255,255),x+28,y+28,t)
    bedrock(x,y-128,t)

def bedrock(x,y,t):
    polygone.dessinpolygone(4,62,(87, 87, 87),x,y,t)
    polygone.rect(16,10,(51, 51, 51),x+5,y+5,t)
    polygone.dessinpolygone(4,10,(51, 51, 51),x+8,y+40,t)
    polygone.dessinpolygone(4,10,(51, 51, 51),x+24,y+14,t)
    polygone.dessinpolygone(4,10,(51, 51, 51),x+30,y+39,t)
    polygone.rect(14,8,(51, 51, 51),x+20,y+52,t)
    polygone.rect(14,8,(51, 51, 51),x+10,y+30,t)
    polygone.rect(14,8,(51, 51, 51),x+45,y+30,t)
    polygone.rect(14,7,(51,51,51),x+40,y+8,t)
    polygone.rect(17,7,(154, 154, 154),x+40,y+8,t)
    polygone.rect(15,7,(154, 154, 154),x+45,y+48,t)
    polygone.rect(14,7,(154, 154, 154),x+26,y+26,t)
    polygone.rect(14,8,(154, 154, 154),x+3,y+52,t)
def sword(x,y,t):
    bleuf=(13,63,53)
    bleuc=(40,203,172)
    maron=(134,101,36)
    polygone.rect(12,12,bleuf,x,y,t)
    polygone.rect(8,8,maron,x+8,y+8,t)
    polygone.rect(8,8,maron,x+8,y+8,t)
    for i in range(8):
        polygone.rect(12,12,bleuc,x+16+i*4,y+16+i*3,t)
    for i in range(6):
        polygone.rect(8,8,bleuf,x+6+i*3,y+20-i*3,t)
    
def tourobs(x,y,t):
    for i in range(8):
        for m in range(3):
            obsidien(x+m*64,y+i*64,t)
def inventaire(x,y,t): 
    for i in range(9):
        for m in range(3):
            polygone.dessinpolygone(4,62,(139, 139, 139),x+64*i,y+64*m,t)
def chest(x,y,t):
    polygone.dessinpolygone(4,62,(171,121,45),x,y,t)
def stevetete(x,y,t):
    peau=(182,137,108)
    cheveux=(47,32,13)
    oeil=(82,61,136)
    nez=(106,64,47)
    barbe=(65,33,12)
    bouche=(138,76,61)
    #####################
    polygone.rect(64,8,cheveux,x,y,t)
    polygone.rect(64,8,cheveux,x,y-8,t)
    polygone.rect(8,8,cheveux,x,y-16,t)
    polygone.rect(8,8,cheveux,x+56,y-16,t)
    polygone.rect(48,8,peau,x+8,y-16,t)
    #####################
    polygone.rect(64,8,peau,x,y-24,t)
    #####################
    for i in range(2):
        polygone.rect(8,8,peau,x+32*i,y-32,t)
        if i==0:
            polygone.rect(8,8,(255,255,255),x+8+32*i,y-32,t)
            polygone.rect(8,8,oeil,x+16+32*i,y-32,t)
        else:
            polygone.rect(8,8,oeil,x+8+32*i,y-32,t)
            polygone.rect(8,8,(255,255,255),x+16+32*i,y-32,t)
            
        polygone.rect(8,8,peau,x+24+32*i,y-32,t)
    #####################
    polygone.rect(24,8,peau,x,y-40,t)
    polygone.rect(8,8,nez,x+24,y-40,t)
    polygone.rect(24,8,peau,x+40,y-40,t)
    polygone.rect(8,8,nez,x+32,y-40,t)
    #####################
    polygone.rect(16,8,peau,x,y-48,t)
    polygone.rect(8,8,barbe,x+16,y-48,t)
    polygone.rect(16,8,bouche,x+24,y-48,t)
    polygone.rect(8,8,barbe,x+40,y-48,t)
    polygone.rect(16,8,peau,x+48,y-48,t)
    #####################
    polygone.rect(16,8,peau,x,y-56,t)
    polygone.rect(32,8,barbe,x+16,y-56,t)
    polygone.rect(16,8,peau,x+48,y-56,t)
def stevecorps(x,y,t):
    peau=(182,137,108)
    tshirt=(0,175,175)
    polygone.rect(16,8,tshirt,x,y,t)
    polygone.rect(32,8,peau,x+16,y,t)
    polygone.rect(16,8,tshirt,x+48,y,t)
    ########################
    polygone.rect(24,8,tshirt,x,y-8,t)
    polygone.rect(16,8,peau,x+24,y-8,t)
    polygone.rect(24,8,tshirt,x+40,y-8,t)
    ###################
    for i in range(8):
        polygone.rect(64,8,tshirt,x,y-16-8*i,t)
def stevebras(x,y,t):
    peau=(182,137,108)
    tshirt=(0,175,175)
    for i in range(4):
        polygone.rect(32,8,tshirt,x,y-8*i,t)
    ########################
    for i in range(8):
        polygone.rect(32,8,peau,x,y-32-8*i,t)
def stevejambe(x,y,t):
    pantalon=(69,58,165)
    chaussure=(107,107,107)
    for i in range(10):
        polygone.rect(64,8,pantalon,x,y-8*i,t)
    for i in range(2):
        polygone.rect(64,8,chaussure,x,y-80-8*i,t)

def steve(x,y,t):
    stevetete(x,y,t)
    stevecorps(x,y-64,t)
    stevebras(x-32,y-64,t)
    stevebras(x+64,y-64,t)
    stevejambe(x,y-80-64,t)
def middlebedrock(x,y,t):
    for i in range(5):
        bedrock(x+i*64,y,t)
    bedrock(x-64,y+64,t)
    bedrock(x+64*5,y+64,t)
    for i in range(3):
        bedrock(x+64*2,y+64+i*64,t)
def chest(x,y,t):
    polygone.rect(70,84,(39, 35, 28),x,y,t)
    polygone.rect(60,40,(164, 112, 37),x+5,y+5,t)
    polygone.rect(60,7,(39, 35, 28),x+5,y+38,t)
    polygone.rect(60,40,(164, 112, 37),x+5,y+40,t)
    polygone.rect(55,35,(65, 39, 0),x+7.4,y+42,t)
    polygone.rect(15,6,(141, 141, 141),x+27,y+31,t)
    polygone.rect(15,8,(141, 141, 141),x+27,y+78,t)
    polygone.rect(60,2,(0, 0,0),x+5,y+39,t)

def arc(x, y, t):
    s = 4
    bois = (164, 112, 37)
    ombre = (65, 39, 0)
    corde = (220, 220, 220)
    
    polygone.rect(s, s, bois, x - 1*s, y + 0*s, t) 
    polygone.rect(s, s, bois, x - 2*s, y + 1*s, t)
    polygone.rect(s, s, bois, x - 2*s, y + 2*s, t)
    polygone.rect(s, s, bois, x - 4*s, y + 3*s, t)
    polygone.rect(s, s, bois, x - 4*s, y + 4*s, t) 
    polygone.rect(s, s, bois, x - 3*s, y + 2*s, t)
    polygone.rect(s, s, bois, x - 5*s, y + 4*s, t)
    polygone.rect(s, s, bois, x - 6*s, y + 5*s, t)
    polygone.rect(s, s, bois, x - 6*s, y + 6*s, t)
    polygone.rect(s, s, bois, x - 7*s, y + 6*s, t)
    polygone.rect(s, s, bois, x - 6*s, y + 7*s, t)
    polygone.rect(s, s, bois, x - 5*s, y + 8*s, t)
    polygone.rect(s, s, bois, x - 4*s, y + 9*s, t)
    polygone.rect(s, s, bois, x - 3*s, y + 10*s, t)
    polygone.rect(s, s, bois, x - 2*s, y + 10*s, t)
    polygone.rect(s, s, bois, x - 1*s, y + 11*s, t) 
    

    for i in range(1, 11):
        polygone.rect(2, s, corde, x - 1*s, y + i*s, t)
def fleche(x,y,t):
    bois = (164, 112, 37)
    blanc = (255, 255, 255)
    polygone.rect(5,5,blanc,x,y,t)
    polygone.rect(5,5,blanc,x+5,y-5,t)
    polygone.rect(10,10,blanc,x+5,y,t)
    for i in range(7):
        polygone.rect(5,5,bois,x+15+i*5,y+10+i*5,t)
    polygone.rect(20,5,blanc,x+35,y+40,t)
    polygone.rect(5,20,blanc,x+45,y+30,t)
    polygone.rect(5,5,blanc,x+50,y+45,t)
def hache(x,y,t):
    bois = (164, 112, 37)
    bleu= (84, 214, 172)
    bleuf= (19, 43, 36)
    s = 4
    for i in range(10):
        polygone.rect(s*2, s*2, bois, x + i * s, y + i * s, t)

    polygone.rect(s*2, s*2, bleu, x + 8*s, y + 8*s, t)     
    polygone.rect(s*2, s*2, bleu, x + 9*s, y + 7*s, t)     
    polygone.rect(s*2, s*2, bleu, x + 7*s, y + 9*s, t)     
    polygone.rect(s*2, s*2, bleu, x + 7*s, y + 11*s, t)   
    polygone.rect(s*2, s*2, bleu, x + 5*s, y + 9*s, t)     
    polygone.rect(s, s, bleu, x + 6*s, y + 11*s, t)  
    polygone.rect(2*s, s, bleuf, x + 5*s, y + 8*s, t)    
    polygone.rect(s, 2*s, bleuf, x + 4*s, y + 9*s, t)      
    polygone.rect(s, s, bleuf, x + 5*s, y + 11*s, t)      
    polygone.rect(s, s, bleuf, x + 6*s, y + 12*s, t)       
    polygone.rect(2*s, s, bleuf, x + 7*s, y + 13*s, t)    
    polygone.rect(s, 2*s, bleuf, x + 9*s, y + 11*s, t)     
    polygone.rect(s, 2*s, bleuf, x + 11*s, y + 7*s, t)     
    polygone.rect(2*s, s, bleuf, x + 9*s, y + 6*s, t)
    
def mcB(x,y,t):
    block=64
    for i in range(7):
        bedrock(x,y-i*block,t)
    for i in range(3):
        bedrock(x+block,y-i*block*3,t)
        bedrock(x+2*block,y-i*block*3,t)
    for i in range(2):
        bedrock(x+3*block,y-i*block-block,t)
        bedrock(x+3*block,y-i*block-block*4,t)

def mcR(x,y,t):
    block=64
    for i in range(7):
        obsidien(x,y-i*block,t)
    for i in range(2):
        obsidien(x+block,y-i*block*3,t)
        obsidien(x+2*block,y-i*block*3,t)
    obsidien(x+3*block,y-block,t)
    obsidien(x+3*block,y-2*block,t)
    for i in range(3):
        obsidien(x+3*block,y-(4+i)*block,t)
def mcA(x,y,t):
    block=64
    for i in range(2):
        dessinendstone(x+block,y-i*block*3,t)
        dessinendstone(x+block*2,y-i*block*3,t)
    for i in range(6):
        dessinendstone(x,y-i*block-block,t)
    for i in range(6):
        dessinendstone(x+block*3,y-i*block-block,t)
def mcV(x,y,t):
    block=64
    for i in range(2):
        stevetete(x+i*block,y-i*block*3+block,t)
        stevetete(x+i*block,y-block-i*block*3,t)
        stevetete(x+i*block,y-i*block*3,t)
    stevetete(x+block*2,y-block*5,t)
    for i in range(2):
        stevetete(x-i*block+block*4,y-i*block*3+block,t)
        stevetete(x-i*block+block*4,y-block-i*block*3,t)
        stevetete(x-i*block+block*4,y-i*block*3,t)
def mcO(x,y,t):
    block=64
    polygone.rect(224,224,(182,103,204),x-2*block+16,y-2*block+16,t)
    polygone.pizza(6,block*3-10,(0,0,0),x,y,t)
    
def mcex(x,y,t):
    block=64
    for i in range(5):
        chest(x,y-block*i,t)
    sword(x,y-block*6,t)

def victoire():
    turtle.setup(1920,1080)  
    t = turtle.Turtle()
    turtle.tracer(0)
    block=64
    y=block*4
    mcB(block*-14,y,t)
    mcR(block*-9,y,t)
    mcA(block*-4,y,t)
    mcV(block,y,t)
    mcO(block*9,y-block*2,t)
    mcex(block*12+16,y,t)
    turtle.update()
    turtle.done()

def perte():
    screen = turtle.Screen()
    turtle.setup(409,498)  
    t = turtle.Turtle()
    screen.bgpic("perte.gif")
    turtle.done()



