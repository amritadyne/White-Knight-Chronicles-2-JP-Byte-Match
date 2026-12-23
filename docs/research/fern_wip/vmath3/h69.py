from h33 import *
V='''struct V4 { vf4 m; inline V4() {} inline V4(vf4 v) : m(v) {} inline V4(const V4& o) { m = o.m; } inline V4& operator=(const V4& o) { m = o.m; return *this; } inline V4 operator-(const V4& o) const { return V4(vec_sub(m, o.m)); } inline V4 operator+(const V4& o) const { return V4(vec_add(m, o.m)); } inline V4& operator+=(const V4& o) { *this = *this + o; return *this; }
inline vf4 y() const { return vec_splat(m, 1); } inline V4& y(vf4 w) { m = vm_set_y(m, w); return *this; } inline V4& y(float w) { m = vm_set_y(m, vsplat(w)); return *this; } };
struct FV { vf4 m; inline FV(vf4 v) : m(v) {} inline FV(float f) { m = vsplat(f); } inline FV operator+(FV o) const { return FV(vec_add(m, o.m)); } };
'''
def sv(a,T,n=5):
    go(a,T,n); R=sorted(E3(a,T)); open(f'build/try/ke/{a:08x}.cpp','w').write(T[R[0][1]])
if __name__=='__main__':
  T={}
  A='struct A { V4* p; int n; };\nstatic inline void z4(V4& v) { v.m = VF4(0.0f); }\nstatic inline void add4(V4& v, const V4& o) { v.m = vec_add(v.m, o.m); }\nstatic inline void mul4(V4& v, float f) { v.m = vec_madd(v.m, hk_splat(f), VF4(0.0f)); }\nstatic inline void mulv(V4& v, vf4 f) { v.m = vec_madd(v.m, vec_splat(f, 0), VF4(0.0f)); }\n'
  for sn,(sg,v,r) in {'v':('V4 F(const A& a)','V4 r;','return r;'),'o':('V4& F(V4& r, const A& a)','','return r;'),'p':('V4* F(V4* o, const A& a)','V4& r = *o;','return o;')}.items():
    for i,z in enumerate(['r.m = VF4(0.0f);','z4(r);']):
      for j,l in enumerate(['for (int i = 0; i < a.n; i++) add4(r, a.p[i]);','for (int i = 0; i < a.n; i++) r += a.p[i];','for (int i = 0; i < a.n; i++) r.m = vec_add(r.m, (&a.p[i])->m);']):
        for k,m in enumerate(['mul4(r, 1.0f / (float)a.n);','mul4(r, 1.0f / a.n);','float f = 1.0f / (float)a.n; mul4(r, f);','mulv(r, hk_float(1.0f / (float)a.n));']):
          T[f'{sn}{i}{j}{k}']=H+'}\n'+V+A+'extern "C" {\n'+sg.replace('F(','fn_00f5ccd8(')+f' {{ {v} {z} {l} {m} {r} }}\n}}\n'
  sv(0xf5ccd8,T)
  T={}
  A='struct U { char p[208]; V4 pos; char q[108]; float h; };\nextern "C" { static U* __attribute__((noinline)) stub_0052f954(void* p0) { U* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }\n'
  for i,b in enumerate(['V4 r = stub_0052f954(a)->pos; r.y(vec_add(r.y(), vsplat(stub_0052f954(a)->h))); return r;','V4 r = stub_0052f954(a)->pos; r.y((FV(r.y()) + FV(stub_0052f954(a)->h)).m); return r;','V4 r(stub_0052f954(a)->pos); float h = stub_0052f954(a)->h; r.y(vec_add(r.y(), vsplat(h))); return r;','V4 r = stub_0052f954(a)->pos; U* u = stub_0052f954(a); r.m = vm_set_y(r.m, vec_add(vec_splat(r.m, 1), vsplat(u->h))); return r;','vf4 r = stub_0052f954(a)->pos.m; r = vm_set_y(r, vec_add(vec_splat(r, 1), vsplat(stub_0052f954(a)->h))); return V4(r);']):
    T[str(i)]=H+'}\n'+V+A+'extern "C" {\nV4 fn_00530d54(void* a) { '+b+' }\n}\n'
  sv(0x530d54,T)
