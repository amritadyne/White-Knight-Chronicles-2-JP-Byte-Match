import sys
import m84; from m84 import *
wh=sys.argv[1]; f,b,o=map(int,sys.argv[2:5])
E={'00c238b0':'struct E { u32 k; u32 v; };\n','00c236ac':'struct E { u8 k; u16 a, b; };\n'}[wh]
fs=[];nm=[]
def G(w,FS,D=0,th=0):
    k=f*len(BW)*len(OUT)+b*len(OUT)+o
    T=bat.target(w); R=[]
    for ff in range(len(FW)):
        for bb in range(len(BW)):
            kk=ff*len(BW)*len(OUT)+bb*len(OUT)+o
            r=compf('fn_'+w,kk,W+FS[kk].replace('@','fn_'+w),['-O2'])
            R.append('%4d'%bat.sc(T,r[1]))
        R.append('\n')
    print(' '.join(R))
    open(S+'/h_%s.cpp'%w,'w').write(W+FS[k].replace('@','fn_'+w)); return (1,k,0,'')
m84.G=G
m84.go_(wh,E)
