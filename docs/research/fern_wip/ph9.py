import ph8,re,itertools
from ph8 import *
B0=list(dict.fromkeys(F['00acb738']))[117]; F.clear()
ais=[]
for q in itertools.permutations(['v = (E*)inl;','b = (E*)inl;','cap = 4;','n = 0;']):
    ais.append(list(q))
    if q.index('v = (E*)inl;')<q.index('b = (E*)inl;'): ais.append(['b = v;' if x[0]=='b' else x for x in q])
    else: ais.append(['v = b;' if x[0]=='v' else x for x in q])
fs=['{ f1 = 0; f2 = 0; }','{ f2 = 0; f1 = 0; }','{ f1 = f2 = 0; }','{ f2 = f1 = 0; }']
cur=re.search(r': al\(a\), tag\(t\) (\{[^}]*\}) \};\nstruct R',B0).group(1)
cf=[f for f in fs if f in B0][0]
L=[B0.replace(cur,'{ '+' '.join(x)+' }').replace(cf,f) for x in ais for f in fs]
L+=[x.replace('bool f1','u8 f1').replace('bool f2','u8 f2') for x in L]
print(len(L)); add('00acb738',L)
if __name__=='__main__': run(1500)
