import p1; from p1 import *
F.clear()
b1=b0
FD={'u8b':'u8 st:8; u8 fl; u16 g;','u32b':'u32 st:8; u32 fl:8; u32 g:16;','u16b':'u16 st:8; u16 fl:8; u16 g;','u32c':'u32 st:8; u32 fl:8; u16 g;','at':'u8 st __attribute__((aligned(4))); u8 fl; u16 g;','vol':'volatile u8 st; u8 fl; u16 g;','sc':'signed char st; u8 fl; u16 g;','en':'enum { Z8 } st; int zq[0];'}
NN={'0':N0,'b':'Nd() : p(0), n(0), id(-1) { st = 0; a.rsv(6); }','c':'Nd() : p(0), n(0), id(-1) { set(0); a.rsv(6); } void set(int v) { st = v; }','d':'Nd(int v = 0) : st(v), p(0), n(0), id(-1) { a.rsv(6); }','e':'Nd() : st(0), p(0), n(0), id(-1) { a.rsv(6u); }'}
for k,f in FD.items():
  if k=='en': continue
  for n,c in NN.items():
    t=b1.replace('u8 st; u8 fl; u16 g;',f,1).replace(N0,c)
    F.setdefault('00b28360',[]).append((k+n,t))
F['00b28360'].append(('memset',b1.replace(N0,'Nd() : p(0), n(0), id(-1) { __builtin_memset(&st, 0, 1); a.rsv(6); }')))
F['00b28360'].append(('cast',b1.replace(N0,'Nd() : p(0), n(0), id(-1) { *(char*)this = 0; a.rsv(6); }')))
if __name__=='__main__': main()
