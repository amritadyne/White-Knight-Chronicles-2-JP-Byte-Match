extern "C" {
#define ST2(r,n,a,b) static r __attribute__((noinline)) n(a p0, b p1) { r x; __asm__ volatile ("" : "=r"(x) : "r"(p0), "r"(p1) : "memory"); return x; }
#define SV2(n,a,b) static void __attribute__((noinline)) n(a p0, b p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1) : "memory"); }
int fn_00a95398(int, int, int);
void fn_00aa5d44(u32, const char*, int, const char*, int, int);
static int __attribute__((noinline)) stub_00aa150c(int p0, int p1, int p2, int p3, int p4, int p5) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); return r; }
extern u32 g_0141b690_[1], g_0143156c_[1];
int fn_00bc97a0(const char*, const char*);
struct E20 { const char* n; u32 z[4]; };
struct Tb { u32 z[13]; const char** d; int n; };
extern Tb g_01534ab0_;
struct Hk { u32 z[11]; int (*f)(int, int, int, int, int, int, int, int, int); };
extern Hk g_0135441c_;
void fn_00a9dd18(int);
struct Rg { char* p; u32 n; };
SV2(stub_00a7338c, int, Rg*)
void fn_00a4163c(int, char*); void fn_00a4189c(int, char*); void fn_00a41278(int, char*, int); void fn_00a413ac(int, int);
struct Py { char z[164]; int m_164; s64 m_168; };
ST2(Py*, stub_00a841f8, int, const char*)
u32 fn_00a4a400_(void*, void*) __asm__(".fn_00a4a400");
static u32 __attribute__((noinline)) stub_00a4a400(void* a) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(a)); return r; }
static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); }
struct Ob { char z[140]; u32 (*m_140)(void*, void*); char y[28]; u32 (*m_172)(void*, void*); };
Ob* fn_00a4957c(void*);
struct E8 { u32 z[2]; u32 v; }; struct Wv { char z[40]; E8* m_40; E8* m_44; int m_48; };
ST2(Wv*, stub_00a93b0c, int, const char*)
static inline u32 bsw(u32 v) { return (v << 24) | ((v << 8) & 0xff0000) | (v >> 24) | ((v >> 8) & 0xff00); }
struct Vs { u32 z[4]; u32 m_16; u32 y[5]; u32 n, m_44; };
void* fn_00bc80a0(void*, int, u32);
struct Zx { u32 z[11]; u32 m_44; u32 y[3]; u32 m_60; u64 m_64; u32 m_72, m_76, x[2]; };
struct Ct { u32 z; char* d; int n; };
extern Ct g_0153abd0_; extern u32 g_0141c3d0_[1], g_014324a8_[1], g_014324b0_[1];
void fn_00ab5c10(u32, const char*, int, const char*, u32, const char*, int);
void* fn_00aa97c4(int id, const char* s) {
    void* r = 0;
    if (id >= 0 && id <= g_0153abd0_.n - 1) r = g_0153abd0_.d + id * 16;
    else if (s && (g_0141c3d0_[0] & 1)) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filectxt.c", 165, "'%s%s' unknown context ID (%d)\n", g_014324b0_[0], s, id);
    return r;
}
}
// as .fn_00aa97c4 00aa97c4
