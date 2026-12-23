import p1; from p1 import *
F.clear()
ST={'char':'*(char*)this = 0;','sch':'*(signed char*)this = 0;','u8':'*(u8*)this = 0;','bool':'*(bool*)this = false;','ref':'zr(st);','rc':'zc((char&)st);','ptr':'zp(&st);','c2':'*(char*)&st = 0;','m':'st = 0;'}
FN='static inline void zr(u8& x) { x = 0; } static inline void zc(char& x) { x = 0; } static inline void zp(u8* x) { *x = 0; }\n'
for s in ST:
  for o in ('{X n = 0; id = -1;','{ n = 0; X id = -1;','{ n = 0; id = -1; X'):
    for rv in ('a.rsv(6);','u32 k = 6; a.rsv(k);'):
      t=b0.replace(N0,'Nd() : p(0) '+o.replace('X',ST[s])+' '+rv+' }').replace('struct Nd {',FN+'struct Nd {',1)
      F.setdefault('00b28360',[]).append((s+str(o.index('X'))+str(len(rv)),t))
      if s=='m': F['00b28360'].append(('C'+s+str(o.index('X'))+str(len(rv)),t.replace('u8 st;','char st;')))
if __name__=='__main__': main()
