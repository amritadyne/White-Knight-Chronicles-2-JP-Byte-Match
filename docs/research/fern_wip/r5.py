import r3; from r3 import *
o=dict(F['00b1d394']); o2=dict(r3.s); F.clear()
D0='bool fn_00ae4d4c(Rd*, u16*, u16*, u16*); void fn_00ae4e2c(Rd*, u32);'
D1='bool fn_00ae4d4c(void*, u16*, u16*, u16*); void fn_00ae4e2c(void*, u16);'
import itertools
for n,b in (('f',o['f00']),('F',o['f01']),('s',o2['10']),('a',o['a00']),('g',b0)):
  assert D0 in b
  t=b.replace(D0,D1)
  F.setdefault('00b1d394',[]).append((n,t))
  # attribute loop in an inline helper
  m=re.search(r'u16 k, b, x; u32 v; (while \(fn_00ae4d4c.*?\} \})',t)
  if m:
    h='static inline void ats(Rd* r, stub_G* o) { u16 k, b, x; u32 v; %s }\n'%m.group(1)
    F['00b1d394'].append((n+'h',t.replace(m.group(0),'ats(r, o);').replace('stub_G* f(',h+'stub_G* f(')))
    inn=t[t.index('while (fn_00ae4d4c'):]
  # whole case body in an inline helper
  i=t.find('o->b.asg(r->st());'); j=t.find('r->lv();',i)
  if n in 'fa' and i>0:
    bd=t[i:j+8]
    F['00b1d394'].append((n+'H',t.replace(bd,'one(t, r, o);').replace('stub_G* f(','static inline void one(void* t, Rd* r, stub_G* o) { %s }\nstub_G* f('%bd)))
if __name__=='__main__': main()
