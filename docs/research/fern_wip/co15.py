from co14 import *
from co13 import IN
LPS={'a':'for (c = l - f; 0 < c; ) { s.resize(c); @@ }','h':'c = l - f; for (;;) { if (!(0 < c)) break; s.resize(c); @@ }','g':'c = l - f; while (c != 0) { s.resize(c); @@ }','d':'c = l - f; if (0 < c) do { s.resize(c); @@ } while (0 < c);','n':'u32 b = l - f; for (c = b; 0 < c; ) { s.resize(c); @@ }','x':'for (c = l - f; c; ) { s.resize(c); @@ }'}
DC2=DC_+['u32 c = 0; Bs<E> s; u32 n1 = l1 - f1;']
def m15(t,r,i,lo,x,e,d,ft='0'):
  bb=SIG['v'][0]+'\n  '+DC2[d]+'\n  if (l2[-1] != 0) { s.assign(f2, l2); f2 = s.cstr(); }\n  '+LL[x].replace('@',EX[e][0])+EX[e][1]+'\n}\n'
  return (HP+IN[i](bb)+FT[ft].replace('@@',LPS[lo].replace('@@',TT[t].replace('@',C)))).replace(RO,EX2+RZ[r])
if __name__=='__main__':
  J=[(m15(t,r,i,lo,x,e,d),t+r+i+lo+str(x)+str(e)+str(d)) for t in ('k9','kF','k7') for r in '0' for i in '0rpaisn' for lo in LPS for x in (0,3) for e in (0,1) for d in (0,1)]
  print(len(J)); s=evm(J,top=14,out='co15'); msd(s); show(s,w=160)
