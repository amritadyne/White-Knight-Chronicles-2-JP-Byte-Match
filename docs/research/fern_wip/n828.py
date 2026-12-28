import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n827 import *
Q=[]
def rr(*p):
  def f(t):
    for a,b in p:
      assert a in t,a
      t=t.replace(a,b)
    return t
  return f
L={'lk1':rr(('struct Lk {','struct Lk { int d;')),'lib':rr(('{ Li i("C"); in(i); }','{ in(Li("C")); }')),'nk':rr(('  Lk l(0); const Fb* ps','  Lk lk(0); const Fb* ps')),'fr':rr(('if (f.eq(l)) st |= 1;','if (f.eq(l)) { st |= 1; }')),
'0':rr(),'l2':V['l2'],'l3':V['l3'],'p2':rr(('const Pf_A& p = uf_A(io.getloc());','const Pf_A* q = &uf_A(io.getloc()); const Pf_A& p = *q;')),
'gn':rr(('unsigned long x = stou_A(ac, &ep, gi(ac, f, l, io.flags(), io.getloc()), &er);','int g = gi(ac, f, l, io.flags(), io.getloc()); unsigned long x = stou_A(ac, &ep, g, &er);')),
's0':rr(('Bs<E> s(1, 0); s +=','Bs<E> s((u32)1, (E)0); s +=')),
'an':rr(('  int an = -1;\n','  int an;\n  an = -1;\n')),
'tn':rr(('s += p.fn();','{ s += p.fn(); }'),('s += p.tn();','{ s += p.tn(); }')),
'anl':rr(('    an = gl(f, l, 2, s.cstr());','    int r = gl(f, l, 2, s.cstr()); an = r;')),
'xl':rr(('unsigned long x','const unsigned long x')),
'blk':rr(('    unsigned long x','    { unsigned long x'),('an = x;\n','an = x; }\n')),
}
if __name__=='__main__':
  J=[]
  for o in itertools.permutations('ape'):
   for k in range(4):
    for n in L:
      try: J.append((wb(OT,gl=G['g1'],f=lambda t:body(o[:k],o[k:],0,0,0)(L[n](t))),''.join(o[:k])+'/'+''.join(o[k:])+n))
      except AssertionError: pass
  tg=sig(bat.target(AB)); print(len(J))
  with Pool(4) as p:
    r=sorted((sum(x!=y for x,y in zip(b.split(),tg.split())),a,b) for a,b in p.map(one,J))
  r=[x for x in r if x[2]!='ERR']
  for x in r[:14]: print(x)
