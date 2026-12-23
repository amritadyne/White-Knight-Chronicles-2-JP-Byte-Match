exec(open('/tmp/claude-0/s/551377546439/scratchpad/g_e14c.py').read().split('def gen(R)')[0])
def gen(R):
    bt=R(['u16','u32','unsigned long long'])
    bits='BT bit_0 : 1; BT bit_1 : 1; BT bit_2 : 1; BT bit_3 : 13;'.replace('BT',bt)
    A=['o.f_0 = r;','o.f_4 = f;','o.f_8 = b;','o.f_c = 1;','o.bit_0 = on;','o.bit_1 = 0;','o.bit_2 = c;']+['m.f_30 = w / 360.0f;','m.f_34 = y;','m.f_48 = 1;','m.f_0 = x;']
    if R([0,1]): A=[x for _,x in sorted((R(range(20)),x) for x in A[7:]+A[:7])]
    else: A=[x for _,x in sorted((R(range(20)),x) for x in A[7:])]+[x for _,x in sorted((R(range(20)),x) for x in A[:7])]
    t=H+'''
struct motion;
extern "C" { void fn_0001b238(motion* m); }
struct __attribute__((aligned(16))) motion { float f_0; char pad_4[44]; float f_30, f_34; char pad_38[16]; int f_48; char pad_4c[4]; motion() { fn_0001b238(this); } };
struct __attribute__((aligned(8))) motion_opts { u32 f_0; float f_4, f_8; u16 f_c; %s };
extern "C" void fn_002117e4(void* s, u32 id, int k, motion* m, motion_opts* o);
struct body5 : any_object { char pad_4[68]; u32 f_48; };
struct scene6 { char pad_0[108]; void* f_6c; };
static inline u32 bits_of(float f) { union { float f; u32 u; } c; c.f = f; return c.u; }
extern "C" int fn_004ff418(script_value* v, int n, CT c) {
    script_value* a = v + 1;
    const char* s = fn_0003faac(v);
    int k = fn_0003f9e4(a++);
    DEF
    if (n > 2) x = fn_0003fa18(a++);
    WA if (n > 3) w = fn_0003f9e4(a++);
    YA if (n > 4) y = fn_0003fa18(a++);
    ONA if (n > 5) on = ON;
    RA if (n > 6) REAL
    if (n > 7) fn_0003f9e4(a++);
    float f = 75.0f;
    if (n > 8) F8
    WHILE
    BODY
}
'''%bits
    t=t.replace('CT c',R(['int c','bool c','u32 c']))
    d=R([0,1,2])
    t=t.replace('DEF',['float x = 1.0f, b = 1.0f; u32 w = 0; float y = 1.0f; bool on = true; u32 r = 0;','float x = 1.0f, b = 1.0f, y = 1.0f; u32 w = 0; bool on = true; u32 r = 0;','float x = 1.0f, b = 1.0f;'][d])
    for q,z in (('WA','u32 w = 0;'),('YA','float y = 1.0f;'),('ONA','bool on = true;'),('RA','u32 r = 0;')): t=t.replace('    '+q,'    '+(z if d==2 else ''))
    t=t.replace('REAL',R(['r = bits_of(fn_0003fa18(a++) / g_frame->f_0);','{ union { float f; u32 u; } c; c.f = fn_0003fa18(a++) / g_frame->f_0; r = c.u; }','{ float f = fn_0003fa18(a++) / g_frame->f_0; r = *(u32*)&f; }']))
    t=t.replace(' = ON;',R([' = fn_0003f9e4(a++) != 0;',' = fn_0003f9e4(a++) ? true : false;']))
    if R([0,1]): t=t.replace('bool on','int on').replace('? true : false','!= 0')
    t=t.replace('F8',R(['{ f = fn_0003fa18(a); if (f < 0.0f) f = 75.0f; }','{ f = fn_0003fa18(a++); if (f < 0.0f) f = 75.0f; }','{ f = fn_0003fa18(a); if (!(f >= 0.0f)) f = 75.0f; }']))
    t=t.replace('WHILE',R(['while (w > 360) w -= 360;','for (; w > 360; w -= 360) ;','if (w > 360) do w -= 360; while (w > 360);']))
    sy=R([0,1]); 
    G=['body5* p = (body5*)g_resources->a.get(hash(s)); u32 id = p != 0 ? p->f_48 : 0;','u32 id = 0; body5* p = (body5*)g_resources->a.get(hash(s)); if (p != 0) id = p->f_48;']
    t=t.replace('BODY',R(G)+R([' motion m; motion_opts o; ',' motion_opts o; motion m; '])+' '.join(A)+' fn_002117e4(((scene6*)g_scene)->f_6c, id, k, &m, &o); return 1;')
    return pad(R,t)
