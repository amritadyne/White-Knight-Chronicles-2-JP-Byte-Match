exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t5=open(S+'/u2/c5.py').read(); exec(t5[t5.index("HP='"):t5.index("for kt,mg")])
P2='extern "C" { int fn_00a83444(u16*, int); void fn_00a8e368(int, int, int, int); }\n'
BD='if (m & 0x3000000) { for (int j = 0; j < n; j++) { int h = ch[j]; if (h >= 0) { int x = fn_00a83444(@, 24); int y = fn_00a83444(@, 25); fn_00a8e368(h, 14, x, y); } } } for (int i = 0; i < 4; i++) { if (m & (((s64)1 << (i + 26)) | ((s64)1 << (i + 30)) | ((s64)1 << (i + 34)))) { int p[5]; if (c && c[i] > 0) { p[0] = c[i]; p[1] = e[i]; } else if (d[i] > 0) { p[0] = d[i]; p[1] = f_[i]; } else { p[0] = 0; p[1] = 0; } p[2] = fn_00a83444(@, i + 26); p[3] = fn_00a83444(@, i + 30); p[4] = fn_00a83444(@, i + 34); for (int j = 0; j < n; j++) if (ch[j] >= 0) fn_00a8e368(ch[j], i + 15, (int)p, 0); } }'
from collections import defaultdict
Gp=defaultdict(list)
for kt,m in (('const u16*','PKt'),('u16*','Pt'),('int','i'),('u32','j'),('s16*','Ps'),('const s16*','PKs'),('const K3*','PK2K3'),('K3*','P2K3')):
 for qd,q in (('const u16* q = (const u16*)k; ','q'),('u16* q = (u16*)k; ','q'),('const K3* z = (const K3*)k; ','z')):
  for mk in ('g(q[0], q[1], q[2])','g2(q)','((K3*)q)->get()','g3((const K3*)q)'):
   if q=='z': mk={'g(q[0], q[1], q[2])':'g(z->a, z->b, z->c)','g2(q)':'g2((const u16*)z)','((K3*)q)->get()':'z->get()','g3((const K3*)q)':'g3(z)'}[mk]
   for use in ('(u16*)k','(u16*)'+q):
    Gp[kt,m].append((HP+P2,qd+'s64 m = '+mk+'; '+BD.replace('@',use)))
for (kt,m),L in Gp.items():
  if m[1:]=='Ks': m=m
  mm='PKsiPKaS2_S2_S2_'+{'PKs':'S0_'}.get(m,m)
  G('00a83ae4','const s16* ch, int n, const s8* d, const s8* c, const s8* f_, const s8* e, %s k'%kt,mm,L,w=300)
