def mex(l):
    for i in range(len(l)):
        if i not in l:
            return i
    return len(l)
def tableValNim(a,b):
    global regle
    # initialisation de toutes les cases à zéro
    tab = [[0 for i in range(b+1)] for j in range(a+1)]

    # cas b = 0
    for i in range(a+1):
        cpp=[]
        for m in regle:
            if i-m>=0 :
                    cpp.append(tab[i-m][0])
        tab[i][0] = mex(cpp)

    # les autres cases
    for j in range(1,b+1):
        for i in range(a+1):
            # liste de tous les coups possibles pour la case (i,j)
            # on peut jouer les valeurs de 1 à i et de 1 à j
            cp = []
            # on joue dans le tas i
            for m in regle:
                if i-m>=0 :
                    cp.append(tab[i-m][j])
            # on joue dans le tas j
            for m in regle:
                if j-m>=0 :
                    cp.append(tab[i][j-m])
            # on joue dans les deux tas
            for m in regle:
                if i-m>=0 and j-m>=0 :
                    cp.append(tab[i-m][j-m])
            # on prend le mex
            tab[i][j] = mex(cp)
    print(tab)
    return tab
def afficheTableWythoff(t):
    for i in range(len(t)-1,-1,-1):
        print(t[i])
def ordiCommence(a1,b1,a2,b2,v1,v2):
    if v1[a1][b1]^v2[a2][b2]!=0:
        return True
    return False
regle=[5,7]
v=tableValNim(8,12)
v2=tableValNim(8,11)
print(ordiCommence(3,6,7,6,v,v2))