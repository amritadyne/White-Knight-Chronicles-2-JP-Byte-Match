// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fd6038 { char m_bool; hkBool_00fd6038() {} hkBool_00fd6038(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fd6038 { int m_finishing; };
struct hkThreadMemory_00fd6038 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fd6038* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fd6038 { hkBaseObject_00fd6038() { }  hkBaseObject_00fd6038(int) {} virtual ~hkBaseObject_00fd6038() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fd6038 : hkBaseObject_00fd6038 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fd6038() : m_referenceCount(1) {} 
    hkReferencedObject_00fd6038(hkFinishLoadedObjectFlag_00fd6038) {}
    virtual ~hkReferencedObject_00fd6038() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fd6038* b = static_cast<hkReferencedObject_00fd6038*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fd6038* b = static_cast<hkReferencedObject_00fd6038*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fd6038> struct hkArray_00fd6038 { T_00fd6038* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fd6038() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fd6038(hkFinishLoadedObjectFlag_00fd6038) {}
  ~hkArray_00fd6038() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fd6038), 24); }
  T_00fd6038& operator[](int i) { return m_data[i]; } const T_00fd6038& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fd6038* begin() { return m_data; }
  void pushBack(const T_00fd6038& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fd6038)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00fd6038 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct __attribute__((aligned(16))) Bx_00fd6038 { u16 a[3]; u16 h; u16 b[3]; u16 l; }; struct PJ_00fd6038 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual u32 n(int i); virtual void x(u32 k, Bx_00fd6038& o); void g(int a, int b, Bx_00fd6038* o); };
void PJ_00fd6038::g(int a, int b, Bx_00fd6038* o) { Bx_00fd6038* q = a + o; for (int i = a; i < b; i++, q++) { __dcbt(&q[4]); const u32 k = n(i); Bx_00fd6038 t; x(k, t); t.h = k >> 16; t.l = k; (hkV_00fd6038&)q[0] = (hkV_00fd6038&)t; } }
// as ._ZN11PJ_00fd60381gEiiP11Bx_00fd6038 00fd6038
