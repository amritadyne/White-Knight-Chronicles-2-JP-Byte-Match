import ms3; from ms3 import *
F.clear()
from mam import main
CB='struct Cb { int x[2]; u32* p; };\nstruct Pr { u32 a, b; };\nstruct __attribute__((aligned(128))) T { char x[80]; int a[256]; };\n'
BO=[]
MM=[('u8* h','static inline u32 m(u32 v, u32 s) { return (v << s) & (255 << s); }\n','h[0]','m(h[1], 4)','h[2]','h[3]'),
('u8* h','','h[0]','((h[1] << 4) & 0xff0)','h[2]','h[3]'),
('Hv* h','struct Hv { u32 i : 8, n : 8, t : 8, o : 8; };\n','h->i','(h->n << 4)','h->t','h->o'),
('Hv* h','struct Hv { u8 i; u8 z[3]; }; struct Hw { u32 i : 8, n : 8, t : 8, o : 8; };\n','h->i','(((Hw*)h)->n << 4)','((Hw*)h)->t','((Hw*)h)->o'),
('Hv* h','struct Hv { u8 i; u8 z[3]; }; struct Hw { u32 i : 8, n : 8, t : 8, o : 8; };\n','h->i','(((Hw*)h)->n << 4)','h->z[1]','h->z[2]'),
('Hv* h','struct Hv { u8 i; signed char n; u8 t, o; };\n','h->i','((u8)h->n << 4)','h->t','h->o'),
('Hv* h','struct Hv { u8 i; signed char n; u8 t, o; };\n','h->i','((h->n & 255) << 4)','h->t','h->o'),
('Hv* h','struct Hv { u8 i; signed char n, t, o; };\n','h->i','((u8)h->n << 4)','(u8)h->t','(u8)h->o'),
('Hv* h','struct Hv { u8 i; signed char n, t, o; };\n','h->i','((h->n & 255) << 4)','(h->t & 255)','(u8)h->o')]
for hp,pr,h0,h1,h2,h3 in MM:
  for a in ('((s & 255) << 8) | (%s | %s)'%(h1,h2),'(%s | %s) | ((s & 255) << 8)'%(h1,h2),'%s | (%s | ((s & 255) << 8))'%(h1,h2)):
   for b in ('((o & 0x7fffffff) + %s) | (o & 0x80000000)'%h3,'(o & 0x80000000) | ((o & 0x7fffffff) + %s)'%h3):
    for r in OR[:2]+OR[2:]:
     for w in WR[:3]: BO.append(CB+pr+'void f(T* t, Cb* c, %s, u32 s, u32 o) { t->a[h[0] + 128] = 1; t->a[h[0] + 144] = 0; '.replace('h[0]',h0)%hp+(r%(a,b)).replace('h[0]',h0)+w+' }')
C('00b40f7c','P1TP2CbPhjj',*[x for x in BO if 'u8* h' in x]); C('00b40f7c','P1TP2CbP2Hvjj',*[x for x in BO if 'Hv* h' in x])
if __name__=='__main__': main()
