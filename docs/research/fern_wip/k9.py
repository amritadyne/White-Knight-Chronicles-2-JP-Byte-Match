import k8; from k8 import *
import re
o=dict(F); F.clear()
s=dict(o['00b645f8'])['1a']
asn='t->m.a = v0; t->m.b = v1; t->m.c = v2; t->m.d = v3;'
print(asn in s)
for q in itertools.permutations('abcd'):
    z=' '.join('t->m.%s = v%d;'%(c,'abcd'.index(c)) for c in q)
    t=s.replace(asn,z)
    F.setdefault('00b645f8',[]).append((''.join(q),t))
t0=s.replace(asn,'t->m.d = v3; t->m.c = v2; t->m.a = v0; t->m.b = v1;')
for i,(a,b) in enumerate((('Op(o.p)','Op(r)'),('Rx* r = o.p; const char* s0 = r->s;','const char* s0 = ((Rx*)*(int*)&o)->s;'),('Rx* r = o.p; const char* s0 = r->s;','const char* s0 = nmo(*o.p);'),('Rx* r = o.p; const char* s0 = r->s;','const char* s0 = o->s;'),('const Op& o) {','const Op& oo) { const Op& o = oo;'))):
    t=t0.replace(a,b).replace('T* f(void* s','static inline const char* nmo(const Rx& r) { return r.s; }\nT* f(void* s')
    if i==3: t=t.replace('struct Op {','struct Op { Rx* operator->() const { return p; }',1)
    F['00b645f8'].append((str(i),t))
    F['00b645f8'].append((str(i)+'q',t.replace('Op(o.p)','Op(o)')))
if __name__=='__main__': main()
