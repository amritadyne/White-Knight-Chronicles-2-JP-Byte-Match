// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dfe350 { char m_bool; hkBool_00dfe350() {} hkBool_00dfe350(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dfe350 { int m_finishing; };
struct hkThreadMemory_00dfe350 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dfe350* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dfe350 { hkBaseObject_00dfe350() { }  hkBaseObject_00dfe350(int) {} virtual ~hkBaseObject_00dfe350() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dfe350 : hkBaseObject_00dfe350 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00dfe350() { m_referenceCount = 1; } hkReferencedObject_00dfe350(const hkReferencedObject_00dfe350&) { m_referenceCount = 1; }
    hkReferencedObject_00dfe350(hkFinishLoadedObjectFlag_00dfe350) {}
    virtual ~hkReferencedObject_00dfe350() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dfe350* b = static_cast<hkReferencedObject_00dfe350*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dfe350* b = static_cast<hkReferencedObject_00dfe350*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dfe350> struct hkArray_00dfe350 { T_00dfe350* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dfe350() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dfe350(hkFinishLoadedObjectFlag_00dfe350) {}
  ~hkArray_00dfe350() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dfe350), 24); }
  T_00dfe350& operator[](int i) { return m_data[i]; } const T_00dfe350& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dfe350* begin() { return m_data; }
  void pushBack(const T_00dfe350& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dfe350)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dfe350 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00dfe350 { hkV_00dfe350 c[4];  }; struct Sw_00dfe350 { hkV_00dfe350 a, b; hkV_00dfe350 c, d, e; Sw_00dfe350& operator=(const Sw_00dfe350& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } }; struct MS_00dfe350 { Tf_00dfe350 m_0; Sw_00dfe350 m_64; hkV_00dfe350 m_144; float m_160, m_164, m_168; u8 m_172, m_173, m_174; }; struct FM_00dfe350 { u32 z[4]; MS_00dfe350 m_16; u32 y[4]; hkV_00dfe350 m_208, m_224; void g(FM_00dfe350& o) const; };
void FM_00dfe350::g(FM_00dfe350& o) const { o.m_16 = m_16; o.m_208.zero(); o.m_224.zero(); }
// as ._ZNK11FM_00dfe3501gERS_ 00dfe350
