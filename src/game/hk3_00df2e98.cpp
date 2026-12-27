// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00df2e98 { char m_bool; hkBool_00df2e98() {} hkBool_00df2e98(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00df2e98 { int m_finishing; };
struct hkThreadMemory_00df2e98 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00df2e98* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00df2e98 {  virtual ~hkBaseObject_00df2e98() {} virtual void __first_virtual(); };
struct hkReferencedObject_00df2e98 : hkBaseObject_00df2e98 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00df2e98() { m_referenceCount = 1; } 
    hkReferencedObject_00df2e98(hkFinishLoadedObjectFlag_00df2e98) {}
    virtual ~hkReferencedObject_00df2e98() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00df2e98* b = static_cast<hkReferencedObject_00df2e98*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00df2e98* b = static_cast<hkReferencedObject_00df2e98*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00df2e98> struct hkArray_00df2e98 { T_00df2e98* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00df2e98() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00df2e98(hkFinishLoadedObjectFlag_00df2e98) {}
  ~hkArray_00df2e98() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00df2e98), 24); }
  T_00df2e98& operator[](int i) { return m_data[i]; } const T_00df2e98& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00df2e98* begin() { return m_data; }
  void pushBack(const T_00df2e98& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00df2e98)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SC_00df2e98; struct Ar_00df2e98 { const void* d; u16 n; short c; }; struct Ls_00df2e98 { Ar_00df2e98 a, b; }; struct Bo_00df2e98 { u32 z[55]; Ls_00df2e98* m_220; u32 y[70]; const void* m_504; u32 x; Ar_00df2e98 m_512; }; struct En_00df2e98 : Bo_00df2e98 { void cs(SC_00df2e98* c) const; }; struct SC_00df2e98 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void v4(const char* n, const void* p, int k); virtual void v5(); virtual void ar(int c, const char* n, const void* p, int u, int a); void ae(const char* n, const void* p, int s, int k) __asm__("fn_00cd9fa0"); }; extern "C" void fn_00cbbda0(const En_00df2e98& e, const u32* k, SC_00df2e98* c); extern "C" void fn_00e1fc6c(const En_00df2e98& e, SC_00df2e98* c, const u32* k); extern const u32 g_0157cd0c, g_0157d1e0; static inline void sr(SC_00df2e98* c, const char* n, const Ar_00df2e98& a) { if (a.c >= 0) c->ar(3, n, a.d, a.n * 4, (a.c & 0x3fff) * 4); }
void En_00df2e98::cs(SC_00df2e98* c) const { fn_00cbbda0(*this, &g_0157cd0c, c); sr(c, "CollisionListnr", m_512); if (m_220) { c->ae("ExtendedListenersStruct", m_220, 16, 0); sr(c, "EntityListeners", m_220->b); sr(c, "ActivatonListners", m_220->a); } c->v4("SavedMotion", m_504, 0); fn_00e1fc6c(*this, c, &g_0157d1e0); }
// as ._ZNK11En_00df2e982csEP11SC_00df2e98 00df2e98
