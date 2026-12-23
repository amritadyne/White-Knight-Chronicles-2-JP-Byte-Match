exec(open('/tmp/claude-0/s/551377546439/scratchpad/p24.py').read().split("if __name__")[0])
ALL=E; E={}
XC='''extern "C" {
int fn_00525adc(void* m, u32 id);
int fn_0051f090(void* m, int id, float f);
void fn_001581e4(void* q, bool on);
void fn_00158420(void* q, bool on);
void fn_00156c14(void* p, float a, float b);
void fn_00156c94(void* p, float a, float b);
float fn_00bc36f0(float a, int k);
void fn_00157308(void* q, void* v);
void fn_00513b18(void* o, float a, float b, float c);
void fn_000cd234(void* p, void* v);
const char* fn_00bc37b0(const char* s);
void fn_0015a1d8(void* q, const char* s, bool a, bool b);
}
struct fvec3 { union { struct { float x, y, z; }; float f[3]; }; fvec3() {} fvec3(float a, float b, float c) { x = a; y = b; z = c; } };
struct fvec2 { union { struct { float x, y; }; float f[2]; }; };
typedef float simd __attribute__((vector_size(16)));
struct scene2 { char pad_0[176]; void* f_b0; void* f_b4; };
'''
def put(a,*L):
    E[a]=['extern "C" {\n'+XT+'}\n'+XC+ST.replace('extern "C" ','')+x for l in L for x in l]
Fx=lambda *n:''.join(f'    float {x} = fn_0003fa18(a{"++" if i<len(n)-1 else ""});\n' for i,x in enumerate(n))
MG='    void* m = ((scene2*)g_scene)->f_b0;\n'
for a in('004f4cac','004f9a20'):
    E[a]=[f'''extern "C" int F(script_value* v) {{
    script_value* a = v + 1;
    fn_0003faac(v);
    const char* s = fn_0003faac(a++);
    fn_0003faac(a++);
    fn_0003fa18(a++);
    fn_0003faac(a);
    g_resources->a.{g}(hash(s));
    return {r};
}}''' for r in (0,1) for g in ('get','lookup')]
LT='struct light { char pad_0[64]; float f_40; char pad_44[40]; fvec3 f_6c; char pad_78[192]; u32 f_138; int f_13c; };\n'
put('004fc4b8',*[F1('',(AV,'    float f = fn_0003fa18(a);\n'),'d','''    light* l = (light*)o;
    if (l != 0) {
        void* m = ((scene2*)g_scene)->f_b0;
        if (m != 0) {
            struct lamp { char pad_0[28]; float f_1c; };
            lamp* t = (lamp*)fn_00525adc(m, l->f_138);
            t->f_1c = f;
            l->f_40 = f;
            if (l->f_13c != -1) {
                void* h = ((scene2*)g_scene)->f_b4;
                '''+x+'''
            }
        }
    }
'''+R1,LT) for x in ('if (h == 0) return 0;\n                fn_0051f090(h, l->f_13c, f);','if (h != 0) { fn_0051f090(h, l->f_13c, f); return 1; }\n                return 0;')])
for a,f,i,j in (('004f6bfc','001581e4',1,0),('004f7964','00158420',0,1)):
    put(a,*[F1('',(AV,K),'a','''    void* p = as_actor(o);
    if (p == 0) return 0;
    void* q = fn_0051387c(p);
    if (q != 0) '''+x+'\n'+R1) for x in (f'{{ if (k != 0) fn_{f}(q, {i}); else fn_{f}(q, {j}); }}',f'{{ if (k == 0) fn_{f}(q, {j}); else fn_{f}(q, {i}); }}')])
put('004f7c10',*[F1('',(AV,K),'a','''    void* p = as_actor(o);
    if (p == 0) return 0;
    flags_1008* q = (flags_1008*)fn_0051387c(p);
    if (q != 0) '''+x+'\n'+R1,bits(1008,4)) for x in ('{ if (k != 0) q->on = 1; else q->on = 0; }','{ if (k == 0) q->on = 0; else q->on = 1; }')])
