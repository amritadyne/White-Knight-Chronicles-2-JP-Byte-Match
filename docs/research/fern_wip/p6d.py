import p6c; from p6c import *
P8=dict(C); C.clear()
s=P8['00d80ef0'][0][1].replace('struct Sh { int z[4]; Ct c; Ct* gc() { return &c; } };','struct S1 { virtual void w0(); int z[3]; };\nstruct Sh : S1, Ct { };').replace('t->gc()->','t->')
V='struct Aabb { vf a, b; };'
assert 'struct Sh : S1' in s
C['00d80ef0']=[('a',s),('b',s.replace('o->a = vec_min(o->a, u.a); o->b = vec_max(o->b, u.b);','vf a = vec_min(o->a, u.a); vf b = vec_max(o->b, u.b); o->a = a; o->b = b;')),('c',s.replace('o->a = vec_min(o->a, u.a); o->b = vec_max(o->b, u.b);','o->inc(u);').replace(V,'struct Aabb { vf a, b; void inc(const Aabb& o) { a = vec_min(a, o.a); b = vec_max(b, o.b); } };'))]
for l,t in list(C['00d80ef0']): C['00d80ef0'].append((l+'q',t.replace('o->a = vec_splat(p.v, 0); o->b = vec_splat(q_.v, 0);','vf a = vec_splat(p.v, 0), b = vec_splat(q_.v, 0); o->a = a; o->b = b;')))
s=P8['00ddbfe8'][0][1].replace('struct Bs { int z[4]; Ct ct; Ct* gc() { return &ct; } };','struct S1 { virtual void w0(); int z[3]; };\nstruct Bs : S1, Ct { };').replace('t->c->gc()->','t->c->').replace('t->c->gc()','(Ct*)t->c').replace('Ct v; int y[4]','int v[5]')
s=s.replace('const void*, const void*, u32','const S1*, const Ct*, u32').replace('(Ct*)t->c','(Ct*)t->c')
C['00ddbfe8']=[('a',s),('b',s.replace('d.s = s; d.k = i; d.t = c->t; d.p = c;','d.s = s; d.t = c->t; d.k = i; d.p = c;')),('g',s.replace('(Ct*)t->c, t->k','(Ct*)((char*)t->c + 16), t->k'))]
C['00ddbfe8']+=[(l+'u',t.replace('int i = 0','u32 i = 0').replace('i < t->n','(int)i < t->n')) for l,t in C['00ddbfe8']]+[(l+'k',t.replace('(Sp*)t->c->get(t->k[i], bf)','(Sp*)t->c->get(t->gk(i), bf)').replace('u32* k; int n; };','u32* k; int n; u32 gk(int i) const { return k[i]; } };')) for l,t in C['00ddbfe8']]
s=P8['00e0aa88'][0][1]
C['00e0aa88']=[('m',s.replace('extern "C" u32 fn_00e0aa88(W_* w, float f) {','u32 W_::x(float f) { W_* w = this;').replace('int lk; };','int lk; u32 x(float); };').replace('.fn_00e0aa88','._ZN2W_1xEf')),
('n',s.replace('extern "C" u32 fn_00e0aa88(W_* w, float f) {','u32 W_::x(float f) {').replace('int lk; };','int lk; u32 x(float); };').replace('.fn_00e0aa88','._ZN2W_1xEf').replace('fn_00c924ac(w)','fn_00c924ac(this)').replace('go(w);','go(this);').replace('w->','')),
('r',s.replace('i->go(w);','{ W_& q = *w; i->go(&q); }')),('c',s.replace('go(W_*)','go(W_&)').replace('i->go(w)','i->go(*w)')),('v',s.replace('go(W_*)','go(void*)'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,3,80)
    except Exception as e: print(a,'EXC',str(e)[:200])
