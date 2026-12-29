exec(open('build/heron/wt3.py').read())
WHX=rd('00945134'); WHX=WHX[:WHX.index('struct F3 {')]
IT='''typedef __vector float vf4;
struct ItB { virtual void w0(); virtual void w1(); @@d }; struct It : ItB { Wh k4; It() : k4(0) {} virtual void w0(); virtual void w1(); @@D };
struct Su { char q[24]; Wh k24; }; struct W1 { char* k0; char q[160]; char* k164; }; extern W1* g_014fae3c; struct M8 { u32 a, b; void* k8; }; struct A1 { char q[108]; M8* k108; }; extern A1* g_014a54b8; struct G5 { char q[48]; vf4 v48; char r[48]; Wh k112; char s[64]; Wh k184; char t[200]; u8 b392; char u[103400]; u32 k103792; u32 k103796; u8 b103800[2]; }; extern G5* g_0150c460; struct St { u32 a, b; }; struct Q1 { vf4 v; u8 a, b; }; struct R { char q[48]; u32 k48; };
extern "C" { void* fn_00bc9150(void*); u8 fn_00952304(char*, int, St*); void fn_00952348(char*, int); void fn_0093dd28(Ob*, Q1*, It*, int); u8 fn_00938664(It*); R* fn_00938694(It*); u8 fn_009416b8(Ob*, R*, u8); void fn_00bcc240(void*, u32); void fn_0093e72c(Ob*, R*); void fn_0093afac(Ob*); u8 fn_0093ff60(Ob*, vf4*, vf4*, vf4*); void fn_0094f900(char*, u32); void fn_0094f910(char*, u32); u8 fn_0094f888(char*); }
static inline Ob* dr(const Wh& w) { return (Ob*)(*w.k0 + w.k4); }
'''
AA=[('@@d',['~ItB();','inline ~ItB() {}']),('@@D',['inline ~It() {}',''])]