put('00502dc4',*[F1('',(AV,K),'c','''    eff* e = (eff*)as_effect(o);
    if (e == 0) return 0;
    '''+x+'\n'+R1,'struct eff { char pad_0[316]; union { float f_13c; u32 f_13cu; }; u8 f_140, f_141; };\n') for x in ('e->f_141 = 1; e->f_13c = (float)(u32)k * 0.03f;','e->f_13c = (float)(u32)k * 0.03f; e->f_141 = 1;')])
put('00503a10',F1('',(AV,Fx('x','y')),'c','''    eff* e = (eff*)as_effect(o);
    if (e == 0) return 0;
    e->f_130 = x;
    e->f_134 = y;
'''+R1,'struct eff { char pad_0[304]; float f_130, f_134; };\n'))

ef='struct eff { char pad_0[304]; union { struct { float f_130, f_134; }; float f_130v[2]; }; void set(float x, float y) { f_130 = x; f_134 = y; } bool put(float x, float y) { f_130 = x; f_134 = y; return true; } };\n'
AE='extern "C" eff* fn_00bc3e60e(named_object* o, type_info_* a, type_info_* b, int k) asm(".fn_00bc3e60");\n'
CE='fn_00bc3e60e(o, &g_type_a, &g_type_b, 0)'
import re as _r
m_=_r.search(r'as_effect\([^{]*\{[^}]*\}',H); print(m_ and m_[0],file=__import__('sys').stderr)
put('00503a10',*[F1('',(AV,Fx('x','y')),'c',x,ef+AE+hp) for hp in ('static inline eff* ase(named_object* o) { return o != 0 ? %s : 0; }\n'%CE,'static inline eff* ase(named_object* o) { if (o == 0) return 0; return %s; }\n'%CE,'static inline eff* ase(named_object* o) { return (eff*)as_effect(o); }\n','template <class T> struct ptr { T* p; ptr(T* q) : p(q) {} T* operator->() const { return p; } operator bool() const { return p != 0; } };\nstatic inline ptr<eff> ase(named_object* o) { return ptr<eff>((eff*)as_effect(o)); }\n','static inline eff* ase(named_object* o) { if (o != 0) { eff* e = %s; if (e != 0) return e; } return 0; }\n'%CE) for ty in (('ptr<eff>',) if 'ptr' in hp else ('eff*',)) for x in (f'''    {ty} e = ase(o);
    if (!e) return 0;
    e->set(x, y);
    return 1;
''',f'''    {ty} e = ase(o);
    if (e) {{ e->set(x, y); return 1; }}
    return 0;
''',f'''    {ty} e = ase(o);
    if (!e) return 0;
    float* q = &e->f_130; q[1] = y; q[0] = x;
    return 1;
''',f'''    {ty} e = ase(o);
    if (!e) return 0;
    return e->put(x, y);
''',f'''    int r = 0;
    {ty} e = ase(o);
    if (e) {{ e->f_130 = x; e->f_134 = y; r = 1; }}
    return r;
''',f'''    if (eff* e = ase(o)) {{ if (e) {{ e->f_130 = x; e->f_134 = y; }} return 1; }}
    return 0;
''')])
put('004ef468',F1(N2,('',K1),'a','''    if (o != 0) {
        node1* m = (node1*)fn_0016820c(g_scene->w, o->f_48);
        if (m != 0) m->b->on = k != 0;
    }
'''+R1,bits(1008,20)+'struct node1 { flags_1008* b; };\n'))
put('004f3dac',*[F1('    if (n <= 1) return 0;\n',('',K1),'a','''    if (o != 0) {
        gate* q = (gate*)fn_0051387c(o);
        if (q != 0) { '''+x+''' }
    }
'''+R1,'struct __attribute__((aligned(8))) gate { char pad_0[1008]; unsigned int p : 16; unsigned int b16 : 1; unsigned int b17 : 1; unsigned int q : 14; u32 r; };\n') for x in ('if (k > 0) { q->b16 = 1; q->b17 = 0; } else { q->b16 = 0; q->b17 = 0; }','if (k > 0) { q->b16 = 1; q->b17 = 0; } else if (k == 0) { q->b16 = 0; q->b17 = 1; } else { q->b16 = 0; q->b17 = 0; }')])
put('004fce30',*[F1('',(AV,Fx('x','y','z')),'d','''    light* l = (light*)o;
    if (l != 0) {
        void* m = ((scene2*)g_scene)->f_b0;
        if (m != 0) {
            struct __attribute__((aligned(16))) lamp { char pad_0[16]; fvec3 f_10; };
            lamp* t = (lamp*)fn_00525adc(m, l->f_138);
            '''+x+'''
            l->f_6c = t->f_10;
        }
    }
'''+R1,LT) for x in ('t->f_10 = fvec3(x / 255.0f, y / 255.0f, z / 255.0f);','fvec3 c; c.z = z / 255.0f; c.y = y / 255.0f; c.x = x / 255.0f; t->f_10 = c;','fvec3 c(x / 255.0f, y / 255.0f, z / 255.0f); t->f_10 = c;')])
put('004f5ea8',F1('    if (n != 3) return 0;\n    script_value* a = v + 1;\n',('',Fx('x','y')),'a','''    if (o != 0) {
        char* q = (char*)fn_0051387c(o);
        if (q != 0) {
            if (y != 0.0f) fn_00156c14(q + 352, x, y); else fn_00156c94(q + 352, x, y);
        }
    }
'''+R1))
for a,off in (('004fbe8c',244),('004fcb48',176)):
    put(a,*[F1('',(AV,Fx('x','y','z')),'d','''    light* l = (light*)o;
    if (l != 0) {
        void* m = ((scene2*)g_scene)->f_b0;
        if (m != 0) {
            fvec3 p'''+x+'''
        }
    }
'''+R1,'struct light { char pad_0[%d]; fvec3 pos; char pad_x[%d]; u32 f_138; };\nunion quad { simd v; float f[4]; quad() {} quad(const fvec3& p) { f[0] = p.x; f[1] = p.y; f[2] = p.z; f[3] = 1.0f; } };\n'%(off,312-off-12)) for x in ('(x, y, z);\n            quad* t = (quad*)fn_00525adc(m, l->f_138);\n            quad q(p);\n            t->v = q.v;\n            l->pos = p;','(x, y, z);\n            quad* t = (quad*)fn_00525adc(m, l->f_138);\n            t->v = quad(p).v;\n            l->pos = p;','(x, y, z);\n            quad* t = (quad*)fn_00525adc(m, l->f_138);\n            quad q; q.f[0] = p.x; q.f[1] = p.y; q.f[2] = p.z; q.f[3] = 1.0f;\n            t->v = q.v;\n            l->pos = p;')])
put('004f712c',*[F1('',(AV,Fx('f')),'a','''    void* p = as_actor(o);
    if (p != 0) {
        void* q = fn_0051387c(p);
        if (q != 0) {
            '''+x+'''
        }
        return 1;
    }
'''+R0,'union quad { simd v; float f[4]; };\n') for x in ('float g = f * 0.0174532925f; quad q4; q4.v = (simd){0.0f, 0.0f, 0.0f, 0.0f}; q4.f[0] = fn_00bc36f0(g, 0); q4.f[2] = fn_00bc36f0(g, 1); fn_00157308(q, &q4);',)])
put('00507e94',*[F1('    if (n <= 2) return 0;\n',('',''),'a','''    if (o != 0) {
        script_value* a = v + 1;
'''+x+'''
    }
'''+R1) for x in ('        float x = fn_0003fa18(a) / g_frame->f_0;\n        a++;\n        float y = fn_0003fa18(a) * 0.0174532925f;\n        float z = 0.0f;\n        if (n != 3) z = fn_0003fa18(a + 1);\n        fn_00513b18(o, x, y, z);','        float x = fn_0003fa18(a) / g_frame->f_0;\n        float y = fn_0003fa18(a + 1) * 0.0174532925f;\n        float z = 0.0f;\n        if (n != 3) z = fn_0003fa18(a + 2);\n        fn_00513b18(o, x, y, z);')])
put('00503700',*[F1('',(AV,Fx('x','y','z','w')),'c','''    char* e = (char*)as_effect(o);
    if (e == 0) return 0;
    '''+x+'\n'+R1,'struct quad4 { union { struct { float x, y, z, w; }; float f[4]; }; quad4() {} quad4(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } };\n') for x in ('quad4 q(x, y, z, w); fn_000cd234(e + 64, &q);','fn_000cd234(e + 64, &(const quad4&)quad4(x, y, z, w));')])
