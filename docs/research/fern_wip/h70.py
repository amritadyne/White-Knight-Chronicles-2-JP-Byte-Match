from h69 import *
T={}
A='struct U { char p[208]; V4 pos; char q[108]; float h; };\nstruct R { vf4 m; };\nstruct RC { vf4 m; inline RC() {} inline RC(vf4 v) { m = v; } inline RC(const RC& o) { m = o.m; } };\nextern "C" { static U* __attribute__((noinline)) stub_0052f954(void* p0) { U* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }\n'
for i,b in enumerate(['R o; vf4 r = stub_0052f954(a)->pos.m; r = vm_set_y(r, vec_add(vec_splat(r, 1), vsplat(stub_0052f954(a)->h))); o.m = r; return o;','R o; V4 r = stub_0052f954(a)->pos; r.y(vec_add(r.y(), vsplat(stub_0052f954(a)->h))); o.m = r.m; return o;','R o; o.m = stub_0052f954(a)->pos.m; vf4 r = o.m; r = vm_set_y(r, vec_add(vec_splat(r, 1), vsplat(stub_0052f954(a)->h))); o.m = r; return o;']):
    for r in 'R','RC': T[str(i)+r]=H+'}\n'+V+A+'extern "C" {\n'+r+' fn_00530d54(void* a) { '+b.replace('R o',r+' o')+' }\n}\n'
sv(0x530d54,T)
T={}
A='struct R { vf4 m; };\nstruct A { R* p; int n; };\nstatic inline void z4(R& v) { v.m = VF4(0.0f); }\nstatic inline void add4(R& v, const R& o) { v.m = vec_add(v.m, o.m); }\nstatic inline void mul4(R& v, float f) { v.m = vec_madd(v.m, hk_splat(f), VF4(0.0f)); }\nstatic inline void mul5(R& v, float f) { vf4 s = hk_splat(f); v.m = vec_madd(v.m, s, VF4(0.0f)); }\n'
for i,l in enumerate(['int n = a.n; R* p = a.p; for (int i = 0; i < n; i++) add4(r, p[i]);','int n = a.n; if (n > 0) { R* p = a.p; for (int i = 0; i < n; i++) add4(r, p[i]); }','int n = a.n; for (int i = 0; i < n; i++) add4(r, a.p[i]);','int n = a.n; vf4 s = r.m; if (n > 0) { R* p = a.p; int i = 0; do { s = vec_add(s, p->m); p++; } while (++i < n); r.m = s; }','int n = a.n; vf4 s = r.m; if (n > 0) { R* p = a.p; for (int i = 0; i < n; i++) s = vec_add(s, p[i].m); r.m = s; }','int n = a.n; if (n > 0) { vf4 s = VF4(0.0f); R* p = a.p; for (int i = 0; i < n; i++) s = vec_add(s, p[i].m); r.m = s; }']):
  for k,m in enumerate(['mul4(r, 1.0f / (float)n);','mul5(r, 1.0f / (float)n);']):
    for z in ('r.m = VF4(0.0f);','z4(r);'):
      T[f'{i}{k}{z[0]}']=H+'}\n'+A+'extern "C" {\nR fn_00f5ccd8(const A& a) { R r; '+z+' '+l+' '+m+' return r; }\n}\n'
sv(0xf5ccd8,T)
