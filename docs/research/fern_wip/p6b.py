import p6a; from p6a import *
P6=dict(C); C.clear()
s=P6['00d80ef0'][3][1].replace('bf[272]','bf[256]')
s0=P6['00d80ef0'][1][1].replace('bf[272]','bf[256]')
C['00d80ef0']=[('a',s),('b',s0),('c',s.replace('o->a = vec_splat(p.v, 0); o->b = vec_splat(q_.v, 0);','vf a = vec_splat(p.v, 0), b = vec_splat(q_.v, 0); o->a = a; o->b = b;')),
 ('d',s0.replace('vf m = spl(3.40282e+38f), n = spl(-3.40282e+38f); o->a = m; o->b = n;','o->se();').replace('struct Aabb { vf a, b; };','static inline vf spl(const float& x) { union { float f[4]; vf v; } u; u.f[0] = x; return vec_splat(u.v, 0); }\nstruct Aabb { vf a, b; void se() { a = spl(3.40282e+38f); b = spl(-3.40282e+38f); } };').replace('static inline vf spl(float x) { union { float f[4]; vf v; } u; u.f[0] = x; return vec_splat(u.v, 0); }\nextern','extern'))]
C['00d80ef0']+=[(l+'2',t.replace('Aabb u; t->c.get(k, bf)->ab(q, f, u);','Aabb u; Sp* s = t->c.get(k, bf); s->ab(q, f, u);')) for l,t in C['00d80ef0'][:2]]
s=P6['00ddbfe8'][0][1].replace('struct Sh { int z[4]; Ct v;','struct Bs { int z[4]; Ct ct; };\nstruct Sh { int z[4]; Ct v;').replace('char* c;','Bs* c;').replace('t->c + 16, t->k[i])','&t->c->ct, t->k[i])').replace('(Sp*)((Ct*)(t->c + 16))->get','(Sp*)t->c->ct.get')
C['00ddbfe8']=[('a',s),('b',s.replace('d.s = s; d.k = i; d.t = c->t; d.p = c;','d.s = s; d.t = c->t; d.k = i; d.p = c;')),('c',s.replace('Fl* f = ((Bd*)b)->f; if (f == 0 || f->ok(b, t->c, &t->c->ct, t->k[i]))','if (ok(((Bd*)b)->f, b, t->c, t->k[i]))').replace('extern "C" void fn_00ddb','static inline bool ok(Fl* f, const Cdb* b, Bs* c, u32 k) { return !f || f->ok(b, c, &c->ct, k); }\nextern "C" void fn_00ddb')),
 ('e',s.replace('Fl* f = ((Bd*)b)->f; if (f == 0 ||','if (((Bd*)b)->f == 0 ||').replace('f->ok(','((Bd*)b)->f->ok(')),
 ('f',s.replace('HK_TIMER(*hkMonitorStream__m_instance, "TtX", 12);','HK_TIMER(*hkMonitorStream__m_instance, "TtX", 12); const Cdb* c2 = c;').replace('d.t = c->t','d.t = c2->t'))]
s=P6['00e0aa88'][0][1].replace('It* it; int d;','struct Iw* it; int d;').replace('struct Mt {','struct Iw : It { int a; void* k; };\nstruct Mt {').replace('It* i = w->it','Iw* i = w->it')
C['00e0aa88']=[('a',s)]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,90)
    except Exception as e: print(a,'EXC',str(e)[:200])
