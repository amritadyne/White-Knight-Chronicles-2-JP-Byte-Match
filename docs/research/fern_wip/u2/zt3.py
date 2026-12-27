import os
ZS=open(os.environ['S']+'/u2/zt2.py').read(); ZI=ZS.index('# 57f30'); ZJ=ZS.index('# 56ef8')
ZT=ZS[ZI:ZJ].replace("u32 m_148;","PT m_148;").replace("A('00a57f30','Ob* o, u32 b, u32 c, void* x','P2ObjjPv',O,'int',900)","O=[(a.replace('PT','void*'),b) for a,b in O]\nA('00a57f30','Ob* o, u32 b, void* c, void* x','P2ObjPvS1_',O,'int',900)")
exec(ZS[:ZI]); exec(ZT)
z=open(os.environ['S']+'/keep/hj_00a38cd0.cpp').read()
import bat
V=[]
F1=' Pp i; __builtin_memcpy(&i.a, &m->m_4, 4); __builtin_memcpy(&i.b, &m->m_8, 4);'
assert F1 in z
b0=z.replace('const Mg* m) {','const Mg* m0) {')
for a in ('const Mg* m = m0;'+F1.replace('m->','m0->'),F1.replace('m->','m0->')+' const Mg* m = m0;',F1.replace('m->','m0->')+' const Mg* const m = (const Mg*)(u32)m0;',F1.replace('m->','m0->')+' const Mg& r = *m0; const Mg* m = &r;'):
    V.append(b0.replace(F1,a)); V.append(b0.replace(F1,a).replace('m->m_12)','m0->m_12)')); V.append(b0.replace(F1,a).replace('m->m_1, 1536, m->m_12)','m0->m_1, 1536, m->m_12)'))
V.append(b0.replace(F1,' ini(m0);').replace('m->','m0->'))
IN='static inline Pp gp(const Mg* m) { Pp i; __builtin_memcpy(&i.a, &m->m_4, 4); __builtin_memcpy(&i.b, &m->m_8, 4); return i; }\nstatic inline void gq(Pp* i, const Mg* m) { __builtin_memcpy(&i->a, &m->m_4, 4); __builtin_memcpy(&i->b, &m->m_8, 4); }\nstatic inline void lg(u32 id, const Mg* m) { if (g_01534420_) g_01534420_->m_24(id & 0x3fffffff, m->m_1, 1536, m->m_12); }\n'
q=z.replace('int f(Cx*',IN+'int f(Cx*')
V+=[q.replace(F1,' Pp i = gp(m);'),q.replace(F1,' Pp i; gq(&i, m);')]
L='if (c->m_1092 != 2 && g_01534420_) g_01534420_->m_24(c->m_1096 & 0x3fffffff, m->m_1, 1536, m->m_12);'; assert L in q
for w in (q,q.replace(F1,' Pp i = gp(m);'),q.replace(F1,' Pp i; gq(&i, m);')): V.append(w.replace(L,'if (c->m_1092 != 2) lg(c->m_1096, m);'))
r,D=bat.score('00a38cd0',V,fl=['-O2']); print(r)
if 0 in r: open(os.environ['S']+'/gm/u2_00a38cd0.cpp','w').write(V[r.index(0)])
