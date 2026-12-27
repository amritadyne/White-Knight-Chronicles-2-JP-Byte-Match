exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
e=EE('sgxvo.c',178,'invalid category range (%d,%d,%d,%d)\\n','k','x','a','b')
for gd in ('extern "C" { extern Gc G; }','extern "C" { extern Gc G[]; }','Gc G = {1};'):
 for st in ('struct Ca { int a, b, c, d; }; struct Gc { int z[3]; int m_12, m_16; int z1[30]; Ca m_140[32]; };','struct Ca { int z[3]; int a, b, c, d; int y; }; struct Gc { int z[3]; int m_12, m_16; int z1[27]; struct { int z2[3]; int a; } m_128[32]; };'):
  if 'm_140' not in st: continue
  for t in ('int s = a + G.m_12, t = b + G.m_12;','int s = G.m_12 + a, t = G.m_12 + b;'):
   for f_ in ('if ((u32)k > 31 || x != 0 || a > b) { E return; } T if (s < G.m_12 || s > G.m_16 || t < G.m_12 || t > G.m_16) { E return; } W','if ((u32)k <= 31 && x == 0 && a <= b) { T if (s >= G.m_12 && s <= G.m_16 && t >= G.m_12 && t <= G.m_16) { W return; } } E','if (!((u32)k <= 31 && x == 0) || a > b || a + G.m_12 < G.m_12 || a + G.m_12 > G.m_16 || b + G.m_12 < G.m_12 || b + G.m_12 > G.m_16) { E return; } T W','if (k < 0 || k > 31 || x || a > b || a + G.m_12 < G.m_12 || a + G.m_12 > G.m_16 || b + G.m_12 < G.m_12 || b + G.m_12 > G.m_16) { E } else { T W }','if ((u32)k > 31 || x || a > b || !in(a + G.m_12) || !in(b + G.m_12)) { E return; } T W'):
    for w in ('c->d = s; c->c = t - s + 1; c->a = s; c->b = t;','c->a = c->d = s; c->b = t; c->c = t - s + 1;','c->a = s; c->b = t; c->c = t - s + 1; c->d = s;','c->a = s; c->b = t; c->c = c->b - c->a + 1; c->d = c->a;'):
     n='g_01539b38_'
     x=f_.replace('W','Ca* c = &G.m_140[k]; '+w).replace('T ',t+' ').replace('E',e)
     inn='static inline bool in(int v) { return v >= G.m_12 && v <= G.m_16; }\n'
     f=lambda s:s.replace('G[]',n+'[]').replace('Gc G ','Gc '+n+' ').replace('Gc G;','Gc '+n+';').replace('G.',n+('[0].' if '[]' in gd else '.'))
     O.append((DL+st+' '+f(gd)+'\n'+f(inn),f(x)))
G('00aa7eac','int k, int x, int a, int b','iiii',O,w=900)
