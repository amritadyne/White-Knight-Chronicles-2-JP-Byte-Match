// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e5e17c { char m_bool; hkBool_00e5e17c() {} hkBool_00e5e17c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e5e17c { int m_finishing; };
struct hkThreadMemory_00e5e17c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e5e17c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e5e17c { hkBaseObject_00e5e17c() { }  hkBaseObject_00e5e17c(int) {} virtual ~hkBaseObject_00e5e17c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00e5e17c : hkBaseObject_00e5e17c {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00e5e17c() : m_referenceCount(1) {} 
    hkReferencedObject_00e5e17c(hkFinishLoadedObjectFlag_00e5e17c) {}
    virtual ~hkReferencedObject_00e5e17c() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e5e17c* b = static_cast<hkReferencedObject_00e5e17c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e5e17c* b = static_cast<hkReferencedObject_00e5e17c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e5e17c> struct hkArray_00e5e17c { T_00e5e17c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e5e17c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e5e17c(hkFinishLoadedObjectFlag_00e5e17c) {}
  ~hkArray_00e5e17c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e5e17c), 24); }
  T_00e5e17c& operator[](int i) { return m_data[i]; } const T_00e5e17c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e5e17c* begin() { return m_data; }
  void pushBack(const T_00e5e17c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e5e17c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e5e17c { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Te_00e5e17c { hkV_00e5e17c a, b; }; static inline Te_00e5e17c& ex(hkArray_00e5e17c<Te_00e5e17c>& a) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 32); return a.m_data[a.m_size++]; } struct BC_00e5e17c { u32 z[6]; hkArray_00e5e17c<Te_00e5e17c> m_24; void a(const hkV_00e5e17c& a, const hkV_00e5e17c& b); };
void BC_00e5e17c::a(const hkV_00e5e17c& a, const hkV_00e5e17c& b) { Te_00e5e17c& e = ex(m_24); e.a = a; e.b = b; }
// as ._ZN11BC_00e5e17c1aERK12hkV_00e5e17cS2_ 00e5e17c
