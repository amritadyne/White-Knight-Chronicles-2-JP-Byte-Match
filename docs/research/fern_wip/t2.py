import t1; from t1 import *
o=dict(F['00b19ab0']); F.clear()
def add(k,t): F.setdefault('00b19ab0',[]).append((k,t))
for v in ('0301','0300','0201'):
  b=o[v].replace('struct B0 : stub_C { Bf b; B0() {} virtual ~B0(); };','struct B0 : stub_C { B0() {} virtual ~B0(); };').replace('struct Ob : B0 { ','struct Ob : B0 { Bf b; ')
  for e,(x,y) in enumerate((('virtual int kd();','virtual int kd();'),('virtual int kd();','virtual Ek kd();'))):
    t=b.replace('struct Rd {','enum Ek { E0, E99 = 99 };\nstruct Rd {').replace(x,y)
    if e: assert 'Ek kd' in t, re.findall(r'virtual [^;]*kd[^;]*;',b)
    add(v+str(e),t)
    if v[3]=='1':
      add(v+str(e)+'x',t.replace('Rx* w = fn_00b172ac(t, r); if (w) fn_00c6ed08(&o->a40, Op(w));','Rx* w = fn_00b172ac(t, r); if (w) { Op q(w); fn_00c6ed08(&o->a40, q); }'))
      add(v+str(e)+'y',t.replace('Rx* w = fn_00b172ac(t, r); if (w) fn_00c6ed08(&o->a40, Op(w));','Op w; if (w.p = fn_00b172ac(t, r)) { fn_00b2df78(w.p); fn_00c6ed08(&o->a40, w); }'))
      add(v+str(e)+'z',t.replace('Rx* w = fn_00b172ac(t, r); if (w) fn_00c6ed08(&o->a40, Op(w));','if (Rx* w = fn_00b172ac(t, r)) fn_00c6ed08(&o->a40, w);'))
if __name__=='__main__': main()
