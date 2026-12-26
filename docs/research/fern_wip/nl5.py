from ng5 import *
F.clear()
from mam import main
P=[]
D='d[tb[(y & 1) * 64 + x * 4 + %d]]'
for inn in (' '.join((D+' = q->%s;')%(i,c) for i,c in enumerate('rgba'))+' q++;',' '.join((D+' = q->v[%d];')%(i,i) for i in range(4))+' q++;',' '.join((D+' = q[x].%s;')%(i,c) for i,c in enumerate('rgba')),' '.join((D+' = s[x].%s;')%(i,c) for i,c in enumerate('rgba')),'px(d, tb + (y & 1) * 64 + x * 4, q); q++;',' '.join((D+' = ((u8*)q)[%d];')%(i,i) for i in range(4))+' q++;'):
  for lp in ('for (int y = 0; y < 4; y++) { @ s += 16; d += 64; }','for (int y = 0; ; ) { @ y++; s += 16; if (y == 4) break; d += 64; }','for (int y = 0; y < 4; y++) { @ s = q; d += 64; }','for (int y = 0; y < 4; y++, s += 16, d += 64) { @ }','for (int y = 0; y < 4; y++) { @ d += 64; }'):
   for ty in ('Px','u32'):
    if ty=='u32' and 'q)' not in inn: continue
    q='const %s* q = s;'%ty
    b=lp.replace('@',q+' for (int x = 0; x < 16; x++) { %s }'%inn)
    if 's +=' not in lp and 's = q' not in lp: b='const %s* q = s; '%ty+b.replace(q,'')
    P.append((ty,SA+'struct Px { union { struct { u8 r, g, b, a; }; u8 v[4]; }; };\nextern const u32 tb[128] __asm__("lbl_tb");\nstatic inline void px(u8* d, const u32* t, const %s* p) { const u8* v = (const u8*)p; d[t[0]] = v[0]; d[t[1]] = v[1]; d[t[2]] = v[2]; d[t[3]] = v[3]; }\nint f(const %s* s, u8* d) { %s return 0; }'%(ty,ty,b)))
C('00b850ac','PK2PxPh',*[p for t,p in P if t=='Px']);C('00b850ac','PKjPh',*[p for t,p in P if t!='Px'])
if __name__=='__main__': main()
