import nq2,itertools,random; from nq2 import *
z=body(F['00b76218'][50][1]); F.clear(); random.seed(3)
a=z.index('t->mx = mx;') if z.index('t->mx = mx;')<z.index('t->st = 0;',z.index('int f(')) else z.index('t->st = 0;',z.index('int f('))
hd=z[:a]
OO=[]
for p in itertools.permutations(['s','n']):
  for pos in itertools.product(range(5),repeat=2):
    q=['mx','cv','eq','port']
    for x,i in sorted(zip(p,pos),key=lambda t:-t[1]): q.insert(i,x)
    for fp in ('f',): 
      for o in (q+['f']+['st','a','b','c'],['st','a','b','c']+q+['f']): OO.append(' '.join(o))
OO=list(dict.fromkeys(OO))
L1=[LL[0],'for (IT i = 0; i < c; i++) { u64 k = 127; if (i + 1 == c) k = LAST; p->d[i] = k; } ',LL[1],'for (IT i = 0; i < c; i++) { if (i + 1 != c) p->d[i] = 127; else p->d[i] = LAST; } ','IT i = 0; while (i < c) { i++; if (i == c) p->d[i - 1] = LAST; else p->d[i - 1] = 127; } ','for (IT i = 0; i < c; i++) { if (i + 1 == c) { p->d[i] = LAST; continue; } p->d[i] = 127; } ','for (IT i = 0; i < c; i++) p->d[i] = (i + 1 == c) ? LAST : 127; ']
def nl(s,k,it):
    i=s.index('for (u32 i = 0; i < c'); j=s.index('li2(p);'); return s[:i]+L1[k].replace('IT',it).replace('LAST','((u64)(u32)p->d & ~7ULL) | 3')+s[j:]
for i,o in enumerate(OO): C('00b76218','P1RjP2Sp',hd+' '.join(base[x] for x in o.split())+' return 0; }')
for k in range(len(L1)):
  for it in ('int','u32'): C('00b76218','P1RjP2Sp',nl(z,k,it))
if __name__=='__main__':
  print(len(OO)); r=par('00b76218',F['00b76218'],60); t=[(x[0],int(x[2][-7:-4])-900) for x in r]; print(t[:12]); print([x for x in t if x[1]>=len(OO)]); print([OO[x[1]] for x in t[:6] if 0<=x[1]<len(OO)])
