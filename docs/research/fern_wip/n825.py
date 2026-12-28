import os,sys,collections; S=os.environ['S']; sys.path.insert(0,S); from n824 import *
V['acep']=lambda t: V['ac'](t).replace('char* ep; ','').replace(T,T+'  char* ep;\n')
V['acer']=lambda t: V['ac'](t).replace(' int er = 0;',' er = 0;').replace(T,T+'  int er;\n')
V['ace2']=lambda t: V['acep'](t).replace(' int er = 0;',' er = 0;').replace(T,T+'  int er;\n')
B={v:wb(OT,gl=G['g1'],f=V[v]) for v in ('ac','l2','acep','acer','ace2')}
J=[(dc(B[v],n),v+','+str(n)) for v in B for n in range(0,1024,26)]
r=run(AB,YB,J,['-O2']); c=collections.defaultdict(list)
for x in r: c[x[0],x[1].split(',')[0]].append(int(x[1].split(',')[1]))
for k in sorted(c)[:16]: print(k,sorted(c[k])[:12])