put('004f3a98',*[['''extern "C" int F(script_value* v, int n) {
    if (n <= 2) return 0;
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    bool b = false;
    const char* t = fn_0003faac(a++);
    int k = fn_0003f9e4(a);
    if (n != 3) b = fn_0003f9e4(a + 1) != 0;
    named_object* o = g_resources->a.get(hash(s));
    if (o != 0) {
        void* q = fn_0051387c(o);
        if (q != 0) fn_0015a1d8(q, fn_00bc37b0(t), k != 0, b);
    }
    return 1;
}''']])
put('00503cc0',*[F1('',(AV,Fx('x','y')),'c','''    eff* e = (eff*)as_effect(o);
    if (e == 0) return 0;
    if (e->f_1a4) {
        fvec2 p = e->f_130;
        p.x *= 0.5f; p.y *= 0.5f;
        y = y / ((float*)g_frame)[2] + (0.5f - p.y);
        x = x / ((float*)g_frame)[1] + (0.5f - p.x);
    }
    e->f_114.y = y;
    e->f_114.x = x;
    e->f_11c = e->f_114;
'''+R1,'struct eff { char pad_0[276]; fvec2 f_114, f_11c; char pad_124[12]; fvec2 f_130; char pad_138[108]; u8 f_1a4; };\n')])

