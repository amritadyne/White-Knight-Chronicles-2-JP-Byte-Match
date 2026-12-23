exec(open('/tmp/claude-0/s/551377546439/scratchpad/g_e14c.py').read().split('def gen(R)')[0])
import itertools
def gen(R):
    bt=R(['u16','u32','unsigned long long'])
    bits='BT bit_0 : 1; BT bit_1 : 1; BT bit_2 : 1; BT bit_3 : 13;'.replace('BT',bt)
    F=['f_0 = 0;','f_4 = K1;','f_8 = 1.0f;','f_c = 1;','bit_0 = 0;','bit_1 = 0;','bit_2 = 0;']
    # field order in two groups
    n=R([0,1,2,3,4,5,6]); al=R([8,8,4])
    A=['o.f_0 = r;','o.f_4 = K1;','o.f_8 = b;','o.f_c = 1;']; Bt=['o.bit_0 = on;','o.bit_1 = 0;','o.bit_2 = 0;']
    A=[x for _,x in sorted((R(range(20)),x) for x in A+Bt)]
    t=H+'''
struct motion;
extern "C" { void fn_0001b238(motion* m); }
struct __attribute__((aligned(16))) motion { float f_0; char pad_4[44]; float f_30, f_34; char pad_38[16]; int f_48; char pad_4c[4]; motion() { fn_0001b238(this); } };
struct __attribute__((aligned(%d))) motion_opts { u32 f_0; float f_4, f_8; u16 f_c; %s };
extern "C" void fn_002117e4(void* s, u32 id, int k, motion* m, motion_opts* o);
struct body5 : any_object { char pad_4[68]; u32 f_48; };
struct scene6 { char pad_0[108]; void* f_6c; };
static inline u32 bits_of(float f) { union { float f; u32 u; } c; c.f = f; return c.u; }
extern "C" int fn_004ff06c(script_value* v, int n) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    int k = fn_0003f9e4(a++);
    DEF
    if (n > 2) x = fn_0003fa18(a++);
    ONA if (n > 3) on = ON;
    RA if (n > 4) REAL
    if (n > 5) fn_0003f9e4(aLAST);
    void* sys = ((scene6*)g_scene)->f_6c;
    motion m;
    m.f_0 = x;
    BODY
}
'''%(al,bits)
    d=R([0,1,2,3])
    t=t.replace('DEF','float x = 1.0f, b = 1.0f; '+('bool on = true; u32 r = 0;' if d==0 else 'u32 r = 0; bool on = true;' if d==1 else '')).replace('ONA','bool on = true;' if d>1 else '').replace('RA','u32 r = 0;' if d>1 else '')
    t=t.replace('REAL',R(['r = bits_of(fn_0003fa18(a++) / 30.0f);','{ union { float f; u32 u; } c; c.f = fn_0003fa18(a++) / 30.0f; r = c.u; }','{ float f = fn_0003fa18(a++) / 30.0f; r = *(u32*)&f; }']))
    t=t.replace(' = ON;',R([' = fn_0003f9e4(a++) != 0;',' = fn_0003f9e4(a++) ? true : false;',' = (bool)fn_0003f9e4(a++);'])).replace('aLAST',R(['a','a++']))
    if R([0,1]): t=t.replace('bool on','int on').replace('? true : false','')
    asg=' '.join(A)
    t=t.replace('BODY',R(['body5* p = (body5*)g_resources->a.get(hash(s)); u32 id = p != 0 ? p->f_48 : 0; motion_opts o; ASG fn_002117e4(sys, id, k, &m, &o); return 1;','u32 id = 0; body5* p = (body5*)g_resources->a.get(hash(s)); if (p != 0) id = p->f_48; motion_opts o; ASG fn_002117e4(sys, id, k, &m, &o); return 1;','motion_opts o; body5* p = (body5*)g_resources->a.get(hash(s)); u32 id = p != 0 ? p->f_48 : 0; ASG fn_002117e4(sys, id, k, &m, &o); return 1;','body5* p = (body5*)g_resources->a.get(hash(s)); motion_opts o; ASG fn_002117e4(sys, p != 0 ? p->f_48 : 0, k, &m, &o); return 1;'])).replace('ASG',asg).replace('K1','K_F')
    return pad(R,t).replace('K_F',KF)
KF='75.0f'
