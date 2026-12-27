exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
e1=EE('sgxsnd.c',2802,'out of range surround (%d,%d)\\n','id','n'); e2=EE('sgxsnd.c',2815,'unknown speaker ID (%d)\\n','V')
FX=['static inline int fx(float v) { return v < -1.0f ? -4096 : v > 1.0f ? 4096 : (s16)(int)(v * 4096.0f); }\n','static inline s16 fx(float v) { int r = -4096; if (!(v < -1.0f)) { r = 4096; if (!(v > 1.0f)) r = (int)(v * 4096.0f); } return r; }\n','static inline s16 fx(float v) { if (v < -1.0f) return -4096; if (v > 1.0f) return 4096; return (s16)(int)(v * 4096.0f); }\n']
AN=['static inline int an(int a) { if (a < 0) return 360 - -a % 360; return a % 360; }\n','static inline int an(int a) { return a >= 0 ? a % 360 : 360 - -a % 360; }\n','static inline int an(int a) { if (a >= 0) return a % 360; a = -a; return 360 - a % 360; }\n','static inline int an(int a) { if (a < 0) { a = -a; a %= 360; return 360 - a; } return a % 360; }\n']
for fx in FX:
 for an in AN:
  for cl in ('int v = w->m_16; if (v > 128) v = 128; if (v < 0) v = 0; o->e = fn_00a9c3ac(v);','o->e = fn_00a9c3ac(cl(w->m_16));'):
   for lp in ('for (int i = 0; i < n; i++) { const Wu* w = &ws[i]; Wo* o = &s->m_408[i]; B }','Wo* o = s->m_408; for (int i = 0; i < n; i++, o++) { const Wu* w = &ws[i]; B }','const Wu* w = ws; for (int i = 0; i < n; i++, w++) { Wo* o = &s->m_408[i]; B }','const Wu* w = ws; Wo* o = s->m_408; for (int i = 0; i < n; i++, w++, o++) { B }'):
    for sp in ('if ((u32)w->m_8 > 7) { %s return; } o->c = w->m_8;'%e2.replace('V','w->m_8'),'int k = w->m_8; if ((u32)k > 7) { %s return; } o->c = k;'%e2.replace('V','k'),'if (w->m_8 < 0 || w->m_8 > 7) { %s return; } o->c = w->m_8;'%e2.replace('V','w->m_8')):
     for kk in ('o->a = w->m_0; o->b = w->m_4; if (w->m_0 & 1) { ',):
      B=kk+sp+' } else o->c = an(w->m_8); o->d = fx(w->m_12); '+cl
      O.append((DL+fx+an+'static inline int cl(int v) { return v > 128 ? 128 : v < 0 ? 0 : v; }\nstruct Wu { int m_0, m_4, m_8; float m_12; int m_16; }; struct Wo { s8 a, b; s16 c, d, e; }; struct Sn { char z[60]; char m_60[348]; Wo m_408[16]; int m_536; }; extern "C" { Sn* fn_00a9c84c(int, const char*); int fn_00a9c3ac(int); void fn_00aa6dcc(void*, int); }\n','Sn* s = fn_00a9c84c(id, "SetWaveSurround"); if (s) { if ((u32)n > 15) { %s return; } '%e1+lp.replace('B',B)+' s->m_536 = n; fn_00aa6dcc(s->m_60, 8); }'))
G('00a9eb50','int id, const Wu* ws, int n','iPK2Wui',O,w=1400)
