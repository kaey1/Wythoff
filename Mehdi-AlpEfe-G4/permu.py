def permutations(l):
    if len(l)==0:
        return [[]]
    if len(l)==1:
        return [l]
    l1=permutations(l[:-1])
    l2=l[-1]
    nl=[]
    for i in range(len(l1)):
        for m in range (len(l1[i])+1):
            templ=l1[i].copy()
            templ.insert(m,l2)
            nl.append(templ)
    return nl.sort()
