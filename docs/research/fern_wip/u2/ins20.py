from ins19 import *
X.clear()
def mk2(m,u,l,f,i): return rp(base(*f),(T1,INS[i]),(L,IL[l]),*UPF[u],*MM[m])
s8=mk2('cl2','-','do2',('y','y','k'),'l'); s9=mk2('nn','-','do',('y','yy','-'),'l')
open(S+'/s8.cpp','w').write(s8); open(S+'/s9.cpp','w').write(s9); X['s8']=s8; X['s9']=s9
if __name__=='__main__':
    from ins5 import sh
    sh('s8',s8); sh('s9',s9)
