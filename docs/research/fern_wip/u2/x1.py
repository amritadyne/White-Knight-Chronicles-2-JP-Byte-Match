t=open(__import__('os').environ['S']+'/u2/w7.py').read(); exec(t[:t.index("T8='struct")])
F=LL('g_0141b690_','1',('00aa5d44','g_0143156c_'),'sgx/sgxvo.c',178,'invalid category range (%d,%d,%d,%d)\\n','a','b','c','d')
H='struct Vc { int a, b, c, d; }; struct Vv { char z[12]; Vc m_12[40]; }; Vv g_01539b38_; extern int g_0141b690_[]; extern void* g_0143156c_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);\n'
O=[]
for o in ('s < l || h < s || e < l || h < e','l > s || h < s || l > e || h < e'):
  O.append('int l, h, s, e; if (a >= 32u || b || c > d || (l = g_01539b38_.m_12[0].a, h = g_01539b38_.m_12[0].b, s = c + l, 0) || l > s || h < s || (e = d + l, 0) || l > e || h < e) { %s return; } Vc* v = &g_01539b38_.m_12[a + 8]; v->d = s; v->c = e - s + 1; v->a = s; v->b = e;'%F)
O.append('if (a < 32u && b == 0 && c <= d) { int l = g_01539b38_.m_12[0].a, h = g_01539b38_.m_12[0].b; int s = c + l; if (l <= s && h >= s) { int e = d + l; if (l <= e && h >= e) { Vc* v = &g_01539b38_.m_12[a + 8]; v->d = s; v->c = e - s + 1; v->a = s; v->b = e; return; } } } %s'%F)
E('00aa7eac','int a, int b, int c, int d','iiii',O)
H='typedef long long s64; struct Fm { char z[12]; int m_12; }; '+stub('Fm*','stub_00a95398','int, int, int')+stub('int','stub_00a959b4','Fm*, s64, int')
O=[]
for u in ('u32','int'):
 for sw in ('(r << 24) | ((r << 8) & 0xff0000) | ((u32)r >> 24) | ((r >> 8) & 0xff00)','((u32)r >> 24) | ((r >> 8) & 0xff00) | ((r << 8) & 0xff0000) | (r << 24)','(r << 24) | ((r & 0xff00) << 8) | ((u32)r >> 24) | ((r >> 8) & 0xff00)'):
  for q in ('if (x) n = stub_00a959b4(m, n, y);',):
   for e in ('return (double)n / (int)(%s);','int k = %s; return (double)n / k;'):
    O.append('Fm* m = stub_00a95398(a, b, 0); if (!m) return -1.0f; %s r = m->m_12; %s '%(u,q)+e%sw)
    O.append('Fm* m = stub_00a95398(a, b, 0); if (m) { %s r = m->m_12; %s '%(u,q)+e%sw+' } return -1.0f;')
E('00a95be4','int a, int b, s64 n, int x, int y','iixii',O,'double')
# sema term
H=SY+'struct Sp { int m_0; char a[380]; int m_384; char b[124]; char m_512[4096]; void* m_4608; int x; u64 m_4616; void* m_4624; char c[108]; }; %s Sp g_01537780_; extern "C" { void fn_01059288(void*, int); }\n'
H0=H
O=[]
for d in ('Sp* g = &g_01537780_; ',''):
 g='g->' if d else 'g_01537780_.'
 O.append((d+'if (G.m_4624 && G.m_4608) fn_01059288(p, 1); if (G.m_4616) { sy4(138, (u64)(u32)G.m_4624, 0, 0, 0); u64 st; sy2(44, G.m_4616, (u64)(u32)&st); G.m_4616 = 0; } if (G.m_4624) { sy1(137, (u64)(u32)G.m_4624); sy1(135, (u64)(u32)G.m_4624); G.m_4624 = 0; } if (G.m_4608) { sy2(129, (u64)(u32)G.m_4608, 0); G.m_4608 = 0; }').replace('G.',g))
for e in ('','extern'):
  H=H0%e; E('00a9259c','void* p','Pv',O)
H=T='struct Rv { char z[704]; }; '
