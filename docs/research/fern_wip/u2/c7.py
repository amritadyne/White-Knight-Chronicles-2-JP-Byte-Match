exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t=open(S+'/u2/c5.py').read(); exec(t[t.index("HP='"):t.index("for kt,mg")])
P2='extern "C" { int fn_00a83444(u16*, int); void fn_00a8e368(int, int, int, int); }\n'
O=[]
GA='static inline s64 ga(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; }\n'
SS=['static inline void st(u16& a, u16& b, u16& c, s64 m) { a = m; b = m >> 16; c = m >> 32; }\n']
OR=['static inline void orr(u16& a, u16& b, u16& c, s64 q) { st(a, b, c, ga(a, b, c) | q); }\n','static inline void orr(u16& a, u16& b, u16& c, s64 q) { s64 m = ga(a, b, c); m |= q; st(a, b, c, m); }\n','static inline void orr(u16& a, u16& b, u16& c, s64 q) { st(a, b, c, q | ga(a, b, c)); }\n']
for ty,m in (('s16*','Psii'),('u16*','Ptii')):
 O=[]
 for s_ in SS:
  for o in OR:
   for idx in ('k[%d]','((u16*)a)[%d]','*(k + %d)'):
    A=', '.join(idx%n for n in (0,1,2)); B=', '.join(idx%n for n in (3,4,5))
    for b in ('if (R1) { a[i] = v; return; } if (!(R2)) return; s64 q = (s64)1 << i; if (((ga(BB) >> i) & 1) && a[i] == v) return; a[i] = v; orr(AA, q); orr(BB, q);','if (R1) a[i] = v; else if (R2) { s64 q = (s64)1 << i; if (!((ga(BB) >> i) & 1) || a[i] != v) { a[i] = v; orr(AA, q); orr(BB, q); } }','if (R1) { a[i] = v; return; } if (!(R2)) return; if (((ga(BB) >> i) & 1) && a[i] == v) return; a[i] = v; orr(AA, (s64)1 << i); orr(BB, (s64)1 << i);','if (R1) { a[i] = v; return; } if (!(R2)) return; if (((ga(BB) >> i) & 1) && ((s16*)a)[i] == v) return; s64 q = (s64)1 << i; a[i] = v; orr(AA, q); orr(BB, q);'):
     for r1 in ('(u32)(i - 38) <= 23','i >= 38 && i <= 61'):
      O.append((GA+s_+o,('u16* k = (u16*)a; ' if 'k' in idx else '')+b.replace('R1',r1).replace('R2','(u32)(i - 6) <= 31').replace('AA',A).replace('BB',B)))
 G('00a83318','%s a, int i, int v'%ty,m,O,w=900)
O=[]
for mk in ('g(k[0], k[1], k[2])','g2(k)'):
  for l1 in ('for (int j = 0; j < n; j++) { int h = ch[j]; if (h >= 0) { int x = fn_00a83444(k, 24); int y = fn_00a83444(k, 25); fn_00a8e368(h, 14, x, y); } }','for (int j = 0; j < n; j++) { s16 h = ch[j]; if (h >= 0) { int x = fn_00a83444(k, 24); int y = fn_00a83444(k, 25); fn_00a8e368(h, 14, x, y); } }','const s16* q = ch; for (int j = 0; j < n; j++) { int h = *q++; if (h >= 0) { int x = fn_00a83444(k, 24); int y = fn_00a83444(k, 25); fn_00a8e368(h, 14, x, y); } }'):
   for ps in ('if (c && c[i] > 0) { p[0] = c[i]; p[1] = e[i]; } else if (d[i] > 0) { p[0] = d[i]; p[1] = f_[i]; } else { p[0] = 0; p[1] = 0; }','if (c && c[i] > 0) { p[0] = c[i]; p[1] = e[i]; } else if (d[i] > 0) { p[0] = d[i]; p[1] = f_[i]; } else { p[1] = 0; p[0] = 0; }','if (c && c[i] > 0) { p[0] = c[i]; p[1] = e[i]; } else if (d[i] > 0) { p[0] = d[i]; p[1] = f_[i]; } else { p[0] = p[1] = 0; }'):
    for l2 in ('if (ch[j] >= 0) fn_00a8e368(ch[j], i + 15, (int)p, 0);','int h = ch[j]; if (h >= 0) fn_00a8e368(h, i + 15, (int)p, 0);'):
     O.append((HP+P2,'s64 m = '+mk+'; if (m & 0x3000000) { '+l1+' } for (int i = 0; i < 4; i++) { if (m & (((s64)1 << (i + 26)) | ((s64)1 << (i + 30)) | ((s64)1 << (i + 34)))) { int p[5]; '+ps+' p[2] = fn_00a83444(k, i + 26); p[3] = fn_00a83444(k, i + 30); p[4] = fn_00a83444(k, i + 34); for (int j = 0; j < n; j++) { '+l2+' } } }'))
G('00a83ae4','const s16* ch, int n, const s8* d, const s8* c, const s8* f_, const s8* e, u16* k','PKsiPKaS2_S2_S2_Pt',O,w=1200)
