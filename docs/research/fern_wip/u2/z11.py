exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
NB='struct Nd { Nd* m_0; Nd* m_4; int m_8; };\n'
H=DL+NB+'''struct Fb { Fb* m_0; int m_4, m_8; s16 m_12, m_14; }; struct Bs { Nd n; int m_12, m_16, m_20; int m_24, m_28; Fb* m_32; }; struct In { int a, b, c; }; struct Gd { int z[3]; int m_12; Fb* m_16; Bs* m_20; }; extern "C" { extern Gd g_01534b84_; }
'''
e=EE('sgxfilestr.c',317,'empty memory stream branch\\n')
O=[]
BD=['Fb* b = g_01534b84_.m_16; g_01534b84_.m_12--; b->m_4 = P.a; b->m_8 = P.b; b->m_12 = 0; b->m_14 = P.c; g_01534b84_.m_16 = b->m_0; if (b->m_4 < 0) b->m_4 = s->m_24; if (b->m_8 < 0) b->m_8 = s->m_24; b->m_0 = s->m_32; s->m_32 = b;','Fb* b = g_01534b84_.m_16; g_01534b84_.m_12--; g_01534b84_.m_16 = b->m_0; b->m_12 = 0; b->m_4 = P.a; b->m_8 = P.b; b->m_14 = P.c; if (b->m_4 < 0) b->m_4 = s->m_24; if (b->m_8 < 0) b->m_8 = s->m_24; b->m_0 = s->m_32; s->m_32 = b;']
for x in BD:
 for l in ('for (int i = n - 1; i >= 0; i--) { %s }'%x.replace('P.','p[i].'),'p += n; for (int i = 0; i < n; i++) { p--; %s }'%x.replace('P.','p->'),'p += n - 1; for (int i = 0; i < n; i++, p--) { %s }'%x.replace('P.','p->'),'In* q = &p[n - 1]; while (n-- > 0) { %s q--; }'%x.replace('P.','q->')):
  O.append('Bs* s = &g_01534b84_.m_20[h]; if (g_01534b84_.m_12 < n) { %s return; } %s'%(e,l))
G('00a806d8','int h, In* p, int n','iP2Ini',O,w=700)
H='extern "C" { extern float g_0141b64c_[]; }\n'+stub('float','stub_00a78490','float, float')
O=[]
C1='if (a < 0.0f) a = 0.0f; else if (a > 1.0f) a = 1.0f; if (b < 0.0f) b = 0.0f; else if (b > 1.0f) b = 1.0f; if (lo < 0.0f) lo = 0.0f; if (hi > lo) X'
CC='static inline float cl(float x) { if (x < 0.0f) return 0.0f; if (x > 1.0f) return 1.0f; return x; }\n'
C2='static inline float cl(float x) { if (x < 0.0f) x = 0.0f; else if (x > 1.0f) x = 1.0f; return x; }\n'
for cc in (CC,C2):
 for m in ('if (lo < 0.0f) lo = 0.0f; if (lo > hi) hi = lo;',):
  for r in ('if (lo >= t) return a; if (hi < t) return b; if (k == 0.0f) return a + (b - a) * (t - lo) / (hi - lo); if (a < b) k = -k; k *= g_0141b64c_[0]; float e = stub_00a78490(10.0f, k); float g = stub_00a78490(10.0f, k * (t - lo) / (hi - lo)); return b + (a - b) * (g - e) / (1.0f - e);',
   'if (lo >= t) return a; if (hi < t) return b; if (k == 0.0f) return a + (b - a) * (t - lo) / (hi - lo); if (a < b) k = -k; float j = k * g_0141b64c_[0]; float e = stub_00a78490(10.0f, j); float g = stub_00a78490(10.0f, j * (t - lo) / (hi - lo)); return b + (a - b) * (g - e) / (1.0f - e);'):
   O.append((H+cc,'a = cl(a); b = cl(b); '+m+' '+r))
G('00a81504','float t, float a, float b, float lo, float hi, float k','ffffff',O,'float',w=700)
H='struct V4 { float x, y, z, w; }; struct Mt { V4 r[4]; }; extern "C" { extern int g_01534c10_[]; float fn_00a778a0(float, float); float fn_00a78b30(float); }\n'
O=[]
for x in ('float x = v->x * m->r[0].x + v->y * m->r[1].x + v->z * m->r[2].x + m->r[3].x; float z = v->x * m->r[0].z + v->y * m->r[1].z + v->z * m->r[2].z + m->r[3].z;',):
 for a in ('float a; if (g_01534c10_[0]) a = fn_00a778a0(x, z) * 0.15915494f; else a = fn_00a778a0(x, -z) * 0.15915494f;','float a; if (g_01534c10_[0] == 0) a = fn_00a778a0(x, -z) * 0.15915494f; else a = fn_00a778a0(x, z) * 0.15915494f;'):
  for b in ('if (o) { float d = x * x + z * z; if (r <= 0.0f || !(r * r > d)) *o = 1.0f; else *o = __builtin_sqrtf(d) / r; } return a;','if (o) { if (r > 0.0f) { float d = x * x + z * z; if (r * r > d) { *o = __builtin_sqrtf(d) / r; return a; } } *o = 1.0f; } return a;'):
   O.append(x+a+b)
G('00a816dc','const Mt* m, const V4* v, float r, float* o','PK2MtPK2V4fPf',O,'float',w=700)
