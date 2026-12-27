import os,itertools,bat
S=os.environ['S']; s=open(S+'/keep/hj_00a5b554.cpp').read()
g='Iq q; Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); q.a.a = i.a; q.a.b = i.b; q.c = b->m_300; q.d = b->m_304; q.f = 0; q.h = b->m_292;'
assert g in s
IL='static inline void gj(Pq* o, Ob* b) { Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); o->a = i.a; o->b = i.b; }\nstatic inline void gk(Iq* q, Ob* b) { Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); q->a.a = i.a; q->a.b = i.b; q->c = b->m_300; q->d = b->m_304; q->f = 0; q->h = b->m_292; }\nstatic inline Pq gi(Ob* b) { Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); return i; }\n'
V=[]
for t in ('Ob*','int'):
 for th in ('Ob*','int'):
  for nm in ('Iq q; gj(&q.a, b); q.c = b->m_300; q.d = b->m_304; q.f = 0; q.h = b->m_292;','Iq q; gk(&q, b);','Iq q; q.a = gi(b); q.c = b->m_300; q.d = b->m_304; q.f = 0; q.h = b->m_292;'):
   for m16 in ('Ob*','int'):
    x=s.replace(g,nm).replace('void f(Ar*',IL+'void f(Ar*')
    x=x.replace('Ob* m_292',t+' m_292').replace('Ob* h; }',th+' h; }').replace('q.h = b->m_292','q.h = (%s)b->m_292'%th).replace('q->h = b->m_292','q->h = (%s)b->m_292'%th).replace('Ob* m_16; }; struct Bk',m16+' m_16; }; struct Bk').replace('Ob* b = o->m_16','Ob* b = (Ob*)o->m_16').replace('c.m_16 = b->m_292','c.m_16 = (%s)b->m_292'%m16)
    V.append(x)
r,D=bat.score('00a5b554',V,fl=['-O2']); b=r.index(min(r)); print(r); bat.show('00a5b554',D[b],1200); open(S+('/gm/u2_%s.cpp' if min(r)==0 else '/keep/hz_%s.cpp')%'00a5b554','w').write(V[b])
