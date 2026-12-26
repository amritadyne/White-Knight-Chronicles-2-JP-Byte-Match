import ny3; from ny3 import *
k=[s for _,s in F['00ae19a0'][72:76]]; b0=[s for _,s in F['00ae022c']]
F.clear()
F['00ae19a0']=[('',s.replace('t->a20 < t->a24','t->a20 >= t->a24').replace('t->a32 <= 255','t->a32 > 255').replace('t->a32 < 256','t->a32 >= 256').replace('d <= 255','d > 255')) for s in k]
R=[]
s=b0[0]
s=s.replace('t->mg = 0x72776c6b; t->a = 0; ','t->mg = 0x72776c6b; ')
for o in ('ra.proto = 2; ra.shr = 512; ra.key = 0; t->a = 0; ra.fl = 0; ra.nm[0] = 0; ','ra.proto = 2; ra.shr = 512; ra.key = 0; ra.fl = 0; t->a = 0; ra.nm[0] = 0; ','ra.proto = 2; ra.shr = 512; ra.key = 0; ra.fl = 0; ra.nm[0] = 0; t->a = 0; ','t->a = 0; ra.fl = 0; ra.nm[0] = 0; ra.proto = 2; ra.shr = 512; ra.key = 0; ','t->a = 0; ra.proto = 2; ra.shr = 512; ra.key = 0; ra.fl = 0; ra.nm[0] = 0; '):
  for c in ('t->a = 0; ',"t->a = 0; t->mg = 0; "):
    for nm in ("ra.nm[0] = 0","ra.nm[0] = '\\0'"):
     q=s.replace('ra.proto = 2; ra.shr = 512; ra.key = 0; ra.fl = 0; ra.nm[0] = 0; ',o.replace('ra.nm[0] = 0',nm))
     R.append(('',q))
     R.append(('',q.replace('RA ra; ','RA ra; u32* h = &t->a; ').replace('t->a = 0; ra.','*h = 0; ra.').replace('(u32)&t->a','(u32)h')))
F['00ae022c']=R
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],26); print([(x[0],x[2][-7:-4]) for x in r][:5])
