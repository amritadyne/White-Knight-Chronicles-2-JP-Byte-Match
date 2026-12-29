exec(open('build/heron/wt3.py').read())
SPH=RH+'''struct O8 { virtual ~O8(); virtual void v2(); virtual void get(const char*, R20&, u16*); Rn n; }; O8::~O8() {}
struct Vp { O8* p; Vp(O8* q) { p = q; @@I } ~Vp() { @@D } };
struct Sb { char p0[20]; int k20, k24; float f28, f32; int k36; float f40; int k44; float f48; char p1[80]; int k132; bool b136, b137, b138, b139; char r1; bool b141; char r[26]; int k168; };
struct Y { char q[88]; O8* k88; }; struct T { char p[280]; Y* k280; char q[8]; s16 a, b; char r[80]; float k376; char r2[8]; Sb o; char r3[88]; u32 fl; bool on() { return (fl & 16) != 0; } };
extern "C" { void fn_000cd454(Sb*, R20, u16, u16); void fn_000cd1f8(Sb*, float); void fn_000cd1e0(Sb*, float); void fn_000cd1c8(Sb*, float); void fn_000cd1b0(Sb*, float); void fn_000cd07c(Sb*, float, float, float, float); void fn_000cd0d4(Sb*, s16, s16, s16, s16); void fn_000ce80c(Sb*); int fn_00bc3760(char*, u32); int fn_00bc3120(char*, const char*, ...); struct Gs { int a, b, w, h; }; extern Gs g_014a51e4; }
static inline char* d0(const RIt& i) { return (char*)(*(u32*)i.a.p + i.k); } template<int N> static inline char* dt(const Rf<N>& r) { return r.p ? d0(r.p->e[0]) : 0; }
static inline void nm_(O8* p, const char* n, u16* i) { char s[64]; R20 b; *i = 0; fn_00bc3120(s, "%s_plt", n); p->get(s, b, i); }
'''+stub('void','005cd5b4','T*, s16*, s16*')
