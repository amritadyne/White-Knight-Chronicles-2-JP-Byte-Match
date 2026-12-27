// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00de7c68 { char m_bool; hkBool_00de7c68() {} hkBool_00de7c68(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00de7c68 { int m_finishing; };
struct hkThreadMemory_00de7c68 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00de7c68* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00de7c68 {  virtual ~hkBaseObject_00de7c68() {} virtual void __first_virtual(); };
struct hkReferencedObject_00de7c68 : hkBaseObject_00de7c68 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00de7c68() { m_referenceCount = 1; } 
    hkReferencedObject_00de7c68(hkFinishLoadedObjectFlag_00de7c68) {}
    virtual ~hkReferencedObject_00de7c68() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00de7c68* b = static_cast<hkReferencedObject_00de7c68*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00de7c68* b = static_cast<hkReferencedObject_00de7c68*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00de7c68> struct hkArray_00de7c68 { T_00de7c68* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00de7c68() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00de7c68(hkFinishLoadedObjectFlag_00de7c68) {}
  ~hkArray_00de7c68() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00de7c68), 24); }
  T_00de7c68& operator[](int i) { return m_data[i]; } const T_00de7c68& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00de7c68* begin() { return m_data; }
  void pushBack(const T_00de7c68& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00de7c68)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00de7c68 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct MSt_00de7c68 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00de7c68* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00de7c68 { const char* n; u32 t; u32 w; }; struct E4_00de7c68 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00de7c68* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00de7c68*)p)->n = n; ((E3_00de7c68*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00de7c68* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00de7c68* e = (E4_00de7c68*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } extern const char Et[] __asm__("lbl_0121a0c8"); static inline void t2() { MSt_00de7c68* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E3_00de7c68* e = (E3_00de7c68*)p; e->n = Et; e->t = tb(); s->m_16 = p + 12; } } struct Tf_00de7c68 { hkV_00de7c68 c[4]; void mi(const Tf_00de7c68& a, const Tf_00de7c68& b) __asm__("fn_00c89c3c"); }; struct Cd_00de7c68 { const void* m_0; u32 m_4; const Tf_00de7c68* m_8; }; struct In_00de7c68 { u32 z[8]; float m_32; }; struct Co_00de7c68 { virtual ~Co_00de7c68(); virtual void ap(const void* p); }; struct __attribute__((aligned(16))) Pq_00de7c68 { const void* p; }; struct __attribute__((aligned(16))) Pf_00de7c68 { float p; }; struct Gi_00de7c68 { Pq_00de7c68 a, b, c, d; Pf_00de7c68 e; }; extern "C" int fn_00ea8588(Gi_00de7c68& g, void* c, hkV_00de7c68& a, hkV_00de7c68& b); struct Cp_00de7c68 { hkV_00de7c68 m_0, m_16; const Cd_00de7c68* a; const Cd_00de7c68* b; }; struct GA_00de7c68 { u32 z[3]; u32 m_12; void cp(const Cd_00de7c68& a, const Cd_00de7c68& b, const In_00de7c68& i, Co_00de7c68& c); };
void GA_00de7c68::cp(const Cd_00de7c68& a, const Cd_00de7c68& b, const In_00de7c68& i, Co_00de7c68& c) { tm("TtGsk"); Tf_00de7c68 r; r.mi(*a.m_8, *b.m_8); Gi_00de7c68 g; g.c.p = a.m_0; g.d.p = b.m_0; g.a.p = &r; g.b.p = a.m_8; g.e.p = i.m_32; { hkV_00de7c68 n; hkV_00de7c68 p; if (fn_00ea8588(g, &m_12, n, p) == 0) { Cp_00de7c68 q; q.a = &a; q.b = &b; q.m_0 = p; q.m_16 = n; c.ap(&q); } } t2(); }
// as ._ZN11GA_00de7c682cpERK11Cd_00de7c68S2_RK11In_00de7c68R11Co_00de7c68 00de7c68
