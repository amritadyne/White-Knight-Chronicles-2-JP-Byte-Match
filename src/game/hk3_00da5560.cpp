// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00da5560 { char m_bool; hkBool_00da5560() {} hkBool_00da5560(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00da5560 { int m_finishing; };
struct hkThreadMemory_00da5560 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00da5560* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00da5560 {  virtual ~hkBaseObject_00da5560() {} virtual void __first_virtual(); };
struct hkReferencedObject_00da5560 : hkBaseObject_00da5560 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00da5560() { m_referenceCount = 1; } 
    hkReferencedObject_00da5560(hkFinishLoadedObjectFlag_00da5560) {}
    virtual ~hkReferencedObject_00da5560() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00da5560* b = static_cast<hkReferencedObject_00da5560*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00da5560* b = static_cast<hkReferencedObject_00da5560*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00da5560> struct hkArray_00da5560 { T_00da5560* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00da5560() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00da5560(hkFinishLoadedObjectFlag_00da5560) {}
  ~hkArray_00da5560() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00da5560), 24); }
  T_00da5560& operator[](int i) { return m_data[i]; } const T_00da5560& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00da5560* begin() { return m_data; }
  void pushBack(const T_00da5560& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00da5560)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00da5560 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }
struct Mg_00da5560; struct C0_00da5560 : hkReferencedObject_00da5560 { Mg_00da5560* m_8; C0_00da5560(Mg_00da5560* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00da5560* b = static_cast<hkReferencedObject_00da5560*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct C1_00da5560 : C0_00da5560 { C1_00da5560(Mg_00da5560* m) : C0_00da5560(m) {} virtual void a1(); }; struct Cd_00da5560 { const char* m_0; }; struct A3_00da5560 { void* d; int n; int c; A3_00da5560() : d(0), n(0), c(0x80000000) {} };struct LA_00da5560 : C0_00da5560 { A3_00da5560 m_12; u32 y[2]; hkV_00da5560 m_32, m_48; LA_00da5560(Mg_00da5560* m) : C0_00da5560(m) { m_48.q = spl(3.40282e+38f); m_32.q = spl(3.40282e+38f); } virtual void s0(); }; struct LB_00da5560 : LA_00da5560 { LB_00da5560(Mg_00da5560* m) : LA_00da5560(m) {} virtual void s0(); }; struct LC_00da5560 : LB_00da5560 { LC_00da5560(Mg_00da5560* m) : LB_00da5560(m) {} virtual void s0(); };
void* f_00da5560(void*, const void*, const Cd_00da5560& b, Mg_00da5560* m) { return new LC_00da5560(m); }
// as ._Z10f_00da5560PvPKvRK11Cd_00da5560P11Mg_00da5560 00da5560
