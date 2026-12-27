exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
e=EE('sgxseq.c',2516,'infinity loop !!!\\n')
SQ='struct Sq { char z[52]; int (*m_52)(Sq*); int (*m_56)(Sq*); int z0; int m_64, z1; int m_72; int m_76; float m_80; char z2; u8 m_85; };\n'
VL=['static inline int vl(Sq* s) { int v = 0; int c; do { c = s->m_52(s); v = (v << 7) | (c & 127); } while (c & 128); return v; }\n','static inline int vl(Sq* s) { int v = 0; for (;;) { int c = s->m_52(s); v = (v << 7) | (c & 127); if (!(c & 128)) break; } return v; }\n','static inline int vl(Sq* s) { int v = 0; u32 c; do { c = s->m_52(s); v = (v << 7) | (c & 127); } while (c & 128); return v; }\n']
AV=['static inline void av(Sq* s) { int v = vl(s); if (v > 0) s->m_76 += (int)((float)v * s->m_80); }\n','static inline void av(Sq* s) { int v = vl(s); if (v > 0) s->m_76 = (int)((float)v * s->m_80) + s->m_76; }\n','static inline void av(Sq* s) { int v = vl(s); if (v > 0) { int d = (int)(v * s->m_80); s->m_76 += d; } }\n']
for v in VL:
 for a in AV:
  for st in (0,1):
   for l in ('while (s->m_85 == 0 && s->m_76 <= 0 && s->m_56(s) > 0 && i != 16384) { if (!FN(c, s, 1)) return; if (!s->m_85) av(s); i++; }','while (s->m_85 == 0 && s->m_76 <= 0) { if (s->m_56(s) <= 0) break; if (i == 16384) break; if (!FN(c, s, 1)) return; if (s->m_85 == 0) av(s); i++; }'):
    F='stub_00a99098' if st else 'fn_00a99098'
    O.append((DL+SQ+v+a+(stub('int',F,'void*, Sq*, int') if st else 'extern "C" int fn_00a99098(void*, Sq*, int);\n'),'if (s->m_64 == s->m_72) av(s); int i = 0; '+l.replace('FN',F)+' if (i >= 16384) { %s s->m_85 = 1; } else if (s->m_56(s) > 0) s->m_76 -= t; else s->m_85 = 1;'%e))
G('00a9bf28','void* c, Sq* s, int t','PvP2Sqi',O,w=900)
O=[]
for mk in ('s64 m = ((s64)k->c << 32) | k->a | (k->b << 16);','s64 m = (k->b << 16) | (((s64)k->c << 32) | k->a);','s64 m = mg(k->a, k->b, k->c);'):
 for p0 in ('p[0] = (b ? b[i] : 0) + a[i];','int o = 0; if (b) o = b[i]; p[0] = o + a[i];','p[0] = a[i] + (b ? b[i] : 0);'):
  for bc in ('if ((m >> (i + 20)) & 1)','if (m & ((s64)1 << (i + 20)))','if ((int)(m >> (i + 20)) & 1)'):
   for lp in ('for (int i = 0; i < 4; i++)',):
    for sp in ('int, int, int, int','int, int, const int*, int'):
     for r in ('int','void'):
      O.append(('struct K3 { u16 a, b, c; }; static inline s64 mg(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; }\nextern "C" { int fn_00a83444(const K3*, int); %s fn_00a8e368(%s); }\n'%(r,sp),mk+' '+lp+' '+bc+' { int p[24]; '+p0+' p[1] = fn_00a83444(k, i + 20); for (int j = 0; j < n; j++) if (ch[j] >= 0) fn_00a8e368(ch[j], i + 9, %sp, 0); }'%('(int)' if 'const' not in sp else '')))
G('00a83d88','const s16* ch, int n, const s8* a, const s8* b, const K3* k','PKsiPKaS2_PK2K3',O,w=900)
