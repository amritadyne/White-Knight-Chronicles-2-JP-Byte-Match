import q8; from q8 import *
o={k:dict(v) for k,v in F.items()}; F.clear()
for x in ('00b1a2b0','00b19e2c'):
  s=o[x]['10b']
  V={'0':'Bf* w = &o->b; w->asg(nm.p);','1':'Bf& w = o->b; w.asg(nm.p);','2':'Bf* w = (Bf*)((u32)o + 8); w->asg(nm.p);','3':'o->sn(nm.p);','4':'as2(o->b, nm.p);','5':'as3(&o->b, nm.p);','6':'const char* z = nm.p; o->b.asg(z);','7':'o->b = nm;','8':'const char* z = nm.p; if (z) { u32 l = fn_00bc8710(z) + 1; char* q = (char*)fn_00b2e4dc(l, 8); if (q) { Bf* w = &o->b; fn_00bc87a0(q, z); w->set(q, l); } }','9':'const char* z = nm.p; if (z) { u32 l = fn_00bc8710(z) + 1; char* q = (char*)fn_00b2e4dc(l, 8); if (q) { Bf* w = (Bf*)((u32)o + 8); fn_00bc87a0(q, z); w->set(q, l); } }'}
  for k,v in V.items():
    t=s.replace('o->b.asg(nm.p);',v).replace('struct Hs { int x, y; Bf b; };','static inline void as2(Bf& b, const char* s) { b.asg(s); }\nstatic inline void as3(Bf* b, const char* s) { if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); b->set(q, m); } } }\nstruct Hs { int x, y; Bf b; void sn(const char* s) { b.asg(s); } };')
    if k=='7': t=t.replace('struct Bf { ','struct Bf { Bf& operator=(const Bf& o) { asg(o.p); return *this; } ',1)
    F.setdefault(x,[]).append((k,t))
    F[x].append((k+'c',t.replace('char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); }','Bf* w = this; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); w->set(q, m); }')))
    F[x].append((k+'d',t.replace('fn_00bc87a0(q, s); set(q, m); }','char* c = q; fn_00bc87a0(c, s); set(q, m); }')))
x='00b1c454'; s=o[x]['0']
for i,(a,b) in enumerate((('',''),('if (p && (p->a || p->b))','if (p && ok(p))'),('u32 a; int b_, c_; u32 b;','void* a; int b_, c_; void* b;'),('Op((Rx*)p)','Op(*(Rx* const*)&p)'),('if (p && (p->a || p->b)) fn','if (!p) break; if (!p->a && !p->b) break; fn'),('Px* p = fn_00b16bcc(t, r, 1);','Rx* p_ = (Rx*)fn_00b16bcc(t, r, 1); Px* p = (Px*)p_;'))):
  for j,(c,d) in enumerate((('',''),('o->b.asg(r->st());','const char* z = r->st(); o->b.asg(z);'),('fn_00bc87a0(q, s); set(q, m); }','char* c = q; fn_00bc87a0(q, s); set(c, m); }'),('u32 m = fn_00bc8710(s) + 1; char* q','int m = fn_00bc8710(s) + 1; char* q'))):
    t=s.replace(a,b).replace(c,d) if a else s.replace(c,d) if c else s
    t=t.replace('Mm { char x[24]; Ar<Op> a; };','Mm { char x[24]; Ar<Op> a; };\nstatic inline bool ok(Px* p) { return p->a || p->b; }')
    F.setdefault(x,[]).append(('%d%d'%(i,j),t))
if __name__=='__main__': main()
