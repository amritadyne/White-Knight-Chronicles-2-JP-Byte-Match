// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f47e28 { char m_bool; hkBool_00f47e28() {} hkBool_00f47e28(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f47e28 { int m_finishing; };
struct hkThreadMemory_00f47e28 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f47e28* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f47e28 { hkBaseObject_00f47e28() { }  hkBaseObject_00f47e28(int) {} virtual ~hkBaseObject_00f47e28() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f47e28 : hkBaseObject_00f47e28 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00f47e28() : m_referenceCount(1) {} hkReferencedObject_00f47e28(const hkReferencedObject_00f47e28&) { m_referenceCount = 1; }
    hkReferencedObject_00f47e28(hkFinishLoadedObjectFlag_00f47e28) {}
    virtual ~hkReferencedObject_00f47e28() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f47e28* b = static_cast<hkReferencedObject_00f47e28*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f47e28* b = static_cast<hkReferencedObject_00f47e28*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f47e28> struct hkArray_00f47e28 { T_00f47e28* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f47e28() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f47e28(hkFinishLoadedObjectFlag_00f47e28) {}
  ~hkArray_00f47e28() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f47e28), 24); }
  T_00f47e28& operator[](int i) { return m_data[i]; } const T_00f47e28& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f47e28* begin() { return m_data; }
  void pushBack(const T_00f47e28& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f47e28)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f47e28 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Mt_00f47e28 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void o13(); virtual void o14(); virtual void o15(); virtual void o16(); virtual void a(const hkV_00f47e28& v); virtual void b(const hkV_00f47e28& v); }; struct Bd_00f47e28 { u8 z[224]; Mt_00f47e28 m_224; u32 y[3]; hkV_00f47e28 m_240[3]; }; struct VI_00f47e28 { u32 z[6]; Bd_00f47e28* m_24; void t(const hkV_00f47e28* w); };
void VI_00f47e28::t(const hkV_00f47e28* w) { Bd_00f47e28* b = m_24; hkV_00f47e28 r; const V4 z = {0,0,0,0}; const hkV_00f47e28& v = w[2]; const hkV_00f47e28* m = b->m_240; V4 a = vec_madd(vec_splat(v.q, 0), m[0].q, z); a = vec_madd(vec_splat(v.q, 1), m[1].q, a); r.q = vec_madd(vec_splat(v.q, 2), m[2].q, a); Mt_00f47e28* t = &b->m_224; t->b(r); t->a(w[1]); }
// as ._ZN11VI_00f47e281tEPK12hkV_00f47e28 00f47e28
