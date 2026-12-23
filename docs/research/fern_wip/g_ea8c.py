exec(open('/tmp/claude-0/s/551377546439/scratchpad/g_e14c.py').read().split('def gen(R)')[0])
def gen(R):
    t=H+'''
typedef float simd __attribute__((vector_size(16)));
typedef int simdi __attribute__((vector_size(16)));
struct __attribute__((aligned(16))) vecq { simd v; };
struct motion;
struct model;
struct names { u32 f_0; };
struct row3 { simd r[3]; };
struct bones { u32 f_0, f_4, f_8; u32 count : 14; u32 x : 18; u16 f_10, f_12; row3* rows() { return (row3*)((char*)this + f_12); } };
extern "C" { void fn_0001b238(motion* m); model* model_of(void* p) asm(".fn_0051387c"); bool fn_00158474(model* m); u32 fn_001aa1c0(names* n, const char* s); bones* fn_00bded98(u32 p); bones* fn_00bded8c(u32 p); void fn_0015bba0(model* m, vecq* d, const vecq* s); void fn_00020d54(void* g, u32 id, motion* m, bool b, int k); }
struct __attribute__((aligned(16))) motion { float f_0; char pad_4[8]; float f_c, f_10; char pad_14[12]; vecq pos; float f_30, f_34; char pad_38[16]; union { int f_48; struct { u32 bits : 28; u32 b3 : 1; u32 b2 : 1; u32 b1 : 1; u32 b0 : 1; }; }; char pad_4c[4]; motion() { fn_0001b238(this); } };
struct model { char pad_0[208]; vecq f_d0; char pad_e0[620 - 224]; names f_26c; };
struct manager { char pad_0[120]; void* f_78; };
extern manager* g_manager;
extern const char g_name[];
extern simd g_rows[];
static inline vecq column(simd a, simd b, simd c, simd d) { vecq r; r.v = (simd)__builtin_altivec_vmrglw((simdi)__builtin_altivec_vmrglw((simdi)a, (simdi)c), (simdi)__builtin_altivec_vmrglw((simdi)b, (simdi)d)); return r; }
extern "C" int fn_004fea8c(script_value* v, int n) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    DEF
    if (n > 1) x = fn_0003fa18(a++);
    WA if (n > 2) w = fn_0003f9e4(a++);
    YA if (n > 3) y = fn_0003fa18(a++);
    ONA if (n > 4) at = fn_0003f9e4(a++) != 0;
    TZ if (n > 5) dir = fn_0003f9e4(a) != 0;
    WHILE
    named_object* p = g_resources->a.get(hash(s));
    motion m;
    SETS
    if (at || dir) {
        if (p != 0) {
            model* q = model_of(p);
            if (q != 0) {
                if (PRED) BONE
                else m.pos = q->f_d0;
            }
            if (p->f_90) { m.f_c = p->f_94; m.f_10 = p->f_98; }
            else { m.f_c = K_1; m.f_10 = K_2; }
        }
        if (!at) m.b2 = 0;
        if (!dir) m.b3 = 0;
    } else m.f_48 = 1;
    TAIL
    return 1;
}
'''
    d=R([0,1])
    t=t.replace('DEF',['float x = 1.0f; u32 w = 0; float y = 1.0f; bool at = false; bool dir = true;','float x = 1.0f; u32 w = 0;'][d])
    for q,z in (('WA',''),('YA','float y = 1.0f;'),('ONA','bool at = false;'),('TZ','bool dir = true;')): t=t.replace('    '+q,'    '+(z if d==1 else ''))
    t=t.replace('WHILE',R(['while (w > 360) w -= 360;','for (; w > 360; w -= 360) ;']))
    import itertools
    t=t.replace('SETS',R([' '.join(q) for q in itertools.permutations(['m.f_0 = x;','m.f_30 = w / 360.0f;','m.f_34 = y;'])]))
    t=t.replace('PRED',R(['fn_00158474(q)','(u8)fn_00158474(q) != 0']))
    if R([0,1]): t=t.replace('if (at || dir) {','if (!at && !dir) m.f_48 = 1;\n    else {').replace('} else m.f_48 = 1;','}')
    if R([0,1]): t=t.replace('bool b, int k);','u32 b, int k);')
    t=t.replace('BONE',R(['{ u16 i = fn_001aa1c0(&q->f_26c, g_name); u32 h = q->f_26c.f_0 + 8; if (i < fn_00bded98(h)->count) { row3* r = &fn_00bded8c(h)->rows()[i]; vecq c = column(r->r[0], r->r[1], r->r[2], g_rows[1]); fn_0015bba0(q, &c, &c); m.pos = c; } }',
     '{ u16 i = fn_001aa1c0(&q->f_26c, g_name); u32 h = q->f_26c.f_0 + 8; if (i < fn_00bded98(h)->count) { row3& r = fn_00bded8c(h)->rows()[i]; vecq c; c = column(r.r[0], r.r[1], r.r[2], g_rows[1]); fn_0015bba0(q, &c, &c); m.pos = c; } }']))
    t=t.replace('TAIL',R(['u32 id = 0; int k = 0; bool b = true; if (p != 0) { k = p->f_8c; id = p->f_48; b = k == 0; } fn_00020d54(g_manager->f_78, id, &m, b, k);','if (p != 0) fn_00020d54(g_manager->f_78, p->f_48, &m, p->f_8c == 0, p->f_8c); else fn_00020d54(g_manager->f_78, 0, &m, true, 0);','int k = p != 0 ? p->f_8c : 0; fn_00020d54(g_manager->f_78, p != 0 ? p->f_48 : 0, &m, k == 0, k);','u32 id; int k; if (p != 0) { k = p->f_8c; id = p->f_48; } else { id = 0; k = 0; } fn_00020d54(g_manager->f_78, id, &m, k == 0, k);']))
    return pad(R,t.replace('K_1',K1).replace('K_2',K2))
K1="200.0f"
K2="20.0f"
