exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='''struct Rd { virtual void v0(); virtual void v4(); virtual void v8(); virtual bool v12(int); virtual void v16(); virtual void v20(); virtual int v24(); virtual void v28(); virtual void v32(); virtual void v36(); virtual void v40(); virtual void v44(); virtual void v48(); virtual void v52(); virtual const char* v56(); };
struct Nd { void* m_0; u32 m_4; }; struct Da; extern "C" { u32 fn_00b22bbc(void*, const char*); void fn_00b13ec4(Da*, Rd*, Nd*); }
'''
for l in ('while (r->v12(0)) { if (r->v24() == 12) fn_00b13ec4(p, r, n); }','for (;;) { if (!r->v12(0)) break; if (r->v24() == 12) fn_00b13ec4(p, r, n); }'):
 for b in ('n->m_4 = fn_00b22bbc(n->m_0, r->v56()); r->v16(); L r->v20();','void* o = n->m_0; n->m_4 = fn_00b22bbc(o, r->v56()); r->v16(); L r->v20();','void* o = n->m_0; const char* s = r->v56(); n->m_4 = fn_00b22bbc(o, s); r->v16(); L r->v20();'):
  for cp in (0,1):
   x=b.replace('L',l); O.append((h,('Rd* q = r; Nd* z = n; '+x.replace('n->m_4 =','z->m_4 =') if cp else x)))
   if cp: O.append((h,'Rd* q = r; '+x.replace('r->v12','q->v12').replace('r->v24','q->v24').replace('(p, r, n)','(p, q, n)').replace('r->v20','q->v20')))
A('00b14080','Da* p, Rd* r, Nd* n','P2DaP2RdP2Nd',O,'void',900)
