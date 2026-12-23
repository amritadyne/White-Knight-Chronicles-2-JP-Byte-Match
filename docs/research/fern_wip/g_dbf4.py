exec(open('/tmp/claude-0/s/551377546439/scratchpad/g_e14c.py').read().split('def gen(R)')[0])
def gen(R):
    t=H+'''
typedef float simd __attribute__((vector_size(16)));
struct request { u32 f_0; int f_4; u16 f_8; bool f_a; simd f_10; u32 f_20; request() CTOR };
struct handle_ { u32 h; HCT };
struct names { u32 f_0; };
struct model { u32 f_0, f_4; char pad_8[612]; names f_26c; };
struct bones { u32 f_0, f_4, f_8; u32 count : 14; u32 x : 18; };
struct owner { char pad_0[312]; u32 f_138; handle_ f_13c; };
struct scene7 { char pad_0[180]; void* f_b4; };
extern struct listener g_listener;
extern "C" { model* model_of(void* p) asm(".fn_0051387c"); u32 fn_001aa1c0(names* n, const char* s); bones* fn_00bded98(u32 p); }
handle_ fn_0051ed88(void* s, const request* r, listener* l) asm(".fn_0051ed88");
extern "C" int fn_004fdbf4(script_value* v, int n) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    const char* t = fn_0003faac(a++);
    const char* u = fn_0003faac(a++);
    bool on = false;
    if (n > 3) on = fn_0003f9e4(a) != 0;
    void* x = ((scene7*)g_scene)->f_b4;
    owner* p = (owner*)g_resources->d.get(hash(s));
    IF1
    void* q = g_resources->a.get(hash(t));
    IF2
    model* m = model_of(q);
    IDX i = fn_001aa1c0(&m->f_26c, u);
    if ((u16)i < fn_00bded98(m->f_26c.f_0 + 8)->count) {
        request r;
        SETS
        p->f_13c = fn_0051ed88(x, &r, &g_listener);
    }
    END
    return 1;
}
'''
    k=R([0,1,2])
    t=t.replace('IF1',['if (p == 0) return 1;','if (p != 0) {','if (p != 0) {'][k]).replace('IF2',['if (q == 0) return 1;','if (q == 0) return 1;','if (q != 0) {'][k]).replace('END',['','}','} }'][k])
    t=t.replace('CTOR',R([': f_4(-1) { f_10 = (simd){0, 0, 0, 0}; }','{ f_4 = -1; f_10 = (simd){0, 0, 0, 0}; }','{ f_10 = (simd){0, 0, 0, 0}; f_4 = -1; }','{ f_10 = (simd)__builtin_altivec_vspltisw(0); f_4 = -1; }','{ f_4 = -1; f_10 = (simd)__builtin_altivec_vspltisw(0); }']))
    t=t.replace('HCT',R(['','handle_() {} handle_(const handle_& o) : h(o.h) {}','handle_() : h(0) {} handle_(const handle_& o) : h(o.h) {} handle_& operator=(const handle_& o) { h = o.h; return *this; }']))
    t=t.replace('IDX',R(['u16','u32','int']))
    A=['r.f_0 = m->f_4;','r.f_4 = p->f_138;','r.f_8 = i;','r.f_20 = hash(s);','r.f_a = on;']
    o=R([[0,1,2,3,4],[1,0,2,3,4],[1,2,0,3,4],[0,2,1,3,4],[0,1,2,4,3],[2,0,1,3,4],[1,0,2,4,3]])
    t=t.replace('SETS',' '.join(A[i] for i in o))
    return pad(R,t)
