import re,sys
exec(open('/tmp/claude-0/s/551377546439/scratchpad/h92.py').read().split("r=sorted(E3")[0])
T={}
# e as u32 seemed nearer
for (lk,at),ir,orr,cst in itertools.product(enumerate(['if (i == 0) return 0; return (u32)&pool->base[i - 1];','return i ? (u32)&pool->base[i - 1] : 0;','if (i) return (u32)&pool->base[i - 1]; return 0;','if (i == 0) return 0; return (u32)pool->base + (i - 1) * 216;','if (i == 0) return 0; return (u32)pool->base + i * 216 - 216;']),('T*','u32'),('T*','u32','void*'),(0,1)):
 for li,l in enumerate(['for (u32 e = first(); e; e = next(e)) { if (id == fn_00330e20((T*)e)) { if (k++ == n) return X; } } return 0;','u32 e = first(); while (e) { T* t = (T*)e; if (id == fn_00330e20(t)) { if (k++ == n) return X; } e = nx(t); } return 0;','u32 e = first(); while (e) { T* t = (T*)e; if (id == fn_00330e20(t)) { if (k++ == n) return Y; } e = nx(t); } return 0;','for (u32 e = first(); e; e = next(e)) { if (id == fn_00330e20((T*)e)) { if (k++ != n) continue; return X; } } return 0;','for (u32 e = first(); e; e = next(e)) { if (fn_00330e20((T*)e) != id) continue; if (k++ == n) return X; } return 0;']):
  for o in (0,1):
   x='int k = 0; '+l.replace('X','('+ir+')e').replace('Y','('+ir+')t')
   T[f'{li}{lk}{ir[0]}{orr[0]}{o}{cst}']=W+HD+'struct L { u16 head; u16 a, b, c, d, e; P* pool; inline u32 at(u16 i) { '+at+' } inline u32 first() { return at(head); } inline u32 nx(T* t) { return at(t->next); } inline u32 next(u32 e) { return at(((T*)e)->next); } inline '+ir+' find(int id, int n) { '+('if (!id) return 0; ' if o==0 else '')+x+' } };\nstruct A { char p[16]; L l; };\nextern "C" '+orr+' fn_0031ac30(A* a, int id, int n) { '+['return (OR)a->l.find(id, n);','if (!id) return 0; return (OR)a->l.find(id, n);'][o].replace('OR',orr)+' }\n'
sv(0x31ac30,T,8)
