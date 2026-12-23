import s7,itertools; from s7 import *
b=dict(F['00b15a14'])['00']; F.clear()
i=b.index('if (c &&'); j=b.index(' }\n// as'); blk=b[i:j]; m=re.match(r'if \((.*?<= 1)\) \{ (.*) \}$',blk); cond,bod=m.groups()
O='d.a = a; d.b = b; d.c = c; u32 z = t->f16;'; assert O in bod
def add(k,t): F.setdefault('00b15a14',[]).append((k,t))
DD='D() : a(0), c(0), b(0) {}'
for dt in (0,1,2):
  h=b
  if dt==1: h=h.replace(DD,DD+' ~D() {}')
  if dt==2: h=h.replace(DD,'D() { a = 0; c = 0; b = 0; }')
  for ret in (0,1,2):
    nb=blk if not ret else ('if (!(%s)) return; %s'%(cond,bod) if ret==1 else 'if (c == 0) return; if ((u16)(b - 1) > 1) return; %s'%bod)
    for oi,o in enumerate((O,'d.b = b; d.a = a; d.c = c; u32 z = t->f16;','d.a = a; d.c = c; d.b = b; u32 z = t->f16;','d.st(a, b, c); u32 z = t->f16;','u32 z; d.a = a; d.b = b; d.c = c; z = t->f16;')):
      add('%d%d%d'%(dt,ret,oi),h.replace(blk,nb.replace(O,o)).replace('struct D { ','struct D { void st(u32 x, u32 y, u32 w) { a = x; b = y; c = w; } '))
if __name__=='__main__': main()
