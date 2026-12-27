// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ee0590 { char m_bool; hkBool_00ee0590() {} hkBool_00ee0590(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ee0590 { int m_finishing; };
struct hkThreadMemory_00ee0590 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ee0590* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ee0590 { hkBaseObject_00ee0590() {} virtual ~hkBaseObject_00ee0590() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ee0590 : hkBaseObject_00ee0590 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00ee0590() : m_referenceCount(1) {} hkReferencedObject_00ee0590(const hkReferencedObject_00ee0590&) { m_referenceCount = 1; }
    hkReferencedObject_00ee0590(hkFinishLoadedObjectFlag_00ee0590) {}
    virtual ~hkReferencedObject_00ee0590() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ee0590* b = static_cast<hkReferencedObject_00ee0590*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ee0590* b = static_cast<hkReferencedObject_00ee0590*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ee0590> struct hkArray_00ee0590 { T_00ee0590* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ee0590() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ee0590(hkFinishLoadedObjectFlag_00ee0590) {}
  ~hkArray_00ee0590() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ee0590), 24); }
  T_00ee0590& operator[](int i) { return m_data[i]; } const T_00ee0590& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ee0590* begin() { return m_data; }
  void pushBack(const T_00ee0590& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ee0590)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
template<class T_00ee0590> struct At_00ee0590 { T_00ee0590* d; int n; int c; void pv(T_00ee0590 t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ee0590)); d[n++] = t; } void ps(const T_00ee0590& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ee0590)); const int i = n; T_00ee0590* e = &d[i]; n = i + 1; *e = t; } void pr(const T_00ee0590& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ee0590)); d[n++] = t; } void pb(const T_00ee0590& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ee0590)); d[n] = t; n++; } T_00ee0590& ex() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ee0590)); return d[n++]; } T_00ee0590& e2() { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ee0590)); T_00ee0590& r = d[n]; n++; return r; } }; struct hkV_00ee0590 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Mt_00ee0590 { hkV_00ee0590 m_0[4]; hkV_00ee0590 m_64, m_80, m_96, m_112; float ba() const { return ((const float*)&m_80)[3]; } void st(float t) { m_64 = m_80; ((float*)&m_64)[3] = t; m_96 = m_112; } }; struct En_00ee0590 { u32 z[60]; Mt_00ee0590 m_240; }; struct Wo_00ee0590 { float gt() __asm__("fn_00e05570"); }; struct Bs_00ee0590 { u8* d; int n, c; }; struct Is_00ee0590 { u32 z[6]; Wo_00ee0590* m_24; u32 y[11]; At_00ee0590<En_00ee0590*> m_72; }; struct WU_00ee0590 { static void sa(float t, Is_00ee0590* i, Bs_00ee0590& b, At_00ee0590<En_00ee0590*>& o); }; extern "C" void fn_01056d04(float t, Mt_00ee0590& m);
void WU_00ee0590::sa(float t, Is_00ee0590* s, Bs_00ee0590& b, At_00ee0590<En_00ee0590*>& o) { At_00ee0590<En_00ee0590*>& a = s->m_72; for (int i = 0; i < a.n; i++) { En_00ee0590* e = a.d[i]; Mt_00ee0590& m = e->m_240; fn_01056d04(t, m); if (b.d[i] != 16) { o.pv(e); b.d[i] = 16; } m.m_64 = m.m_80; m.m_96 = m.m_112; ((float*)&m.m_64)[3] = t; ((float*)&m.m_80)[3] = 1.0f / (s->m_24->gt() - t); } }
// as ._ZN11WU_00ee05902saEfP11Is_00ee0590R11Bs_00ee0590R11At_00ee0590IP11En_00ee0590E 00ee0590
