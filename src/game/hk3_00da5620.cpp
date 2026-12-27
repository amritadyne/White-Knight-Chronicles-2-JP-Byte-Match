// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00da5620 { char m_bool; hkBool_00da5620() {} hkBool_00da5620(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00da5620 { int m_finishing; };
struct hkThreadMemory_00da5620 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00da5620* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00da5620 {  virtual ~hkBaseObject_00da5620() {} virtual void __first_virtual(); };
struct hkReferencedObject_00da5620 : hkBaseObject_00da5620 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00da5620() { m_referenceCount = 1; } 
    hkReferencedObject_00da5620(hkFinishLoadedObjectFlag_00da5620) {}
    virtual ~hkReferencedObject_00da5620() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00da5620* b = static_cast<hkReferencedObject_00da5620*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00da5620* b = static_cast<hkReferencedObject_00da5620*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00da5620> struct hkArray_00da5620 { T_00da5620* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00da5620() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00da5620(hkFinishLoadedObjectFlag_00da5620) {}
  ~hkArray_00da5620() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00da5620), 24); }
  T_00da5620& operator[](int i) { return m_data[i]; } const T_00da5620& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00da5620* begin() { return m_data; }
  void pushBack(const T_00da5620& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00da5620)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00da5620 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }
struct Mg_00da5620; struct C0_00da5620 : hkReferencedObject_00da5620 { Mg_00da5620* m_8; C0_00da5620(Mg_00da5620* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00da5620* b = static_cast<hkReferencedObject_00da5620*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct C1_00da5620 : C0_00da5620 { C1_00da5620(Mg_00da5620* m) : C0_00da5620(m) {} virtual void a1(); }; struct Cd_00da5620 { const char* m_0; }; struct A3_00da5620 { void* d; int n; int c; A3_00da5620() : d(0), n(0), c(0x80000000) {} };struct LA_00da5620 : C0_00da5620 { A3_00da5620 m_12; u32 y[2]; hkV_00da5620 m_32, m_48; LA_00da5620(Mg_00da5620* m) : C0_00da5620(m) { m_48.q = spl(3.40282e+38f); m_32.q = spl(3.40282e+38f); } virtual void s0(); }; struct LB_00da5620 : LA_00da5620 { LB_00da5620(Mg_00da5620* m) : LA_00da5620(m) {} virtual void s0(); }; struct LC_00da5620 : LB_00da5620 { LC_00da5620(Mg_00da5620* m) : LB_00da5620(m) {} virtual void s0(); };
void* f_00da5620(void*, const void*, const Cd_00da5620& b, Mg_00da5620* m) { return new LA_00da5620(m); }
// as ._Z10f_00da5620PvPKvRK11Cd_00da5620P11Mg_00da5620 00da5620
