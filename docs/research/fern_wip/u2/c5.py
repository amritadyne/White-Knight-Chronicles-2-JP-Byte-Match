exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
HP='static inline s64 g(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; }\nstatic inline s64 g2(const u16* k) { return (k[1] << 16) | ((s64)k[2] << 32) | k[0]; }\nstruct K3 { u16 a, b, c; s64 get() const { return (b << 16) | ((s64)c << 32) | a; } bool bit(int n) const { return (get() >> n) & 1; } };\nstatic inline s64 g3(const K3* k) { return (k->b << 16) | ((s64)k->c << 32) | k->a; }\nunion Ku { struct { u16 a, b, c; } s; };\n'
for kt,mg in (('const u16*','P'),('u16*','P'),('int','i'),('const K3*','P')):
 for mk in ('g(q[0], q[1], q[2])','g2(q)','((K3*)q)->get()','g3((const K3*)q)'):
  for pos in (0,1,2):
   for p0 in ('int p[4]; p[0] = (b ? b[i] : 0) + a[i];','int o = a[i]; if (b) o += b[i]; int p[4]; p[0] = o;','int o = 0; if (b) o = b[i]; int p[4]; p[0] = o + a[i];'):
    for lp in ('for (int i = 0; i < 4; i++)','for (int i = 0; i <= 3; i++)'):
     for np in ('n','n_'):
      qd='const u16* q = (const u16*)k; '
      b=['%s s64 m = MK; LP { BODY }','s64 m; %s m = MK; int i; for (i = 0; i < 4; i++) { BODY }','int i = 0; %s s64 m = MK; for (; i < 4; i++) { BODY }'][pos]%qd
      b=b.replace('LP',lp).replace('MK',mk).replace('BODY','if ((m >> (i + 20)) & 1) { '+p0+' p[1] = fn_00a83444(Kk, i + 20); for (int j = 0; j < n; j++) if (ch[j] >= 0) fn_00a8e368(ch[j], i + 9, (int)p, 0); }')
      b=b.replace('Kk','(u16*)k')
      if np=='n_': 
        if kt!='u16*': continue
        b=b.replace('(u16*)k','(u16*)(u32)k')
      sg='Ps' if 0 else ''
      m={'const u16*':'PKsiPKaS2_PKt','u16*':'PKsiPKaS2_Pt','int':'PKsiPKaS2_i','const K3*':'PKsiPKaS2_PK2K3'}[kt]
      O.append((kt,m,HP+'extern "C" { int fn_00a83444(u16*, int); void fn_00a8e368(int, int, int, int); }\n',b))
from collections import defaultdict
Gp=defaultdict(list)
for k,m,h,b in O: Gp[k,m].append((h,b))
for (k,m),L in Gp.items(): G('00a83d88','const s16* ch, int n, const s8* a, const s8* b, %s k'%k,m,L,w=700)
