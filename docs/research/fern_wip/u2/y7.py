exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/y4.py').read(); exec(t[t.index("S9="):t.index("def go(")])
S9='typedef long long s64; struct Sn { char z[12]; u32 m_12; char z0[2]; s16 m_18; int m_20; char z1[36]; char m_60[228]; u8 m_288, m_289; char z2[14]; int m_304; char z3[232]; int m_540; s64 m_544; float m_552, m_556, m_560; u8 m_564[4]; } __attribute__((aligned(16))); extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); void fn_00aa6dcc(void*, int); int fn_00a88508(void*); void fn_00a92520(); void fn_00a91634(); }\n'
B3='static inline bool ck(int i) { if ((u32)i > 3) { %s return false; } return true; }\n'%EE('sgxsnd.c',1996,'out of filter index (%d)','i')
H=DL+S9+B3
e1=EE('sgxsnd.c',2013,'unknown fileter type (%d)\\n','t'); e2=EE('sgxsnd.c',2021,'unknown fileter type (%d)\\n','t')
H=H.replace('fn_00a88508(void*)','fn_00a88508()'); O=[]
A='Sn* s = fn_00a9c84c(id, "SetFilterType"); if (!s) return; if (!ck(i)) return; '
for st in ('s->m_564[i] = t; fn_00aa6dcc(s->m_60, i + 26);',):
 O.append(A+'if (fn_00a88508()) { if ((u32)t > 127) { %s return; } } else { if ((u32)t > 8) { %s return; } } '%(e1,e2)+st)
 O.append(A+'if (fn_00a88508()) { if (t < 0 || t > 127) { %s return; } } else if (t < 0 || t > 8) { %s return; } '%(e1,e2)+st)
G('00aa22cc','int id, int i, int t','iii',O+[(H.replace('u8 m_564','s8 m_564'),o) for o in O])
H=S9+'static inline int le(int x) { return ((x >> 24) & 0xff) | ((x >> 8) & 0xff00) | ((x << 8) & 0xff0000) | (x << 24); }\nstatic inline u32 lu(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\nstruct Wv { char z[8]; s8 m_8, m_9; char y[6]; u32 m_16, m_20; }; extern "C" { Wv* fn_00a95398(int, int, int); int fn_00aa5014(int, int, int, int); u32 fn_00a8438c(int); s64 fn_00a84348(int); float fn_00a84314(int); float fn_00a842e0(int); float fn_00a842ac(int); }\n'
O=[]
for l in ('le','lu'):
 for z in ('int c = 0, d = 0; ',''):
  z2='' if z else 'c = 0; d = 0; '
  for b2 in ('p = s->m_20 >> 16; q = (u16)s->m_20; '+z2,'p = s->m_20 >> 16; q = s->m_20 & 0xffff; '+z2):
   for cl in ('*b = fn_00aa5014(p, q, c, d);',):
    pre='int p, q; '+(z or 'int c, d; ')
    b1='p = w->m_8; q = w->m_9; c = %s(w->m_16); d = %s(w->m_20); '%(l,l)
    O.append('*a = 16; '+pre+'Wv* w; if (s->m_18 >= 0 && (w = fn_00a95398(s->m_18, s->m_20, 0)) != 0) { '+b1+'} else { '+b2+'} '+cl)
    O.append('*a = 16; '+pre+'Wv* w; if (s->m_18 < 0 || (w = fn_00a95398(s->m_18, s->m_20, 0)) == 0) { '+b2+'} else { '+b1+'} '+cl)
    O.append('*a = 16; '+pre+'Wv* w = 0; if (s->m_18 >= 0) w = fn_00a95398(s->m_18, s->m_20, 0); if (w) { '+b1+'} else { '+b2+'} '+cl)
O+=[(H+'static inline int ch(int a, int b, int c, int d) { return fn_00aa5014(a, b, c, d); }\n','*a = 16; if (s->m_18 >= 0) { Wv* w = fn_00a95398(s->m_18, s->m_20, 0); if (w) { *b = ch(w->m_8, w->m_9, %s(w->m_16), %s(w->m_20)); return; } } *b = ch(s->m_20 >> 16, s->m_20 & 0xffff, 0, 0);'%(l,l)) for l in ('le','lu')]
G('00aa3778','Sn* s, int* a, int* b','P2SnPiS1_',O,w=500)
H='extern int g_dummy_;\n'
O=[]
for df in ('n * (c * 2)','n *= c * 2'):
  k='default: r = n * (c * 2); break;'
  for v in ('int f_(){}',):
   pass

B="if (n < 0) return n; switch (k) { case 3: return n / 28 * (c * 16); case 5: return n / 6 * (c * 4); case 6: if (m) { n = r * ((n - 256) / 1536); if (n < 0) n = 0; return n; } return (n + 1535) / 1536 * r; case 16: case 17: return n * (c * 4); default: return n * (c * 2); }"
O=[B,B.replace('return n;',';',1).replace('if (n < 0) ;','if (n >= 0) {')+' } return n;',B.replace("return n / 28 * (c * 16);","n = n / 28 * (c * 16); break;").replace("return n / 6 * (c * 4);","n = n / 6 * (c * 4); break;").replace("return n; } return (n + 1535) / 1536 * r;","} else n = (n + 1535) / 1536 * r; break;").replace("return n * (c * 4);","n = n * (c * 4); break;").replace("return n * (c * 2);","n = n * (c * 2); break;")+' return n;']
H=''
O+=[o.replace('n / 28 * (c * 16)','n / 28 * 16 * c').replace('n / 6 * (c * 4)','n / 6 * 4 * c') for o in O]
G('00aa4e1c','int k, int c, int x, int r, int m, int n','iiiiii',O,'int',w=500)
