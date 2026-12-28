import sys; sys.argv=['x','1']
import f20,itertools; from f20 import *
T=bat.target('002063b8'); h=mk('002063b8'); K=('b3','m4','nc','-',('z','-','-'),'-','nx','-','rq','u32','v','-','gnr','fa','r','f','kr','b')
J=[]
for sl,so,ip,sv,l,ini in itertools.product([x for x in SL if x[0]=="W"],SO,IP,SV,LF,('-','d')):
    if (so!='gnr')+(ip!='v')+(sv!='-')+(l!='nx')+(ini!='-')>1: continue
    k=list(K); k[13]=sl;k[12]=so;k[10]=ip;k[11]=sv;k[6]=l;k[5]=ini; J.append(tuple(k))
def g(k):
    s=h(k); r=compf('002063b8',J.index(k),s,['-O2']) if s else 'n'; return (9999,0,k) if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),k,s)
with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(g,J))
print(len(J)); D={}
for z in Z: D.setdefault(z[2][13],[]).append(z[0])
print({k:min(v) for k,v in D.items()}); print(*[z[:3] for z in Z[:5]],sep='\n')
if Z[0][0]<14: open(S+'/fam_002063b8_%03d.cpp'%Z[0][0],'w').write(Z[0][3])
