import nn7,itertools; from nn7 import *
from par import par
F.clear()
HQ=H1.replace(st(0,'fn_00b7578c',['u64','u32','PE']),'extern "C" int fn_00b7578c(u64, u32, PE);\n').replace('struct Q {','struct En { u32 a, b; u64 c; };\nstruct R { u8 z[128]; u64 d[256]; };\nstruct Q {').replace('w2644; u8 z2[40]; u8 w2688[4]; };','x2644; u8 z2[40]; R r; };').replace('u32 w2632, w2636, w2640, x2644;','u32 w2632, w2636, w2640; En* w2644;')
HQ=HQ.replace('w2636, w2640, x2644;','w2636, w2640; En* w2644;')+'extern "C" int fn_00b76130(u64, u64, u32*, u64, int);\n'
if __name__=='__main__': print(HQ[-900:])
P=[]
C1=['if (!q || !a) return 0x80410a11; if ((u32)q & 127) return 0x80410a10; if ((u32)a & 15) return 0x80410a10;','if (!q || !a) return 0x80410a11; if (((u32)q & 127) || ((u32)a & 15)) return 0x80410a10;']
ST=['q->w2644[i].a = b; q->w2644[i].b = 256; q->r.d[i] = ((u64)(u32)&q->w2644[i] & ~7ULL) | 6;','q->w2644[i].a = b; q->w2644[i].b = 256; *(u64*)((u32)q + 2816 + i * 8) = ((u64)(u32)&q->w2644[i] & ~7ULL) | 6;']
O=['if (b == 1) { r = fn_00b76130((u32)q, (u32)&q->r, &i, (u32)a & ~7, 0); if (r) return r; } else { r = fn_00b76130((u32)q, (u32)&q->r, &i, 127, 1); if (r) return r; ST r = fn_01059508((u32)q); if (r) return r; }',
'if (b != 1) { r = fn_00b76130((u32)q, (u32)&q->r, &i, 127, 1); if (r) return r; ST r = fn_01059508((u32)q); if (r) return r; } else { r = fn_00b76130((u32)q, (u32)&q->r, &i, (u32)a & ~7, 0); if (r) return r; }']
for c,s,o in itertools.product(C1,ST,O):
  for z in ('if (!b) return 0x80410a02;','if (b == 0) { return 0x80410a02; }'):
   for ty in ('u32 b','int b','u32 b'):
    P.append((ty,HQ+'int f(Q* q, void* a, %s) { %s %s int r; u32 i; %s fn_00b7578c((u32)q, b, (PE)0); return 0; }'%(ty,c,z,o.replace('ST',s).replace('b)','b)'))))
P=[(t,b.replace('(u64)(u32)&q->w2644[i]','(u64)(u32)&q->w2644[i]')) for t,b in P]
C('00b74e40','P1QPvj',*dict.fromkeys(b for t,b in P if t[0]=='u'));C('00b74e40','P1QPvi',*[b for t,b in P if t[0]=='i'])
if __name__=='__main__': par('00b74e40',F['00b74e40'])
