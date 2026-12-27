exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H='struct Gl { char z[44]; int m_44; }; extern "C" { extern Gl g_01538b14_; }\n'+stub('void','stub_00a9f28c','int')
Q=['int q = -4096; if (x > -4097) { q = x; if (x > 4096) q = 4096; }','int q = -4096; if (x >= -4096) { q = x; if (x > 4096) q = 4096; }','int q = x; if (x < -4096) q = -4096; else if (x > 4096) q = 4096;','int q; if (x < -4096) q = -4096; else { q = x; if (x > 4096) q = 4096; }']
G('00a9f3e0','int x','i',[q+t for q in Q for t in (' if (g_01538b14_.m_44 != q) { g_01538b14_.m_44 = q; stub_00a9f28c(0); }',' if (g_01538b14_.m_44 == q) return; g_01538b14_.m_44 = q; stub_00a9f28c(0);')])
H='typedef long long s64; extern "C" void fn_00a9dd18(int);\n'
O=['if (k == 321) fn_00a9dd18(1); else if (k == 322) fn_00a9dd18(0);','switch (k) { case 321: fn_00a9dd18(1); break; case 322: fn_00a9dd18(0); break; }','int on; if (k == 321) on = 1; else if (k == 322) on = 0; else return; fn_00a9dd18(on);','int on = 1; if (k != 321) { if (k != 322) return; on = 0; } fn_00a9dd18(on);','if (k == 321 || k == 322) fn_00a9dd18(k == 321);']
G('00a8a228','s64 k','x',O); G('00a8a228','unsigned long long k','y',O)
P2='struct Wv { char z[8]; u32 m_8; u32 m_12; };\nstatic inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
O=[]
for rt in ('Wv*','int','const Wv*'):
 for b in ('int r = -1; W; if (w) r = le(M); return r;','W; int r = -1; if (w) r = le(M); return r;','W; return w ? le(M) : -1;','W; int r; if (w) r = le(M); else r = -1; return r;','int r; W; r = -1; if (w) r = le(M); return r;','W; if (!w) return -1; int r = le(M); return r;'):
  O.append((P2+stub(rt,'stub_00a9360c','void*'),b.replace('W;','%s w = stub_00a9360c(p);'%rt).replace('M','((const Wv*)w)->m_8')))
  O.append((P2+'extern "C" %s fn_00a9360c(void*);\nstatic inline int g(void* p) { %s }\n'%(rt,b.replace('W;','%s w = fn_00a9360c(p);'%rt).replace('M','((const Wv*)w)->m_8')),'int r = g(p); return r;'))
G('00a93794','void* p','Pv',O,'int')
