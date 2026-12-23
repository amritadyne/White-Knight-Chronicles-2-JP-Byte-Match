import p6b; from p6b import *
P7=dict(C); C.clear()
s=P7['00d80ef0'][0][1].replace('Ct c; };','Ct c; Ct* gc() { return &c; } };').replace('t->c.','t->gc()->').replace('int fst(); virtual int nxt(int)','u32 fst(); virtual u32 nxt(u32)').replace('get(int,','get(u32,').replace('int k = ','u32 k = ').replace('k != -1','k != 0xffffffff')
sz='struct Aabb { vf a, b; };'
C['00d80ef0']=[('a',s),('b',s.replace(sz,'struct Aabb { vf a, b; void inc(const Aabb& o) { a = vec_min(a, o.a); b = vec_max(b, o.b); } };').replace('o->a = vec_min(o->a, u.a); o->b = vec_max(o->b, u.b);','o->inc(u);')),
 ('c',s.replace('for (u32 k =','Ct* c = t->gc(); for (u32 k =').replace('k = t->gc()->nxt','k = c->nxt').replace('= t->gc()->fst','= c->fst').replace('t->gc()->get','c->get')),
 ('d',s.replace('Aabb u; t->gc()','Aabb u; Ct* c = t->gc(); c'))]
s=P7['00ddbfe8'][0][1].replace('struct Bs { int z[4]; Ct ct; };\n','').replace('struct Sh { int','struct Bs { int z[4]; Ct ct; Ct* gc() { return &ct; } };\nstruct Sh { int').replace('&t->c->ct','t->c->gc()').replace('t->c->ct.get','t->c->gc()->get')
C['00ddbfe8']=[('a',s),('b',s.replace('d.s = s; d.k = i; d.t = c->t; d.p = c;','d.s = s; d.t = c->t; d.k = i; d.p = c;')),('c',s.replace('Fl* f = ((Bd*)b)->f; if (f == 0 || f->ok(b, t->c, t->c->gc(), t->k[i]))','if (ok(((Bd*)b)->f, b, t->c, t->k[i]))').replace('extern "C" void fn_00ddb','static inline bool ok(Fl* f, const Cdb* b, Bs* c, const u32& k) { return !f || f->ok(b, c, c->gc(), k); }\nextern "C" void fn_00ddb')),
 ('d',s.replace('Cdb d; ','Cdb d(c); ').replace('d.p = c;','').replace('d.t = c->t;','').replace('const Cdb* p; };','const Cdb* p; Cdb(const Cdb* c) : t(c->t), p(c) {} };'))]
s=P7['00e0aa88'][0][1].replace('int @','u32 @').replace('int st(float)','u32 st(float)').replace('int r =','u32 r =').replace('int fn_','u32 fn_').replace('fn_00c918a4(W_*)','fn_00c918a4()').replace('fn_00c918a4(w)','fn_00c918a4()').replace('if (mm->ck(i->k).b)','if (!mm->ck(i->k).b)')
C['00e0aa88']=[('a',s),('b',s.replace('if (w->on) w->m->rs(0, 0); else w->m->p = 1;','if (!w->on) w->m->p = 1; else w->m->rs(0, 0);')),('c',s.replace('if (w->m) { if (w->on) w->m->rs(0, 0); else w->m->p = 1; } w->lk--; fn_00c918a4(); return r;','Mt* m = w->m; if (m) { if (w->on) m->rs(0, 0); else m->p = 1; } w->lk--; fn_00c918a4(); return r;'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,90)
    except Exception as e: print(a,'EXC',str(e)[:200])
