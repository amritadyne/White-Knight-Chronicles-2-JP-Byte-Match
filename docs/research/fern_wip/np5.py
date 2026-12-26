import np3,itertools; from np3 import *
F.clear()
base=HI.replace('extern "C" int fn_00b76498(u64, u64);','')
P=[]
for pm in itertools.product((0,1),repeat=4):
  a,b,c,d=pm  # memset ptr, init ptr, attr/create ptr, flag ptr
  X=base+'struct At { u8 z[512]; };\nstruct Sp;\n'
  X+='extern "C" int fn_00b76218(%s, u64, %s); '%(('void*','Sp*') if b else ('u64','u64'))
  X+='extern "C" void* fn_00bcdf30(u32, u32); extern "C" void fn_00bc80a0(%s, int, u32); '%('void*' if a else 'u64')
  X+='extern "C" int fn_01059228(u32, u32, %s, %s, u16, u16, %s, u64, u8, u32, u32, u8, u16, u32); extern "C" int fn_01059208(%s, %s, %s); '%(('At*','const u64*','const u8*','Sp*','Q*','const At*') if c else ('u64',)*6)
  X+='extern "C" int fn_010592a8(%s, u32, %s, u32, u32); extern "C" int fn_01059348(%s);\n'%(('Sp*','void*','void*') if d else ('u64',)*3)
  U=lambda f,e: e if f else '(u32)'+e
  for sl in ('q->slots[i]','((u8*)q + 512 + i * 128)'):
   for it in ('int','u32'):
    for so in ('q->w2636 = cnt; q->w2640 = (u32)s;','q->w2640 = (u32)s; q->w2636 = cnt;'):
     s_='int f(%s) { %s fn_00bc80a0(%s, 0, 2688); int r = fn_00b76218(%s, n, %s); if (r) return r; q->w2644 = (En*)fn_00bcdf30(16, n * 16); if (!q->w2644) return 0x80410a04; At a; r = fn_01059228(3, 0x310000, %s, %s, 256, g, %s, mc, ar, t1, t2, 0, 256, rq); if (r) return r; r = fn_01059208(%s, %s, %s); if (r) return r; '%(sg,CK,U(a,'q'),U(b,'&q->r'),U(b,'s'),U(c,'&a'),U(c,'q->r.d'),U(c,'pr'),U(c,'s'),U(c,'q'),U(c,'&a'))
     s_+='for (%s i = 0; i < 16; i++) { r = fn_010592a8(%s, 0, %s, 0, 1); if (r) return r; r = fn_01059348(%s); if (r) return r; } r = fn_010592a8(%s, 0, %s, 0, 0); if (r) return r; %s __lwsync(); return 0; }'%(it,U(d,'s'),U(d,sl),U(d,sl),U(d,'s'),U(d,'(q->z + 384)'),so)
     C('00b752a0','P1QjjP2SptPKhjbjjj',X+s_)
if __name__=='__main__': print(len(F['00b752a0'])); par('00b752a0',F['00b752a0'],80)
