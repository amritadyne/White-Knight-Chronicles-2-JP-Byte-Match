import os,re,itertools
t=open(os.environ['S']+'/u2/e2.py').read(); exec(t[:t.index("E('00a9e2f4'")])
H=H.replace('extern "C" {','extern "C" { int fn_00a9c320(int*, int, int);',1)
c2='int q = -128; if (x > -129) { q = x; if (x > 128) q = 128; } '
one=lambda g,u:[al(g,u)[0]]
E('00a9e4c4','int k, float x, float y','iff',one('fn_00a9c320(b, k, 0)',fx[0]))
E('00a9e6a4','int k, float x, float y','iff',one('fn_00a9c294(b, k, 0)',fx[0]))
E('00a9e5b8','int k, int x, float v','iif',one('fn_00a9c320(b, k, 0)',c2+'fn_00a9e26c(b, n, fn_00a9c3ac(q), v);'))
E('00aa29dc','int k, int x','ii',one('fn_00a9c320(b, k, 0)','fn_00aa28c4(b, n, x);'))
E('00aa2a88','void* k, int x','Pvi',one('fn_00a9fa18(b, k, 0)','fn_00aa28c4(b, n, x);'))
E('00aa2bac','int k, int x','ii',one('fn_00a9c294(b, k, 0)','fn_00aa28c4(b, n, x);'))
E('00aa3008','int x, float v','if',one('fn_00a9c218(b, 1)','fn_00aa2f84(b, n, x, v);'))
E('00aa30cc','int k, int x, float v','iif',one('fn_00a9c320(b, k, 1)','fn_00aa2f84(b, n, x, v);'))
E('00aa3198','void* k, int x, float v','Pvif',one('fn_00a9fa18(b, k, 1)','fn_00aa2f84(b, n, x, v);'))
t=open(os.environ['S']+'/u2/e5.py').read(); exec(t[t.index("H='''struct Op"):t.index("O=[]\nfor lp")])
H=H.replace('extern Gl g','Gl g').replace('extern int g_0143156c_[]','extern u32 g_0143156c_[]').replace('fn_00aa5d44(int,','fn_00aa5d44(u32,')
lo='for (int i = 0; i < n; i++) { Sn* s = b[i]; '
O=[]
for c in ['int w = -4096; if (v > -4097) { w = v; if (v > 4096) w = 4096; }','int w = v < -4096 ? -4096 : v > 4096 ? 4096 : v;']:
  for acc in ['g_01538b14_.c[k].b','(g_01538b14_.c + k)->b','((Ct*)&g_01538b14_)[k + 6].b','((int*)&g_01538b14_)[(k + 6) * 2 + 1]','*(int*)((char*)&g_01538b14_ + (k * 8 + 48) + 4)']:
      O.append('if ((u32)k > 31) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "sgxsnd.c", 3261, "out of category range (%d)", k); } else { '+c+' if (ACC != w) { ACC = w; '.replace('ACC',acc)+L2+lo+'if (s->m_32 == k) fn_00a9db64(s, 1); } } }')
E('00a9dde4','int k, int v','ii',O)
