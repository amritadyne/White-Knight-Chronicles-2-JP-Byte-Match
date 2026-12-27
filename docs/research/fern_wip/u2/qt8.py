exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
h='struct Os; extern "C" { extern char g_01552ac0_[]; extern const char g_0120a958_[]; Os* fn_00c61740(void*, const char*); void fn_00c6b7a8(Os*); }\nstruct Tt { char z[12]; const char* m_12; };\n'
for ot in ('extern char g_01552ac0_[]','extern Os g_01552ac0_'):
 for lp in ('for (int i = 0; i < n; i++) fn_00c61740(S, g_0120a958_);','int i = 0; while (i < n) { fn_00c61740(S, g_0120a958_); i++; }'):
  for e in ('fn_00c6b7a8(fn_00c61740(fn_00c61740(S, "texProj "), t->m_12));',):
   for g in ('if (n <= 64) { %s } %s','if (n > 64) n = 0; %s %s','if (!(n > 64)) { %s } %s'):
    hh=h.replace('extern char g_01552ac0_[]',ot)
    if 'Os g' in ot: hh=hh.replace('struct Os;','struct Os { char z[64]; };')
    O.append((hh,(g%(lp,e)).replace('(S,','(g_01552ac0_,' if 'char' in ot else '(&g_01552ac0_,')))
A('00b0dfb4','Tt* t, int n','P2Tti',O,'void',700)
O=[]
h='''struct Nd { Nd* m_0; Nd* m_4; Nd* m_8; u32 m_12; const char* m_16; void* m_20; u8 m_24, m_25; };
extern "C" { u32 fn_00bc8710(const char*); void* fn_00b2e4dc(u32, u32); void fn_00bc87a0(char*, const char*); int fn_00bc97a0(const char*, const char*); void fn_00b2e380(void*, u32); }
struct Bf { char* p; u32 n; BC ~Bf() { if (p && n) fn_00b2e380(p, n); } };
static inline bool lt(const char* a, const char* b) { LT }
struct Mp { u32 m_0; Nd* m_4; LB
 Nd* fd(const Bf& k) { Nd* r = lb(k); FD } };
struct Ow { char z[16]; Mp m; };
'''
BC=['Bf(const char* s) : p(0), n(0) { if (s) { u32 l = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(l, 8); if (q) { p = q; n = l; fn_00bc87a0(q, s); } } }','Bf(const char* s) : p(0), n(0) { if (s) { u32 l = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(l, 8); if (q) { fn_00bc87a0(q, s); p = q; n = l; } } }','Bf(const char* s) { if (s) { u32 l = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(l, 8); if (q) { p = q; fn_00bc87a0(q, s); n = l; return; } } p = 0; n = 0; }']
LT=['if (!b) return false; if (!a) return true; return fn_00bc97a0(a, b) < 0;','return b && (!a || fn_00bc97a0(a, b) < 0);','if (b) { if (a) return fn_00bc97a0(a, b) < 0; return true; } return false;']
LB=['Nd* lb(const Bf& k) { Nd* r = m_4; Nd* x = r->m_4; while (!x->m_25) { if (lt(x->m_16, k.p)) x = x->m_8; else { r = x; x = x->m_0; } } return r; }','Nd* lb(const Bf& k) { Nd* x = m_4->m_4; Nd* r = m_4; while (!x->m_25) { if (lt(x->m_16, k.p)) x = x->m_8; else { r = x; x = x->m_0; } } return r; }']
FD=['return r == m_4 || lt(k.p, r->m_16) ? m_4 : r;','if (r == m_4 || lt(k.p, r->m_16)) r = m_4; return r;','return m_4 == r || lt(k.p, r->m_16) ? m_4 : r;']
for x in itertools.product(BC,LT,LB,FD):
 hh=h.replace('BC ~',x[0]+' ~').replace('{ LT }','{ '+x[1]+' }').replace(' LB\n',' '+x[2]+'\n').replace(' FD }',' '+x[3]+' }')
 for b in ('Nd* r; { Bf k(s); r = o->m.fd(k); } return r != o->m.m_4 ? r->m_20 : 0;','Nd* r = o->m.fd(Bf(s)); return r == o->m.m_4 ? 0 : r->m_20;'): O.append((hh,b))
for fl in (['-O2'],['-O3']):
  import bat
A('00b0ca50','Ow* o, const char* s','P2OwPKc',O,'void*',900)
