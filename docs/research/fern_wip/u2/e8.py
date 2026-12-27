import os,re,itertools
t=open(os.environ['S']+'/u2/e7.py').read(); H0=None
exec(t[:t.index("E('00a53ea4'")]); H0=H
O=[]
for a in ['int q = fn_00a7eab8(c, d, e) == 0; return q ^ 1;','bool q = fn_00a7eab8(c, d, e) == 0; return !q;','int q = fn_00a7eab8(c, d, e) ? 0 : 1; return !q;','return (fn_00a7eab8(c, d, e) == 0) ^ 1;','if (fn_00a7eab8(c, d, e) == 0) return 0; return 1;','return fn_00a7eab8(c, d, e) == 0 ? 0 : 1;','int q = 0; if (fn_00a7eab8(c, d, e) != 0) q = 1; return q;','int q = 1; if (fn_00a7eab8(c, d, e) == 0) q = 0; return q;','bool q = !fn_00a7eab8(c, d, e); return q ? 0 : 1;']:
    O.append('int n = fn_00a971cc(a, b, 0); if (n >= 0) { void* c = __builtin_alloca(n); if (n == fn_00a971cc(a, b, c)) { '+a+' } } if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "sgxbus.c", 1855, "unknown bus setup request (%d,%d)", a, b); return 0;')
E('00a7ed18','int a, int b, void* d, void* e','iiPvS_',O,'int')
O=[]
for pt,(nt,cast) in itertools.product(['u16','u32','int'],[('u16','(u16)'),('u32','(u16)'),('int','(u16)'),('u32',''),('int','')]):
  for z in ['n = %s(p->m_60 + 72);'%cast,'n = p->m_60; n = %s(n + 72);'%cast]:
    H=H0.replace('u32 fn_00a52c10(void*, void*, u16, int)','u32 fn_00a52c10(void*, void*, %s, int)'%pt)
    b='char* b = (char*)__builtin_alloca(p->m_60 + 72); fn_00a402a4(b, p->m_28); fn_00a402a4(b + 4, fn_00a2e494()); fn_00bc80a0(b + 8, 0, 64); %s n = 72; if (p->m_60) { fn_00bc8580(b + 72, p->m_56, p->m_60); %s } return fn_00a52c10(p->m_120, b, (u16)n, 0);'%(nt,z)
    O.append(H+'u32 f(P* p) { %s }\n// as ._Z1fP1P 00a54608\n'%b)
go('00a54608',O)
H=H0
