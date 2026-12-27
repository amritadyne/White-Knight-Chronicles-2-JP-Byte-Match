exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
for mk in ('s64 m = mh(*k);','s64 m = mg(k->a, k->b, k->c) & -1LL;','s64 m = (k->b << 16) | ((s64)k->c << 32 | k->a);','s64 m = ((s64)k->c << 32) | k->a | (k->b << 16);','s64 m = (k->b << 16) | (((s64)k->c << 32) | k->a);','s64 m = mg(k->a, k->b, k->c);'):
 for p0 in ('p[0] = (b ? b[i] : 0) + a[i];','int o = 0; if (b) o = b[i]; p[0] = o + a[i];','p[0] = a[i] + (b ? b[i] : 0);'):
  for bc in ('if ((m >> (i + 20)) & 1)','if (m & ((s64)1 << (i + 20)))','if ((int)(m >> (i + 20)) & 1)'):
   for lp in ('for (int i = 0; i < 4; i++)',):
    for sp in ('int, int, int, int','int, int, const int*, int'):
     for r in ('int','void'):
      O.append(('struct K3 { u16 a, b, c; }; static inline s64 mg(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; }\nstatic inline s64 mh(const K3& k) { return (k.b << 16) | (((s64)k.c << 32) | k.a); }\nextern "C" { int fn_00a83444(const K3*, int); %s fn_00a8e368(%s); }\n'%(r,sp),mk+' '+lp+' '+bc+' { int p[4]; '+p0+' p[1] = fn_00a83444(k, i + 20); for (int j = 0; j < n; j++) if (ch[j] >= 0) fn_00a8e368(ch[j], i + 9, %sp, 0); }'%('(int)' if 'const' not in sp else '')))
G('00a83d88','const s16* ch, int n, const s8* a, const s8* b, const K3* k','PKsiPKaS2_PK2K3',O,w=900)
O=[]
e1=EE('sgxsnd.c',2802,'out of range surround (%d,%d)\\n','id','n'); e2=EE('sgxsnd.c',2815,'unknown speaker ID (%d)\\n','w->m_8')
FX=['static inline int fx(float v) { if (v < -1.0f) return -4096; if (v > 1.0f) return 4096; return (int)(v * 4096.0f); }\n','static inline s16 fx(float v) { return v < -1.0f ? -4096 : v > 1.0f ? 4096 : (s16)(v * 4096.0f); }\n','static inline s16 fx(float v) { s16 r = -4096; if (!(v < -1.0f)) { r = 4096; if (!(v > 1.0f)) r = (s16)(v * 4096.0f); } return r; }\n']
for fx in FX:
 for an in ('int a = w->m_8; if (a >= 0) o->c = a % 360; else o->c = 360 - -a % 360;','if (w->m_8 < 0) o->c = 360 - -w->m_8 % 360; else o->c = w->m_8 % 360;'):
  for cl in ('int v = w->m_16; if (v > 128) v = 128; if (v < 0) v = 0;','int v = w->m_16; v = v > 128 ? 128 : v; v = v < 0 ? 0 : v;'):
   for lp in ('for (int i = 0; i < n; i++) { const Wu* w = &ws[i]; Wo* o = &s->m_408[i]; B }','Wo* o = s->m_408; for (int i = 0; i < n; i++, o++) { const Wu* w = &ws[i]; B }','for (int i = 0; i < n; i++, ws++) { const Wu* w = ws; Wo* o = &s->m_408[i]; B }'):
    for sp in ('if ((u32)w->m_8 > 7) { %s return; } o->c = w->m_8;'%e2,):
     B='o->a = w->m_0; o->b = w->m_4; if (w->m_0 & 1) { '+sp+' } else { '+an+' } o->d = fx(w->m_12); '+cl+' o->e = fn_00a9c3ac(v);'
     O.append((DL+fx+'struct Wu { int m_0, m_4, m_8; float m_12; int m_16; }; struct Wo { s8 a, b; s16 c, d, e; }; struct Sn { char z[60]; char m_60[348]; Wo m_408[16]; int m_536; }; extern "C" { Sn* fn_00a9c84c(int, const char*); int fn_00a9c3ac(int); void fn_00aa6dcc(void*, int); }\n','Sn* s = fn_00a9c84c(id, "SetWaveSurround"); if (s) { if ((u32)n > 15) { %s return; } '%e1+lp.replace('B',B)+' s->m_536 = n; fn_00aa6dcc(s->m_60, 8); }'))
G('00a9eb50','int id, const Wu* ws, int n','iPK2Wui',O,w=1200)
