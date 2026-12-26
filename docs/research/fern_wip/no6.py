import no5; from no5 import *
A=[body(s) for l,s in F['00b74e40']]
F.clear()
for a in A[:16]:
  for tr in ('(u64)(u32)&N[i] & ~7ULL) | 6','(u64)(u32)&N[i] & ~7ULL | 6','(u32)&N[i] | 6ULL'):
   for ca in ('(u32)a','(u64)(u32)a'):
    b=a.replace('En* w2644','u32 w2644').replace('q->w2644[i].b = 256;','q->w2644[i].b = 256; q->w2644[i].c = %s;'%ca).replace('((u64)(u32)&q->w2644[i] & ~7ULL) | 6',('('+tr if ') |' in tr else tr).replace('N[i]','q->w2644[i]')).replace('q->w2644[i]','((En*)q->w2644)[i]')
    C('00b74e40','P1QPvi' if ', int b)' in b else 'P1QPvj',b)
H2=no5.HQ+'extern "C" int fn_00b754f8(u64, E*); extern "C" int fn_00b755b4(u64, E*, int); extern "C" int fn_010591e8(u64); extern "C" int fn_01059308(u64); extern "C" int fn_01059408(u64); extern "C" int fn_00b75920(u64); extern "C" void fn_00bcdc40(void*);\nextern E g __asm__("lbl_e");\n'
import re
for p1 in ('if (!q) return 0x80410a11; if ((u32)q & 127) return 0x80410a10;',):
 for iv in ('for (int i = 0; i < 16; i++) { r = fn_010591e8((u32)q->slots[i]); if (r) return r; }','for (u32 i = 0; i < 16; i++) { r = fn_010591e8((u32)&q->slots[i]); if (r) return r; }','for (int i = 0; i < 16; i++) { int r = fn_010591e8((u32)q->slots[i]); if (r) return r; }'):
  for a in ('&g','(E*)(u32)&g'):
   for pr in ('P1Q','E'):
    C('00b74fd0','P1Q',H2.replace('fn_00b754f8(u64, E*)','fn_00b754f8(Q*, E*)' if pr!='E' else 'fn_00b754f8(u64, E*)').replace('fn_00b755b4(u64','fn_00b755b4(Q*' if pr!='E' else 'fn_00b755b4(u64')+'int f(Q* q) { %s int r = fn_00b754f8(%s, %s); if (r) return r; r = fn_00b755b4(%s, %s, 1); if (r) return r; %s r = fn_01059308((u32)q); if (r) return r; r = fn_01059408((u32)q); if (r) return r; r = fn_00b75920((u32)&q->r); if (r) return r; fn_00bcdc40(q->w2644); return r; }'%(p1,*( ('q',a)*2 if pr!='E' else ('(u32)q',a)*2),iv))
if __name__=='__main__': par('00b74e40',F['00b74e40']); par('00b74fd0',F['00b74fd0'])
