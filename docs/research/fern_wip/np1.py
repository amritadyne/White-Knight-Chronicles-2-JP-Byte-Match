import no8,itertools; from no8 import *
F.clear()
HC=HI+'''struct At { u8 z[ZZ]; };
extern "C" int fn_00b76218(u64, u64, u64); extern "C" u32 fn_00bcdf30(u32, u32); extern "C" int fn_01059228(u32, u32, u64, u64, u16, u16, u64, u64, bool, u32, u32, bool, u16, u32); extern "C" int fn_01059208(u64, u64, u64); extern "C" int fn_010592a8(u64, u32, u64, u32, u32); extern "C" int fn_01059348(u64); extern "C" void fn_00bc80a0(u64, int, u32);
'''.replace('ZZ','512')
CK='if (!q) return 0x80410a11; if ((u32)q & 127) return 0x80410a10; '
A='fn_00bc80a0((u32)q, 0, 2688); int r = fn_00b76218((u32)&q->r, n, (u32)s); if (r) return r; q->w2644 = (En*)fn_00bcdf30(16, n * 16); if (!q->w2644) return 0x80410a04; '
A2=A.replace('int r','r').replace('q->w2644 = (En*)fn','{ void* m = (void*)fn').replace('n * 16); ','n * 16); q->w2644 = (En*)m; ').replace('if (!q->w2644) return 0x80410a04;','if (!m) return 0x80410a04; }')
P=[]
for a in (A,A2):
 for at in ('At a;','u64 a[64];','At a __attribute__((aligned(16)));'):
  for pt,ct in (('const u8*','(u32)pr'),('u32','pr')):
   for lp in ('for (int i = 0; i < 16; i++) { r = fn_010592a8((u32)s, 0, (u32)q->slots[i], 0, 1); if (r) return r; r = fn_01059348((u32)q->slots[i]); if (r) return r; }',):
    for tt in ('u16','u32'):
     for b8 in ('bool','u8'):
      ty=[ 'u32','u32','Sp*',tt,pt,'u32',b8,'u32','u32','u32']
      sg='Q* q, '+', '.join(t+' '+x for t,x in zip(ty,['n','cnt','s','g','pr','mc','ar','t1','t2','rq']))
      b=CK+('int r; ' if a is A2 else '')+a+at+' r = fn_01059228(3, 0x310000, (u32)&a, (u32)q->r.d, 256, g, %s, mc, ar, t1, t2, 0, 256, rq); if (r) return r; r = fn_01059208((u32)s, (u32)q, (u32)&a); if (r) return r; '%ct+lp+' r = fn_010592a8((u32)s, 0, (u32)(q->z + 384), 0, 0); if (r) return r; q->w2636 = cnt; q->w2640 = (u32)s; __lwsync(); return 0;'
      m='P1QjjP2Sp'+{'u16':'t','u32':'j'}[tt]+{'u32':'j','const u8*':'PKh'}[pt]+'j'+{'bool':'b','u8':'h'}[b8]+'jjj'
      C('00b752a0',m,HC+'struct Sp;\nint f(%s) { %s }'%(sg,b))
if __name__=='__main__': par('00b752a0',F['00b752a0'],80)
