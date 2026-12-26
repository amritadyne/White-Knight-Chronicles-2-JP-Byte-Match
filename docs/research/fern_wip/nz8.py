import nz7; from nz7 import *
G={a:[x[1] for x in v] for a,v in F.items()}; F.clear()
IN2=INL+['static inline void ns(A* d, const char* s) { fn_00ac7a50(d->n, s, 8); }\n','static inline void ns(A& d, const char* s) { fn_00ac7a50(d.n, s, 8); }\n','static inline void ns(char* d, const char* s) { d[0] = 0; fn_00ac7a50(d, s, 8); }\n','static inline void ns(char* const d, const char* const s) { fn_00ac7a50(d, s, 8); }\n','static inline void ns(void* d, const char* s) { fn_00ac7a50((char*)d, s, 8); }\n','static inline void ns(A* d, const char* s) { d->n[0] = 0; fn_00ac7a50(d->n, s, 8); }\n']
def var(s,idx):
  for i,il in enumerate(IN2):
    q=fixr(s,i); o=inl; assert o in q
    q=q.replace(o,'')
    k=q.index('struct T {'); q=q[:k]+il+q[k:]
    if 'A* d' in il: q=q.replace('ns(at.n,','ns(&at,')
    if 'A& d' in il: q=q.replace('ns(at.n,','ns(at,')
    if '[0] = 0' in il: q=q.replace('at.n[0] = 0; ','')
    yield q
    if 'at.r = 16; ns' in q: yield q.replace('at.n[0] = 0; at.r = 16; ','at.r = 16; at.n[0] = 0; ')
for s in (G['00adf308'][36],G['00adf308'][2]):
  for q in var(s,0): F.setdefault('00adf308',[]).append(('',q))
for s in G['00adf134'][12:16]:
  for q in var(s,0):
    F.setdefault('00adf134',[]).append(('',q))
    e=q.rindex('fn_00bcdd90(r)); '); tail=q[e:]
    for a,b in (('t->c.b = xb; t->c.a = xa; ','t->c.a = xa; t->c.b = xb; '),('t->c.a = xa; t->c.b = xb; ','t->c.b = xb; t->c.a = xa; ')):
      if a in tail: F['00adf134'].append(('',q[:e]+tail.replace(a,b)))
s=G['00adf7ac'][0]
for a,b in (('u32 st[5]; }; extern','char* st[5]; }; extern'),('u32 st[5]; }; extern','void* st[5]; }; extern')):
  for pt in ('u64, u64, const','void*, u64, const','char*, u64, const'):
    q=s.replace(a,b).replace('int, u64, u64, const','int, '+pt)
    F.setdefault('00adf7ac',[]).append(('',q.replace('pq.st[p]','(%s)pq.st[p]'%pt.split(',')[0])))
q=s.replace('int, u64, u64, const','int, void*, u64, const').replace('pq.st[p]','(void*)pq.st[p]'); F['00adf7ac'].append(('',q))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],80); print([(x[0],x[2][-7:-4]) for x in r][:4])
