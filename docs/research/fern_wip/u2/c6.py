exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t=open(S+'/u2/c5.py').read(); exec(t[t.index("HP='"):t.index("for kt,mg")])
P2='extern "C" { int fn_00a83444(u16*, int); void fn_00a8e368(int, int, int, int); }\n'
O=[]
for mk in ('g(k[0], k[1], k[2])','g2(k)'):
 for p0 in ('p[0] = (b ? b[i] : 0) + a[i];','s8 x = a[i]; s8 y = 0; if (b) y = b[i]; p[0] = y + x;','s8 x = a[i]; s8 y; if (b) y = b[i]; else y = 0; p[0] = y + x;','s8 x = a[i], y = b ? b[i] : 0; p[0] = x + y;','int y; if (b) y = b[i]; else y = 0; p[0] = y + a[i];','int x = a[i]; int y; if (b) y = b[i]; else y = 0; p[0] = y + x;','p[0] = a[i] + (b == 0 ? 0 : b[i]);','p[0] = sb(b, i) + a[i];','p[0] = a[i] + sb(b, i);','s8 x = a[i]; p[0] = sb(b, i) + x;'):
  for sb in ('static inline s8 sb(const s8* b, int i) { return b ? b[i] : 0; }\n','static inline int sb(const s8* b, int i) { if (b) return b[i]; return 0; }\n','static inline s8 sb(const s8* b, int i) { if (!b) return 0; return b[i]; }\n'):
   for pos in ('s64 m = MK; for (int i = 0; i < 4; i++) {','s64 m = MK; int p[4]; for (int i = 0; i < 4; i++) {'):
    O.append((HP+sb+P2,pos.replace('MK',mk)+' if ((m >> (i + 20)) & 1) { '+('' if ' p[4]' in pos else 'int p[4]; ')+p0+' p[1] = fn_00a83444(k, i + 20); for (int j = 0; j < n; j++) if (ch[j] >= 0) fn_00a8e368(ch[j], i + 9, (int)p, 0); } }'))
G('00a83d88','const s16* ch, int n, const s8* a, const s8* b, u16* k','PKsiPKaS2_Pt',O,w=700)
O=[]
for g in ('static inline s64 gg(const u16* k) { return (k[1] << 16) | ((s64)k[2] << 32) | k[0]; }\n','static inline s64 ga(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; }\nstatic inline s64 gg(const u16* k) { return ga(k[0], k[1], k[2]); }\n'):
 for st_ in ('static inline void ss(u16* k, s64 m) { k[0] = m; k[1] = m >> 16; k[2] = m >> 32; }\n','static inline void ss(u16* k, s64 m) { u16 a = m, b = m >> 16, c = m >> 32; k[0] = a; k[1] = b; k[2] = c; }\n'):
  for r in ('(u32)(i - 38) <= 23','i >= 38 && i <= 61'):
   for r2 in ('(u32)(i - 6) <= 31','i >= 6 && i <= 37'):
    for b in ('if (R1) { a[i] = v; return; } if (!(R2)) return; s64 b = (s64)1 << i; if (((gg(k + 3) >> i) & 1) && a[i] == v) return; a[i] = v; ss(k, gg(k) | b); ss(k + 3, gg(k + 3) | b);','if (R1) a[i] = v; else if (R2) { s64 b = (s64)1 << i; if (!((gg(k + 3) >> i) & 1) || a[i] != v) { a[i] = v; ss(k, gg(k) | b); ss(k + 3, gg(k + 3) | b); } }','if (R1) { a[i] = v; return; } if (!(R2)) return; if (((gg(k + 3) >> i) & 1) && a[i] == v) return; a[i] = v; s64 b = (s64)1 << i; ss(k, gg(k) | b); ss(k + 3, gg(k + 3) | b);'):
     O.append((g+st_,'u16* k = (u16*)a; '+b.replace('R1',r).replace('R2',r2)))
G('00a83318','s16* a, int i, int v','Psii',O,w=900)
O=[]
for mk in ('g(k[0], k[1], k[2])','g2(k)'):
 for c1 in ('if (m & 0x3000000)','if ((m >> 24) & 3)','if (m & (((s64)1 << 24) | ((s64)1 << 25)))'):
  for c2 in ('if (m & (((s64)1 << (i + 26)) | ((s64)1 << (i + 30)) | ((s64)1 << (i + 34))))',):
   for ps in ('if (c && c[i] > 0) { p[0] = c[i]; p[1] = e[i]; } else if (d[i] > 0) { p[0] = d[i]; p[1] = f_[i]; } else { p[0] = 0; p[1] = 0; }','if (c && c[i] > 0) { p[0] = c[i]; p[1] = e[i]; } else if (d[i] > 0) { p[0] = d[i]; p[1] = f_[i]; } else { p[1] = 0; p[0] = 0; }'):
    for pn in (5,6,8):
     O.append((HP+P2,'s64 m = '+mk+'; '+c1+' { for (int j = 0; j < n; j++) if (ch[j] >= 0) { int x = fn_00a83444(k, 24); fn_00a8e368(ch[j], 14, x, fn_00a83444(k, 25)); } } for (int i = 0; i < 4; i++) { '+c2+' { int p[%d]; '%pn+ps+' p[2] = fn_00a83444(k, i + 26); p[3] = fn_00a83444(k, i + 30); p[4] = fn_00a83444(k, i + 34); for (int j = 0; j < n; j++) if (ch[j] >= 0) fn_00a8e368(ch[j], i + 15, (int)p, 0); } }'))
G('00a83ae4','const s16* ch, int n, const s8* d, const s8* c, const s8* f_, const s8* e, u16* k','PKsiPKaS2_S2_S2_Pt',O,w=1200)
