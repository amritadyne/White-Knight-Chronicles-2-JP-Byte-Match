from dl3 import *
import dl3
a='00b9c854'; V=[]; N=[]
base=K[a][0].replace(E,EC)
for at in ('pure','const','pure, nothrow','const, nothrow'):
  for call in ('if (fn_00b9c668(m, p)) return 1;','int r = fn_00b9c668(m, p); if (r) return 1;','if (fn_00b9c668(m, p) != 0) return 1;','A(!fn_00b9c668(m, p));','int r; r = fn_00b9c668(m, p); A(r == 0);'):
    for dec in (0,1,2):
      z=base.replace('__attribute__((pure))','__attribute__((%s))'%at).replace('if (fn_00b9c668(m, p)) return 1;',call)
      if dec==1: z=z.replace('mchunkptr next = chunk_plus_offset(p, sz);','mchunkptr next; ').replace('A(!cinuse(p));','next = chunk_plus_offset(p, sz); A(!cinuse(p));',1)
      if dec==2: z=z.replace('size_t sz = p->head & ~(PINUSE_BIT|CINUSE_BIT);','size_t h = p->head; size_t sz = h & ~(PINUSE_BIT|CINUSE_BIT);')
      V.append(z); N.append((at,call[:28],dec))
real='static int __attribute__((noinline)) stub_any_chunk(mstate m, mchunkptr p) { if (!((is_aligned(chunk2mem(p))) || (p->head == FENCEPOST_HEAD))) return 1; if (!(ok_address(m, p))) return 1; return 0; }\n'
for c in ('',' __inline__'):
  V.append(base.replace('int f(',real+'int f(').replace('fn_00b9c668(m, p)','stub_any_chunk(m, p)')); N.append('real')
r,D=cs.score(a,V); print([(r[i],N[i]) for i in sorted(range(len(V)),key=lambda i:r[i])[:14]],r); i=r.index(min(r)); bat.show(a,D[i],600)
