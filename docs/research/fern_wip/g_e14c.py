S='/tmp/claude-0/s/551377546439/scratchpad/'
H=open(S+'cc_head2.txt').read()
_ns={}
exec(open(S+'g_cc.py').read(),_ns)
HM=lambda h:h
def pad(R,t):
    h=_ns['head'](R)
    if R([0,1]): h=h.replace('u32 fn_000769b4(hasher* h, ','u32 fn_000769b4(u32 h, ').replace('fn_000769b4(&g_hasher, s','fn_000769b4((u32)&g_hasher, s')
    assert H in t; t=t.replace(H,HM(h))
    n=R([0]*20+list(range(1,480)))
    if n==0: return t
    i=t.index('#include "wkc2.h"')+18
    return t[:i]+f"// Stands in for the declarations of the original's headers: their number decides the order of some operands.\ntemplate <int N> struct header_decls : header_decls<N - 1> {{}};\ntemplate <> struct header_decls<0> {{}};\ntemplate struct header_decls<{n}>;\n"+t[i:]
def gen(R):
    t=H+'''
struct motion;
extern "C" { void fn_0001b238(motion* m); struct model* fn_0051387c_(void* p) asm(".fn_0051387c"); }
struct __attribute__((aligned(16))) motion { float f_0; char pad_4[44]; float f_30, f_34; char pad_38[16]; int f_48; char pad_4c[4]; motion() { fn_0001b238(this); } };
struct mem_object { u32 f_0; void* counts; u32 flags; char pad_c[12]; u8 f_18, f_19; u16 f_1a; };
struct resource { mem_object* object; };
struct resource_ref;
extern "C" { void fn_00032e9c(mem_object* o); void fn_00032f00(mem_object* o); bool fn_00bf4444(resource_ref* r); void fn_00020f80(void* m, const char* s, u8 a, u16 b, motion* o); }
struct resource_ref {
    resource* p;
    resource_ref() : p(0) {}
    resource_ref(const resource_ref& o) : p(o.p) { addref(); }
    ~resource_ref() { release(); }
    void addref() { if (p != 0) fn_00032e9c(p->object); }
    void release() { RELEASE }
    BOOL ok() { return fn_00bf4444(this); }
};
struct model { char pad_0[1016]; resource_ref f_3f8; };
struct manager { char pad_0[120]; void* f_78; };
extern manager* g_manager;
extern "C" int fn_004fe14c(script_value* v, int n) {
    N1
    void* g = g_manager->f_78;
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    const char* t = fn_0003faac(a++);
    VARS
    motion m;
    m.f_0 = x;
    FIELDS
    named_object* p = g_resources->a.get(hash(s));
    if (p != 0) {
        MODEL
        if (r.ok()) fn_00020f80(g, t, r.p->object->f_19, r.p->object->f_1a, &m);
    }
    return 1;
}
'''
    t=t.replace('N1',R(['if (n <= 1) return 0;','if (n < 2) return 0;','if (!(n > 1)) return 0;'])).replace('RELEASE',R(['if (p != 0) fn_00032f00(p->object);','if (p != 0) { fn_00032f00(p->object); p = 0; }']))
    t=t.replace('BOOL',R(['bool','int'])).replace('MODEL',R(['resource_ref r(fn_0051387c_(p)->f_3f8);','model* q = fn_0051387c_(p); resource_ref r(q->f_3f8);','resource_ref r = fn_0051387c_(p)->f_3f8;']))
    t=t.replace('VARS',R(['float x = 1.0f; u32 k = 0; float y = 1.0f;','u32 k = 0; float x = 1.0f, y = 1.0f;','float x = 1.0f, y = 1.0f; u32 k = 0;'])+R([' if (n > 2) x = fn_0003fa18(a++); if (n > 3) k = fn_0003f9e4(a++); if (n > 4) y = fn_0003fa18(a);',' if (n > 2) { x = fn_0003fa18(a++); if (n > 3) k = fn_0003f9e4(a++); if (n > 4) y = fn_0003fa18(a); }',' if (n > 2) x = fn_0003fa18(a++); if (n > 3) k = fn_0003f9e4(a++); if (n > 4) y = fn_0003fa18(a++);']))
    import itertools
    t=t.replace('FIELDS',R([' '.join(q) for q in itertools.permutations(['m.f_30 = k;','m.f_34 = y;','m.f_48 = 1;'])]))
    if R([0,1]):
        i=t.index('    if (p != 0) {\n        '); t=t[:i]+t[i:].replace('    if (p != 0) {','    if (p == 0) return 1;',1).replace('    }\n    return 1;','    return 1;')
    return pad(R,t)
