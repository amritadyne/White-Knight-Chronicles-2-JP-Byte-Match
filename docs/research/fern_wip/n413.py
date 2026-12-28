import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w41.cpp').read(); x='_00bafa54'; J=[(b,'base')]
P0='if (f != 0) { Sb@<E>::init(&f->buf, &f->next, &f->rend, &f->buf, &f->next, &f->wend, &f->a, &f->b); }'.replace('@',x); assert P0 in b
A='&f->buf, &f->next, &f->rend, &f->buf, &f->next, &f->wend, &f->a, &f->b'
def p(n,s): J.append((b.replace(P0,s.replace('@',x)),n))
p('two','if (f != 0) { this->sa = &f->a; Sb@<E>::init(%s); }'%A)
p('twob','if (f != 0) { Sb@<E>::init(%s); this->sa = &f->a; }'%A)
p('twoab','if (f != 0) { Sb@<E>::init(%s); this->sa = &f->a; this->sb = &f->b; }'%A)
p('fi','if (f != 0) { fi = f; Sb@<E>::init(%s); }'%A)
p('sz','if (f != 0 && sizeof(E) == 1) { Sb@<E>::init(%s); }'%A)
p('locals','if (f != 0) { E** pb = &f->buf; E** pn = &f->next; E** pr = &f->rend; E** pw = &f->wend; Sb@<E>::init(pb, pn, pr, pb, pn, pw, &f->a, &f->b); }')
p('cst','if (f != 0) { Sb@<E>::init((E**)&f->buf, (E**)&f->next, (E**)&f->rend, (E**)&f->buf, (E**)&f->next, (E**)&f->wend, (u64*)&f->a, (u64*)&f->b); }')
p('els','if (f == 0) ; else { Sb@<E>::init(%s); }'%A)
def v(n,*ab):
  t=b
  for u,w in ab:
    u=u.replace('@',x); w=w.replace('@',x)
    if u not in t: print('no',n,u); return
    t=t.replace(u,w)
  J.append((t,n))
D='void ini(Fi@* f, int w) {'; 
v('static1',('static Mb@ sti; cl = w == 1; wr = false;','cl = w == 1; wr = false; static Mb@ sti;'))
v('i8ord',('igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sa = g; sb = h;','igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sb = h; sa = g;'))
v('mbctor',('struct Mb@ { u32 w; u16 a, b; };','struct Mb@ { u32 w; u16 a, b; Mb@() {} };'))
v('mbctor0',('struct Mb@ { u32 w; u16 a, b; };','struct Mb@ { u32 w; u16 a, b; Mb@() : w(0), a(0), b(0) {} };'))
v('fifld',('cvt = 0; }','cvt = 0; } void sf(Fi@* f) { fi = f; }'),('fi = f; st','sf(f); st'))
v('extra',('explicit Fb@(Fi@* f) : Sb@<E>() { ini(f, 0); }','explicit Fb@(Fi@* f) : Sb@<E>(), cvt(0) { ini(f, 0); }'))
v('filt',('void* cvt; E mc; bool wr; Mb@ st; bool cl; Fi@* fi;','void* cvt; E mc; bool wr; Mb@ st; bool cl; Fi@* fi; void close0() { cvt = 0; }'),('fi = f; st = sti; cvt = 0;','fi = f; st = sti; close0();'))
v('initc',('fi = f; st = sti; cvt = 0;','fi = f; st = sti; cvt = 0; if (sizeof(E) != 1) wr = false;'))
R=run('00baf4d4','_ZN10W_00bafa54C2Ev',J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in R])
