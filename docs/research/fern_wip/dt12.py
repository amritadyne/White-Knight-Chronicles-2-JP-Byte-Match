import dtt
from dt9 import *
V={
'A':('','if (p) { dec(&p->n); if (get(&p->n) != 0) {} else delete p; p = 0; }'),
'C':('bool rel() { dec(&n); return get(&n) == 0; }','if (p) { if (p->rel()) delete p; p = 0; }'),
'E':('void rel() { dec(&n); if (get(&n)) return; delete this; }','if (p) { p->rel(); p = 0; }'),
'F':('void rel() { dec(&n); if (get(&n) == 0) delete this; }','if (p) { p->rel(); p = 0; }'),
'G':('int rel() { dec(&n); return get(&n); }','if (p) { if (p->rel() == 0) delete p; p = 0; }'),
'H':('','if (p) { if (p->n.dec() == 0) delete p; p = 0; }'),
'I':('','if (p) { if (!p->n.dec()) { p->~Bk(); fn_000f3500(0, p, SZ); } p = 0; }'),
'J':('','if (!p) return; dec(&p->n); if (get(&p->n) == 0) delete p; p = 0;'),
'K':('','if (p) { dec(&p->n); if (get(&p->n) == 0) { p->~Bk(); fn_000f3500(0, p, SZ); } p = 0; }'),
'L':('','Bk* q = p; if (q) { dec(&q->n); if (get(&q->n) <= 0) delete q; p = 0; }'),
'M':('static void del(Bk* b) { delete b; }','if (p) { dec(&p->n); if (get(&p->n) == 0) Bk::del(p); p = 0; }'),
'N':('bool rel() { dec(&n); if (get(&n) == 0) return true; return false; }','if (p) { if (p->rel()) delete p; p = 0; }'),
}
def mk(k,n,sz):
    b,f=V[k]; cn='.dec()' in f
    ct='struct Cnt { volatile int v; int dec() { --v; return v; } int inc() { ++v; return v; } };\n' if cn else ''
    return ct+f'struct Bk {{ {"Cnt" if cn else "int"} n; It e[{n}]; void operator delete(void* p) {{ fn_000f3500(0, p, {sz}); }} {b} }};\nstruct Ref {{ Bk* p; void free() {{ {f} }} ~Ref() {{ free(); }} Ref& operator=(const Ref& o) {{ if (this != &o) {{ free(); p = o.p; if (p) {{ {"p->n.inc();" if cn else "inc(&p->n); get(&p->n);"} }} }} return *this; }} }};\n'.replace('SZ',str(sz))
if __name__=='__main__':
  for k in V:
    print(k,end=' '); D('0052f048',R12+mk(k,1,12)+'struct D { Ref r; ~D(); };\nD::~D() {}\n',D1)
  for k in V:
    print(k,end=' '); D('000cd308',R12+mk(k,2,20)+'struct T { char p[188]; int on; Ref r; int a, b; void set(const Ref& x, int k, int j); };\nvoid T::set(const Ref& x, int k, int j) { on = 1; r = x; a = k; b = j; }\n','._ZN1T3setERK3Refii')
