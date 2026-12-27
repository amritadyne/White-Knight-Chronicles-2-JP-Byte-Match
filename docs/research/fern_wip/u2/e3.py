exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
e=EE('sgxvo.c',178,'invalid category range (%d,%d,%d,%d)\\n','k','x','a','b')
for gd in ('extern "C" { extern Gc G; }','Gc G = {1};'):
  st='struct Vc { int a, b, c, d; }; struct Gc { int z[3]; Vc m_12[40]; };'
  for t in ('int s = a + G.m_12[0].a, t = b + G.m_12[0].a;','int s = G.m_12[0].a + a, t = G.m_12[0].a + b;'):
   for f_ in ('if ((u32)k > 31 || x != 0 || a > b || a + LO < LO || a + LO > HI || b + LO < LO || b + LO > HI) { E return; } T W','if (k < 0 || k > 31 || x || a > b || a + LO < LO || a + LO > HI || b + LO < LO || b + LO > HI) { E } else { T W }','if ((u32)k > 31 || x || a > b || !in(a + LO) || !in(b + LO)) { E return; } T W','if (k < 0 || k > 31 || x || a > b || a + LO < LO || HI < a + LO || b + LO < LO || HI < b + LO) { E } else { T W }','if (k < 0 || k > 31 || x || a > b || LO > a + LO || HI < a + LO || LO > b + LO || HI < b + LO) { E } else { T W }'):
    for w in ('C.d = s; C.c = t - s + 1; C.a = s; C.b = t;','C.a = C.d = s; C.b = t; C.c = t - s + 1;','C.a = s; C.b = t; C.c = t - s + 1; C.d = s;','C.a = s; C.b = t; C.d = s; C.c = t - s + 1;','C.a = s; C.b = t; C.c = C.b - C.a + 1; C.d = C.a;'):
     for C in ('G.m_12[k + 8]','(*c)'):
      n='g_01539b38_'
      ww=w.replace('C.',C+'.')
      if C=='(*c)': ww='Vc* c = &G.m_12[k + 8]; '+ww
      x=f_.replace('W',ww).replace('T ',t+' ').replace('E',e)
      inn='static inline bool in(int v) { return v >= LO && v <= HI; }\n'
      f=lambda s:s.replace('LO','G.m_12[0].a').replace('HI','G.m_12[0].b').replace('Gc G','Gc '+n).replace('G.',n+'.')
      O.append((DL+st+' '+f(gd)+'\n'+f(inn),f(x)))
G('00aa7eac','int k, int x, int a, int b','iiii',O,w=900)
