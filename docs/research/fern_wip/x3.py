import x2; from x2 import *
z={k:v for k,v in F['00b18790']}; F.clear()
for n in ('iaw0','ibw0','iaw1','paw0'):
  t=z[n].replace('extern "C" void fn_00b147d4(void*, Rd*, Ar<Op>*);\n',nt('void','fn_00b147d4','void*, Rd*, Ar<Op>*')).replace('{ float v; if','{ if').replace('u16 k, x, b;','u16 k, x, b; float v;'); assert 'static' in t
  A_('00b18790',n,t)
  A_('00b18790',n+'r',t.replace('fn_00b147d4(t, r, &o->a80)','fn_00b147d4(t, r, u)').replace('fn_00b147d4(t, r, &o->a92)','fn_00b147d4(t, r, w)').replace('r->en();','Ar<Op>* u = &o->a80; Ar<Op>* w = &o->a92; r->en();'))
  A_('00b18790',n+'z',t.replace('o->f64 = v','o->s64(v)').replace('float f64;','float f64; void s64(float v) { f64 = v; }').replace('struct Oo {','struct Oo {'))
  A_('00b18790',n+'y',t.replace('o->f64 = v','((float*)o)[16] = v'))
  A_('00b18790',n+'x',t.replace('if (fn_00ae5020(r, &v, 1, x, b)) o->f64 = v;','if (fn_00ae5020(r, &v, 1, x, b)) { o->f64 = v; }').replace('for (u32 i = 0; i < b; i++)','for (u16 i = 0; i < b; i++)'))
if __name__=='__main__': main()
