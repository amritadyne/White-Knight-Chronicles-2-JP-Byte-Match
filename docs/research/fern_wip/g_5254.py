exec(open('/tmp/claude-0/s/551377546439/scratchpad/g_e14c.py').read().split('def gen(R)')[0])
def gen(R):
    ge=R(['#define get(v, i) __builtin_vec_ext_v4sf(v, i)','static inline float get_x(simd v) { return __builtin_vec_ext_v4sf(v, 0); }\nstatic inline float get_z(simd v) { return __builtin_vec_ext_v4sf(v, 2); }'])
    t=H+'''
typedef float simd __attribute__((vector_size(16)));
typedef int simdi __attribute__((vector_size(16)));
struct __attribute__((aligned(16))) vecq { simd v; };
struct matrix { vecq r[4]; };
'''+ge+'''
struct model;
struct aim { bool f_0; char pad_1[3]; model* f_4; char pad_8[2]; bool f_a; };
struct person : any_object { char pad_4[72]; aim f_4c; };
struct __attribute__((aligned(16))) model { char pad_0[52]; void* f_34; char pad_38[208 - 56]; vecq f_d0; char pad_e0[380 - 224]; void* f_17c; char pad_180[1008 - 384]; u32 x0 : 30; u32 turned : 1; u32 x1 : 1; };
extern "C" { model* model_of(void* p) asm(".fn_0051387c"); void fn_005139b8(void* p); BT fn_00160810(model* m, int k, matrix* o); BT fn_0015bba0(model* m, const vecq* i, vecq* o); float fn_00bc2f20(float x, float z); void fn_001a8b28(void* p, int k); void fn_001a8b30(void* p, float a, float b, int k); }
static inline float angle(const simd& d) { float a = fn_00bc2f20(get(d, 2), get(d, 0)); while (a < 0.0f) a += 6.2831855f; return a; }
extern "C" int fn_00505254(script_value* v, int n) {
    if (n <= 4) return 0;
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    MT mode = fn_0003f9e4(a++);
    const char* t = fn_0003faac(a++);
    u32 frames = fn_0003f9e4(a++);
    MT flag = fn_0003f9e4(a);
    person* p = dynamic_cast<person*>((any_object*)g_resources->a.get(hash(s)));
    if (p == 0) return 0;
    model* m = model_of(p);
    if (m == 0) return 0;
    person* q = dynamic_cast<person*>((any_object*)g_resources->a.get(hash(t)));
    if (q == 0) return 0;
    model* o = model_of(q);
    if (o == 0 || o->f_34 == 0) return 0;
    fn_005139b8(p);
    m->turned = 1;
    float speed;
    IFF
    AIM
    if ((u8)mode == 1) { st->f_0 = 1; st->f_4 = o; st->f_a = 1; if (m->f_17c == 0) return 1; fn_001a8b28(m->f_17c, 1); }
    else { st->f_0 = 0; if (m->f_17c == 0) return 1; fn_001a8b28(m->f_17c, 4); }
    fn_001a8b30(m->f_17c, speed, speed, (u8)flag);
    return 1;
}
'''
    t=t.replace('BT',R(['bool','u8'])).replace('MT',R(['int','u8']))
    c='''{ matrix a, b; if (!fn_00160810(m, 2, &a)) return 0; if (!fn_00160810(o, 2, &b)) return 0;
        VECS if (!fn_0015bba0(m, &i1, &w1)) return 0; I2 if (!fn_0015bba0(o, &i2, &w2)) return 0;
        ANG
        TURN }'''
    c=c.replace('VECS',R(['vecq i1 = a.r[3]; vecq w1;','vecq w1; vecq i1 = a.r[3];','vecq i1, w1, i2, w2; i1 = a.r[3];','vecq w2, w1, i2, i1; i1 = a.r[3];','vecq i2, w1, w2, i1; i1 = a.r[3];']))
    c=c.replace('I2','i2 = b.r[3];' if 'i2' in c.split('if (!fn_0015')[0].split('return 0;')[-1] else R(['vecq i2 = b.r[3]; vecq w2;','vecq w2; vecq i2 = b.r[3];']))
    c=c.replace('ANG',R(['simd d1 = __builtin_altivec_vsubfp(w1.v, m->f_d0.v); simd d2 = __builtin_altivec_vsubfp(w2.v, m->f_d0.v); float x = angle(d1); float y = angle(d2);','float x = angle(__builtin_altivec_vsubfp(w1.v, m->f_d0.v)); float y = angle(__builtin_altivec_vsubfp(w2.v, m->f_d0.v));','simd c = m->f_d0.v; simd d1 = __builtin_altivec_vsubfp(w1.v, c); simd d2 = __builtin_altivec_vsubfp(w2.v, c); float x = angle(d1); float y = angle(d2);']))
    c=c.replace('TURN',R(['float d = __builtin_fabsf(y - x); if (d > 3.1415927f) d = 6.2831855f - d; if (frames != 0) d = d / frames * 0.25f; speed = d;','speed = __builtin_fabsf(y - x); if (speed > 3.1415927f) speed = 6.2831855f - speed; if (frames != 0) speed = speed / frames * 0.25f;','speed = __builtin_fabsf(y - x); if (speed > 3.1415927f) speed = 6.2831855f - speed; if (frames != 0) speed = speed / (float)frames * 0.25f;']))
    t=t.replace('IFF',R(['if ((u8)flag != 0) speed = frames;\n    else '+c,'if ((u8)flag == 0) '+c+'\n    else speed = frames;']))
    t=t.replace('AIM',R(['aim* st = &p->f_4c;','aim& stx = p->f_4c; aim* st = &stx;']))
    if R([0,1]): t=t.replace('aim* st = &p->f_4c;','').replace('st->','p->f_4c.') if 'aim* st = &p->f_4c;' in t else t
    if 'get_x' in t: t=t.replace('get(d, 2)','get_z(d)').replace('get(d, 0)','get_x(d)')
    return pad(R,t)
