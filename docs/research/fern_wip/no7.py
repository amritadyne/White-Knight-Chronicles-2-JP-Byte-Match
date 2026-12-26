import no6; from no6 import *
F.clear()
import itertools
IV=['for (int i = 0; i < 16; i++) { r = fn_010591e8((u32)q->slots[i]); if (r) return r; }','for (int i = 0; i < 16; i++) { r = fn_010591e8((u32)((u8*)q + 512 + i * 128)); if (r) return r; }','int i; for (i = 0; i < 16; i++) { r = fn_010591e8((u32)q->slots[i]); if (r) goto out; }']
PR=[('','&g'),('E* e = &g; ','e'),('u64 ea = (u32)q; ','&g'),('','(E*)gp'),('E* e = gp; ','e')]
X=[('fn_00b754f8(u64, E*)','fn_00b755b4(u64, E*','(u32)q'),('fn_00b754f8(Q*, E*)','fn_00b755b4(Q*, E*','q')]
for iv,(d,a),(x1,x2,qa),st_,nl in itertools.product(IV,PR,X,(0,1,2),(0,1)):
  if 'ea' in d and qa=='q': continue
  hd='if (!q) return 0x80410a11; if ((u32)q & 127) return 0x80410a10; '
  b=d+'r = fn_00b754f8(%s, %s); if (r) return r; r = fn_00b755b4(%s, %s, 1); if (r) return r; %s r = fn_01059308((u32)q); if (r) return r; r = fn_01059408((u32)q); if (r) return r; r = fn_00b75920((u32)&q->r); if (r) return r; fn_00bcdc40(q->w2644); return %s;'%(qa,a,qa,a,iv,'0' if nl else 'r')
  if 'ea' in d: b=b.replace('(u32)q)','ea)').replace('(u32)q,','ea,')
  if st_==0: b='int f(Q* q) { %s int r; %s }'%(hd,b)
  elif st_==1: b='int f(Q* q) { int r = 0x80410a11; if (!q) return r; r = 0x80410a10; if ((u32)q & 127) return r; %s }'%b
  else: b='int f(Q* q) { int r; if (!q) r = 0x80410a11; else if ((u32)q & 127) r = 0x80410a10; else { %s } out: return r; }'%b.replace('return r;','goto out;').replace('return 0;','')
  if 'goto out' in b and 'out:' not in b: b=b[:-1]+' out: return r; }'
  C('00b74fd0','P1Q',H2.replace('fn_00b754f8(u64, E*)',x1).replace('fn_00b755b4(u64, E*',x2)+'extern E* const gp __asm__("lbl_ep");\n'+b)
if __name__=='__main__': print(len(F['00b74fd0'])); par('00b74fd0',F['00b74fd0'],40)
