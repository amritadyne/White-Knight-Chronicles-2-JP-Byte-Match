from h69 import *
W='#include "wkc2.h"\n'
T={}
HD='struct T { u32 z; char p[208]; u16 next; };\nextern "C" int fn_00330e20(T*);\nstruct P { T* base; };\n'
LP={'a':'int k = 0; for (T* e = first(); e; e = next(e)) { if (id == fn_00330e20(e)) { if (k++ == n) return X; } } return 0;',
 'b':'int k = 0; T* e = first(); while (e) { if (id == fn_00330e20(e)) { if (k++ == n) return X; } e = next(e); } return 0;',
 'c':'int k = 0; for (u32 e = first(); e; e = next(e)) { if (id == fn_00330e20((T*)e)) { if (k++ == n) return X; } } return 0;',
 'd':'int k = 0; for (T* e = first(); e; e = next(e)) { T* c = e; if (id == fn_00330e20(c)) { if (k++ == n) return X; } } return 0;',
 'e':'int k = 0; T* c; for (T* e = first(); (c = e) != 0; e = next(c)) { if (id == fn_00330e20(c)) { if (k++ == n) return X; } } return 0;',
 'f':'int k = 0; T* e; for (e = first(); ; e = next(e)) { if (!e) return 0; if (id == fn_00330e20(e)) { if (k++ == n) return X; } }',
 'g':'int k = 0; u16 i = head; while (T* e = at(i)) { if (id == fn_00330e20(e)) { if (k++ == n) return X; } i = e->next; } return 0;',
 'h':'int k = 0; T* e = first(); T* r = 0; while (e) { r = e; if (id == fn_00330e20(e)) { if (k++ == n) return r; } e = next(e); r = 0; } return r;'}
for (lk,l),(j,at),ir,orr in itertools.product(LP.items(),enumerate(['if (i == 0) return 0; return &pool->base[i - 1];','return i ? &pool->base[i - 1] : 0;']),('T*','u32','void*'),('T*','u32','void*')):
 for ut in ('u16',):
  for o in (0,1,2):
   aty='u32' if lk=='c' else 'T*'
   at2=at.replace('return &pool->base[i - 1]','return ('+aty+')&pool->base[i - 1]').replace('? &pool->base[i - 1]','? ('+aty+')&pool->base[i - 1]')
   x=l.replace('X','('+ir+')e').replace('return r','return ('+ir+')r')
   T[f'{lk}{j}{ir[0]}{orr[0]}{o}']=W+HD+'struct L { u16 head; u16 a, b, c, d, e; P* pool; inline '+aty+' at('+ut+' i) { '+at2+' } inline '+aty+' first() { return at(head); } inline '+aty+' next('+aty+' e) { return at(((T*)e)->next); } inline '+ir+' find(int id, int n) { '+('if (!id) return 0; ' if o==0 else '')+x+' } };\nstruct A { char p[16]; L l; };\nextern "C" '+orr+' fn_0031ac30(A* a, int id, int n) { '+['return (OR)a->l.find(id, n);','if (!id) return 0; return (OR)a->l.find(id, n);','OR r = 0; if (id) r = (OR)a->l.find(id, n); return r;'][o].replace('OR',orr)+' }\n'
r=sorted(E3(0x31ac30,T)); seen=set(); print(len(r),[x[2][-200:] for x in r if x[0]>1e8][:1])
for x in r:
    if x[1][0]+x[1][2:4] not in seen and x[0]<1e8 and len(seen)<14: seen.add(x[1][0]+x[1][2:4]); print(x[0],x[1],end=' ')
sv(0x31ac30,T,1)
