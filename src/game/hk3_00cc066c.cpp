// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cc066c { char m_bool; hkBool_00cc066c() {} hkBool_00cc066c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cc066c { int m_finishing; };
struct hkThreadMemory_00cc066c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cc066c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cc066c {  virtual ~hkBaseObject_00cc066c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cc066c : hkBaseObject_00cc066c {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cc066c() { m_referenceCount = 1; } 
    hkReferencedObject_00cc066c(hkFinishLoadedObjectFlag_00cc066c) {}
    virtual ~hkReferencedObject_00cc066c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cc066c* b = static_cast<hkReferencedObject_00cc066c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cc066c* b = static_cast<hkReferencedObject_00cc066c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cc066c> struct hkArray_00cc066c { T_00cc066c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cc066c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cc066c(hkFinishLoadedObjectFlag_00cc066c) {}
  ~hkArray_00cc066c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cc066c), 24); }
  T_00cc066c& operator[](int i) { return m_data[i]; } const T_00cc066c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cc066c* begin() { return m_data; }
  void pushBack(const T_00cc066c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cc066c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00cc066c { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 mk(float a, float b, float c) { union { float r[4]; V4 q; } u; u.r[0] = a; u.r[1] = b; u.r[2] = c; u.r[3] = 0.0f; return u.q; } struct M3_00cc066c { hkV_00cc066c c[3]; void s(const hkV_00cc066c& r); };
void M3_00cc066c::s(const hkV_00cc066c& r) { c[0].q = mk(0.0f, r(2), -r(1)); c[1].q = mk(-r(2), 0.0f, r(0)); c[2].q = mk(r(1), -r(0), 0.0f); }
// as ._ZN11M3_00cc066c1sERK12hkV_00cc066c 00cc066c
