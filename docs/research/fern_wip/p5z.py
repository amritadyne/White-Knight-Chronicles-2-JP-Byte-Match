import p5y; from p5y import *
PY=dict(C); C.clear()
s=PY['00d522b0'][0][1]
s=s.replace('int fn_00d522b0(T* t, Sv* s, Cf* c) { if (s->st == 16) { *t->c = *c; return fn_00d45638(t->c, s->d, s->n, 0, 0); }','int fn_00d522b0(T* t, Sv* s, Cf* c) { if (s->st == 16) return bl(t, s->d, s->n, c);').replace('*t->c = *c; return fn_00d45638(t->c, q, v.n, 0, 0); }','return bl(t, q, v.n, c); }').replace('extern "C" int fn_00d522b0','static inline int bl(T* t, const void* p, int n, const Cf* c) { *t->c = *c; return fn_00d45638(t->c, p, n, 0, 0); }\nextern "C" int fn_00d522b0')
C['00d522b0']=[('a',s),('b',s.replace('vf* q = v.n ? v.d : 0;','').replace('bl(t, q,','bl(t, v.b(),'))]
t=s.replace('00d522b0','00d512d0').replace('T* t, Sv* s, Cf* c','T2* t, Sv* s, const vf* u, Cf* c').replace('n, c)','n, u, c)').replace('bl(T* t, const void* p, int n, const Cf* c) { *t->c = *c; return fn_00d45638(t->c, p, n, 0, 0)','bl(T2* t, const void* p, int n, const vf* u, const Cf* c) { *(Cf*)t->c = *c; t->c->t = *u; return fn_00d45638(t->c, p, n, 1, 0)')
C['00d512d0']=[('a',t),('b',t.replace('vf* q = v.n ? v.d : 0;','').replace('bl(t, q,','bl(t, v.b(),'))]
s=PY['00dd0268'][0][1]
s=s.replace(vt(6,'In* mk(const Cd*, const Cd*, void*)'),vt(12,'void mk(const Cd*, const Cd*, void*)'))
A='{ i1 = ((Fi*)x->s)->mk(x->rt(), y->rt(), c); }'; B='{ i2 = ((Fi*)y->s)->mk(y->rt(), x->rt(), c); }'
assert A in s
s=s.replace('AG(const','inline AG(const')
C['00dd0268']=[('a',s.replace(A,'{ Fi* f = (Fi*)x->s; f->mk(x->rt(), y->rt(), c); i1 = f; }').replace(B,'{ Fi* f = (Fi*)y->s; f->mk(y->rt(), x->rt(), c); i2 = f; }')),('b',s.replace(A,'i1 = gm(x, y, c);').replace(B,'i2 = gm(y, x, c);').replace('struct B0 {','static inline Fi* gm(const Cd* x, const Cd* y, void* c) { Fi* f = (Fi*)x->s; f->mk(x->rt(), y->rt(), c); return f; }\nstruct B0 {'))]
# e0aa88 physics step
F('00e0aa88',hp+'struct R1 { u8 b; };\nstruct Mm { virtual R1 ck(void*); };\nstruct W_;\nstruct Sol { '+vt(4,'int st(float)')+' };\nstruct It { '+vt(4,'void go(W_*)')+' void* sz; };\n','int @(W_* w, float f)','return 0;')
C['00e0aa88']=[]
H=C  # helper
F('00d80ef0',hp+VV+'struct Aabb { vf a, b; };\nstruct Bf { char z[256]; };\nstruct Sp { '+vt(8,'void ab(const void*, float, Aabb&)')+' };\nstruct Ct { '+vt(3,'int fst(); virtual int nxt(int)')+' virtual void x5(); virtual Sp* get(int, char*); };\nstruct Sh { int z[4]; Ct c; };\n','void @(Sh* t, const void* q, float f, Aabb* o)',*[
 'HK_TIMER(*hkMonitorStream__m_instance, "TtX", 12); o->a = %s; o->b = %s; Ct* c = &t->c; for (int k = c->fst(); k != -1; k = c->nxt(k)) { char bf[272] __attribute__((aligned(16))); Aabb u; c->get(k, bf)->ab(q, f, u); o->a = vec_min(o->a, u.a); o->b = vec_max(o->b, u.b); } HK_TIMER(*hkMonitorStream__m_instance, "Et", 12);'%x for x in (('((vf){3.40282e+38f,3.40282e+38f,3.40282e+38f,3.40282e+38f})','((vf){-3.40282e+38f,-3.40282e+38f,-3.40282e+38f,-3.40282e+38f})'),('spl(3.40282e+38f)','spl(-3.40282e+38f)'))])
C['00d80ef0']=[(l,t.replace('extern "C" void fn_00d80ef0','static inline vf spl(float x) { union { float f[4]; vf v; } u; u.f[0] = x; return vec_splat(u.v, 0); }\nextern "C" void fn_00d80ef0')) for l,t in C['00d80ef0']]
F('00ddbfe8',hp+'struct Cdb { void* s; int k; void* t; const Cdb* p; };\nstruct Bl { u8 b; operator int() const { return b; } };\nstruct Fl { virtual Bl ok(const Cdb*, const void*, const void*, int); };\nstruct Sp { '+vt(10,'void go(const Cdb*, const Cdb*, void*)')+' };\nstruct Ct { '+vt(6,'void* get(int, char*)')+' };\nstruct Sh { int z[4]; Ct v; int y[3]; Ct* c; int* k; int n; };\n'.replace('Ct v; int y[3]; Ct* c;','int y[4]; char* c;')+'struct Bd { int z[9]; Fl* f; };\n','void @(Sh* t, const Cdb* b, const Cdb* c, void* o)',*[
 'HK_TIMER(*hkMonitorStream__m_instance, "TtX", 12); for (int i = 0; i < t->n; i++) { Fl* f = ((Bd*)b)->f; if (f == 0 || f->ok(b, t->c, t->c + 16, t->k[i])) { char bf[256] __attribute__((aligned(16))); Cdb d; Sp* s = (Sp*)((Ct*)(t->c + 16))->get(t->k[i], bf); d.s = s; d.k = i; d.t = c->t; d.p = c; s->go(b, &d, o); } } HK_TIMER(*hkMonitorStream__m_instance, "Et", 12);'])
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,90)
    except Exception as e: print(a,'EXC',str(e)[:200])
