exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
LE='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
H=LE+'struct Wx { u32 m_0; };\n'
T='le(%s) != 0x44584753'
O=[]
for c in ('&p','(void*)&p','(u32)&p'):
  for r in ('0','(Wx*)0'):
    O+=['if (!%s) return %s; else if (%s) return %s; else return (Wx*)&p;'%(c,r,T%'p.m_0',r),'const Wx* q = 0; if (!%s) return q; if (%s) return q; return &p;'%(c,T%'p.m_0'),'return !%s ? 0 : %s ? 0 : &p;'%(c,T%'p.m_0'),'switch (%s) { case 0: return &p; } return 0;'%(T%'p.m_0')]
for m,q in (('RK2Wx','const Wx& p'),('R2Wx','Wx& p')):
  for r in ('const Wx*','const void*'): E('00a9360c',q,m,[o.replace('(Wx*)&p','&p') for o in O if '(u32)' not in o],r)
H+='struct W2 { char z[4]; }; static inline bool ok(const Wx* p) { if (!p) return false; return le(p->m_0) == 0x44584753; } static inline const Wx* o1(const Wx* p) { if (!p) return 0; if (le(p->m_0) != 0x44584753) return 0; return p; } static inline const Wx* o2(const void* p) { if (!p) return 0; if (le(((Wx*)p)->m_0) != 0x44584753) return 0; return (Wx*)p; }\n'
for m,q,e in (('PKv','const void* p','(const Wx*)p'),('PK2Wx','const Wx* p','p'),('Pc','char* p','(const Wx*)p')):
  for r in ('const Wx*','const void*'): E('00a9360c',q,m,['return ok(%s) ? %s : 0;'%(e,e),'if (ok(%s)) return %s; return 0;'%(e,e),'if (!ok(%s)) return 0; return %s;'%(e,e),'return o1(%s);'%e,'return o2(p);','if (!p) return 0; const Wx* w = %s; if (le(w->m_0) != 0x44584753) return 0; return w;'%e,'const Wx* w = %s; if (!p) return 0; if (le(w->m_0) != 0x44584753) return 0; return w;'%e],r)
H=open(S+'/keep/hj_00a949cc.cpp').read(); H=H[H.index('\n')+1:H.index('int f(')]
O=[]
for b in ('E8* e; if (r && (e = r->m_60->v, r->m_60)) {','if (r && r->m_60) { E8* e = r->m_60->v;'):
 for d in ('if (o) o[c] = r->m_20 + le(e->m_4); c++;',):
  for z in ('int c = 0; Rs* r = stub_00a93b0c(id, n); ','Rs* r = stub_00a93b0c(id, n); int c = 0; '):
   O.append(z+b+' for (int i = 0; i < r->m_64; i++, e++) { if ((bit >> ((e->m_0 >> 4) & 15)) & 1) { '+d+' } } } return c;')
   O.append(z+b.replace('E8* e = r->m_60->v;','').replace('E8* e; if (r && (e = r->m_60->v, r->m_60)) {','if (r && r->m_60) {')+' for (int i = 0; i < r->m_64; i++) { E8* e = &r->m_60->v[i]; if ((bit >> ((e->m_0 >> 4) & 15)) & 1) { '+d+' } } } return c;')
   O.append(z+b+' int m = r->m_64; for (int i = 0; i < m; i++, e++) { if ((bit >> ((e->m_0 >> 4) & 15)) & 1) { '+d+' } } } return c;')
E('00a949cc','int id, char** o, int bit, const char* n','iPPciPKc',O,'int')
