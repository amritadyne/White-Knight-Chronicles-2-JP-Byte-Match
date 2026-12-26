import no7; from no7 import *
from nd6 import SC
Z=[body(F['00b74fd0'][k][1]) for k in (30,31,33,60,84,0,1,2)]
F.clear()
print(Z[0][-1100:-700])
GD=['static E gg; static E* const gp = &gg;','static E gg; static E* gp = &gg;','extern E gg __asm__("lbl_e2"); static E* const gp = &gg;','namespace { struct T3 { E e; } tt; }\n#define gp (&tt.e)','struct S3 { static E e; }; E S3::e;\n#define gp (&S3::e)','extern u8 ga[] __asm__("lbl_e3");\n#define gp ((E*)ga)','static inline E* gg_() { static E x; return &x; }\n#define gp gg_()','static inline E* gg_() { return &g; }\n#define gp gg_()','extern u32 ga[] __asm__("lbl_e3");\n#define gp ((E*)(u32)ga)']
for z in Z:
  for gd in GD:
    y=z.replace('extern E* const gp __asm__("lbl_ep");',gd)
    if '#define' in gd and 'gp' not in y.split(gd)[1]: y=y.replace(', &g)',', gp)').replace(', &g,',', gp,')
    C('00b74fd0','P1Q',y)
HI=H2.replace('extern "C" int fn_00b754f8(u64, E*);','extern "C" int fn_00b76498(u64, u64);')
C1=['if (!q || !e) return 0x80410a11; if (((u32)q & 127) || ((u32)e & 127)) return 0x80410a10;','if (!q) return 0x80410a11; if (!e) return 0x80410a11; if ((u32)q & 127) return 0x80410a10; if ((u32)e & 127) return 0x80410a10;']
for c in C1:
  for t in ('u32 i; int r = fn_00b76130((u32)q, (u32)&q->r, &i, 23, 1); if (r) return r; __lwsync(); return fn_00b76498((u32)q, (u32)e);','u32 i; int r = fn_00b76130((u32)q, (u32)&q->r, &i, 23, 1); if (r) return r; __lwsync(); r = fn_00b76498((u32)q, (u32)e); return r;','u32 i; int r = fn_00b76130((u32)q, (u32)&q->r, &i, 23, 1); if (!r) { __lwsync(); r = fn_00b76498((u32)q, (u32)e); } return r;'):
   for sg in ('u32 i;','u32 i[2];','u64 pad; u32 i;'):
    C('00b754f8','P1QP1E',HI+'int f(Q* q, E* e) { %s %s }'%(c,t.replace('u32 i;',sg).replace('&i',('i' if '[' in sg else '&i'))))
for v in ('T','R'):
 for c in ('if (!t) return 0x80410a11; if ((u32)t & 127) return 0x80410a10;',):
  for t in ('int r = sc2(t->c, 0, 129); if (r) return r; r = sc1(t->b, 106); if (r) return r; r = sc1(t->a, 101); return r;','int r = sc2(t->c, 0, 129); if (r) return r; r = sc1(t->b, 106); if (r) return r; return sc1(t->a, 101);','int r = sc2(t->c, 0, 129); if (r != 0) return r; r = sc1(t->b, 106); if (r != 0) return r; r = sc1(t->a, 101); if (r != 0) return r; return 0;'):
   C('00b75920','P1T',SA+SC+'struct T { u8 z[84]; u32 a, b, z2, c; };\nint f(T* t) { %s %s }'%(c,t))
if __name__=='__main__':
  for a in ('00b754f8','00b75920','00b74fd0'): par(a,F[a],40)