E['004f76c8']=[re.sub(r'if \(g_res.info->hidden_x\)','if (((info2*)g_res.info)->hidden)',b).replace('extern "C" int F','struct info2 { unsigned long long x0 : 42; unsigned long long hidden : 1; unsigned long long x1 : 21; };\nextern "C" int F') for b in D['004f76c8'][:2]]
E['0016820c']=[b.replace('mesh* F(mesh_set* w','mesh* F_m(mesh_set* w').replace('extern "C" mesh* F_m(','extern "C" mesh* G(') for b in ALL['0016820c']]
E['00503700']+=[E['00503700'][0].replace('quad4 q(x, y, z, w); fn_000cd234(e + 64, &q);',x).replace('extern "C" int F',h+'extern "C" int F') for h,x in (('static inline quad4* mk(quad4* p, float x, float y, float z, float w) { p->x = x; p->y = y; p->z = z; p->w = w; return p; }\n','quad4 q; fn_000cd234(e + 64, mk(&q, x, y, z, w));'),('static inline quad4& mk(quad4& p, float x, float y, float z, float w) { p.x = x; p.y = y; p.z = z; p.w = w; return p; }\n','quad4 q; fn_000cd234(e + 64, &mk(q, x, y, z, w));'),('static inline void cp(char* d, const quad4& q) { fn_000cd234(d, (void*)&q); }\n','cp(e + 64, quad4(x, y, z, w));'),('static inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\n','char b[16] __attribute__((aligned(16))); fn_000cd234(e + 64, new (b) quad4(x, y, z, w));'),('static inline void* mk(float* p, float x, float y, float z, float w) { p[0] = x; p[1] = y; p[2] = z; p[3] = w; return p; }\n','float b[4] __attribute__((aligned(16))); fn_000cd234(e + 64, mk(b, x, y, z, w));'))]
D.update(ALL); D.update(E)
if __name__=='__main__': wr(); print(' '.join(E))
