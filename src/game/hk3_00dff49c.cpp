// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dff49c { char m_bool; hkBool_00dff49c() {} hkBool_00dff49c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dff49c { int m_finishing; };
struct hkThreadMemory_00dff49c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dff49c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dff49c { hkBaseObject_00dff49c() {} virtual ~hkBaseObject_00dff49c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dff49c : hkBaseObject_00dff49c {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00dff49c() { m_referenceCount = 1; } 
    hkReferencedObject_00dff49c(hkFinishLoadedObjectFlag_00dff49c) {}
    virtual ~hkReferencedObject_00dff49c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dff49c* b = static_cast<hkReferencedObject_00dff49c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dff49c* b = static_cast<hkReferencedObject_00dff49c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dff49c> struct hkArray_00dff49c { T_00dff49c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dff49c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dff49c(hkFinishLoadedObjectFlag_00dff49c) {}
  ~hkArray_00dff49c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dff49c), 24); }
  T_00dff49c& operator[](int i) { return m_data[i]; } const T_00dff49c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dff49c* begin() { return m_data; }
  void pushBack(const T_00dff49c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dff49c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dff49c { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Ab_00dff49c { hkV_00dff49c a, b; void operator=(const Ab_00dff49c& o) { a = o.a; b = o.b; } }; struct Pb_00dff49c { u32 z[40]; void u(const Ab_00dff49c& a) __asm__("fn_00e02198"); }; struct AP_00dff49c : Pb_00dff49c {  Ab_00dff49c m_160; void s(const Ab_00dff49c& a); }; 
void AP_00dff49c::s(const Ab_00dff49c& a) { Ab_00dff49c& s = m_160; s = a; u(s); }
// as ._ZN11AP_00dff49c1sERK11Ab_00dff49c 00dff49c
