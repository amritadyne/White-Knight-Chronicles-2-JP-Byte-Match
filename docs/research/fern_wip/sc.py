import sys,importlib
def scores(mod,x,k=30,d=0,F=None):
    from chain import go,flags
    flags(['-O3']); return go(x,F[x],k,d)
