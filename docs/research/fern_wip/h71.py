from h69 import *
T={}
A='struct E { int a, b; };\nstruct F3 { float x, y, z; };\nstruct R { vf4 m; inline void set(float a, float b, float c) { float* p = (float*)this; p[0] = a; p[1] = b; p[2] = c; } };\nextern "C" { static float __attribute__((noinline)) stub_00041b94(const E& p0) { float r; __asm__ volatile ("" : "=r"(r) : "r"(&p0)); return r; } }\nstatic inline void w1(R& r, float w) { r.m = vm_set_w(r.m, vsplat(w)); }\nstatic inline vf4 e3(const E* e) { R r; ((float*)&r)[0] = stub_00041b94(e[0]); return r.m; }\n'
for i,b in enumerate(['float* f = (float*)&o; f[0] = stub_00041b94(e[0]); f[1] = stub_00041b94(e[1]); f[2] = stub_00041b94(e[2]); w1(o, 1.0f);',
 'F3& f = *(F3*)&o; f.x = stub_00041b94(e[0]); f.y = stub_00041b94(e[1]); f.z = stub_00041b94(e[2]); w1(o, 1.0f);',
 'float* f = (float*)&o.m; for (int i = 0; i < 3; i++) f[i] = stub_00041b94(e[i]); w1(o, 1.0f);',
 'float* f = (float*)&o.m; for (int i = 0; i < 3; i++) f[i] = stub_00041b94(*e++); w1(o, 1.0f);',
 'float* f = (float*)&o; f[0] = stub_00041b94(*e++); f[1] = stub_00041b94(*e++); f[2] = stub_00041b94(*e); w1(o, 1.0f);',
 'float* f = (float*)&o; f[0] = stub_00041b94(*e); e++; f[1] = stub_00041b94(*e); e++; f[2] = stub_00041b94(*e); w1(o, 1.0f);']):
  for sn,sg in {'r':'void F(R& o, const E* e)','R':'R& F(R& o, const E* e)','v':'R F(const E* e)','p':'void F(R* q, const E* e)'}.items():
    x=b
    if sn=='R': x+=' return o;'
    if sn=='v': x='R o; '+x+' return o;'
    if sn=='p': x=x.replace('&o.m','&q->m').replace('*(F3*)&o','*(F3*)q').replace('(float*)&o','(float*)q').replace('w1(o,','w1(*q,')
    T[f'{sn}{i}']=H+'}\n'+A+'extern "C" {\n'+sg.replace('F(','fn_00043114(')+' { '+x+' }\n}\n'
sv(0x43114,T)
