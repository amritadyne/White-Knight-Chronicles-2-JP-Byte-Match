B=open('build/try/du/a00.cpp').read()
def gen(R):
    t=B
    def rp(o,opts,k=None):
        nonlocal t
        assert o in t,o
        t=t.replace(o,R([o]+opts))
    q='    void* q = ((scene3*)g_scene)->f_0;\n    world* w = ((scene3*)g_scene)->w;\n'
    a,b=q.split('\n')[0]+'\n',q.split('\n')[1]+'\n'
    rp(q,[b+a,'    scene3* sc = (scene3*)g_scene; void* q = sc->f_0; world* w = sc->w;\n','    scene3* sc = (scene3*)g_scene; world* w = sc->w; void* q = sc->f_0;\n','    scene3& sc = *(scene3*)g_scene; void* q = sc.f_0; world* w = sc.w;\n'])
    rp('vecq d(o->x, o->y, o->z); vecq r; r.v = __builtin_altivec_vaddfp(d.v, m->pos.v); fn_00156da0(m, &r);',[
      'vecq r; vecq d(o->x, o->y, o->z); r.v = __builtin_altivec_vaddfp(d.v, m->pos.v); fn_00156da0(m, &r);',
      'vecq d(o->x, o->y, o->z); vecq r = sum(d, m->pos); fn_00156da0(m, &r);',
      'vecq r = sum(vecq(o->x, o->y, o->z), m->pos); fn_00156da0(m, &r);',
      'fn_00156da0(m, &(const vecq&)sum(vecq(o->x, o->y, o->z), m->pos));',
      'vecq d(o->x, o->y, o->z); fn_00156da0(m, &(const vecq&)sum(d, m->pos));',
      'vecq d; d.set(o->x, o->y, o->z); fn_00156da0(m, &(const vecq&)sum(d, m->pos));',
      'vecq d; d.set(o->x, o->y, o->z); vecq r = sum(d, m->pos); fn_00156da0(m, &r);',
      'move_by(m, o->x, o->y, o->z);','vecq d(o->x, o->y, o->z); move_by(m, d);','move_by(m, vecq(o->x, o->y, o->z));','move_by(m, o->at());','vecq d = o->at(); move_by(m, d);'])
    s=R(['{ vecq r; r.v = __builtin_altivec_vaddfp(a.v, b.v); return r; }','{ return vecq(__builtin_altivec_vaddfp(a.v, b.v)); }','{ simd r = __builtin_altivec_vaddfp(a.v, b.v); vecq q; q.v = r; return q; }'])
    m=R(['{ fn_00156da0(m, &(const vecq&)sum(d, m->pos)); }','{ vecq r = sum(d, m->pos); fn_00156da0(m, &r); }','{ vecq r = d; r.v = __builtin_altivec_vaddfp(r.v, m->pos.v); fn_00156da0(m, &r); }'])
    C=t.index('extern "C" int fn_004fb3f8')
    ref=R(['const vecq& ','vecq '])
    t=t[:C]+f'static inline vecq sum({ref}a, {R(["const vecq& ","vecq "])}b) {s}\nstatic inline void move_by(node_* m, {R(["const vecq& ","vecq "])}d) {m}\nstatic inline void move_by(node_* m, float x, float y, float z) {{ move_by(m, vecq(x, y, z)); }}\n'+t[C:]
    t=t.replace('vecq() {}','vecq() {} vecq(simd a) : v(a) {}',1)
    rp('set(a, b, c); }\n    void set(float a, float b, float c) { float* f = (float*)&v; f[0] = a; f[1] = b; f[2] = c; }',
      ['float* f = (float*)&v; f[0] = a; f[1] = b; f[2] = c; }\n    void set(float a, float b, float c) { float* f = (float*)&v; f[0] = a; f[1] = b; f[2] = c; }',
       'set(a, b, c); }\n    float* f() { return (float*)&v; } void set(float a, float b, float c) { f()[0] = a; f()[1] = b; f()[2] = c; }',
       'set(a, b, c); }\n    float& f(int i) { return ((float*)&v)[i]; } void set(float a, float b, float c) { f(0) = a; f(1) = b; f(2) = c; }',
       'set(a, b, c); }\n    void set(float a, float b, float c) { float* f = (float*)&v; f[2] = c; f[1] = b; f[0] = a; }',
       'set(a, b, c); }\n    void set(float a, float b, float c) { float* f = (float*)&v; f[2] = c; f[0] = a; f[1] = b; }',
       'set(a, b, c); }\n    void set(const float& a, const float& b, const float& c) { float* f = (float*)&v; f[0] = a; f[1] = b; f[2] = c; }',
       'set(a, b, c); }\n    void set(float a, float b, float c) { float* f = (float*)&v; *f++ = a; *f++ = b; *f = c; }'])
    i=t.index('struct offset_info'); t=t[:i]+'struct vecq;\n'+t[i:]; i=t.index('struct offset_info');
    j=t.index('};',i); t=t[:j]+' vecq at() const; '+t[j:]; C=t.index('extern "C" int fn_004fb3f8'); t=t[:C]+'inline vecq offset_info::at() const { return vecq(x, y, z); }\n'+t[C:]
    pad=R([0]*6+list(range(1,480)))
    if pad: t=t.replace('#include "wkc2.h"\n','#include "wkc2.h"\n'+''.join(f'struct h_{i};' for i in range(pad))+'\n',1)
    return t
