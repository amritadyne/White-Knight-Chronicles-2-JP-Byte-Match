// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dfd01c { char m_bool; hkBool_00dfd01c() {} hkBool_00dfd01c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dfd01c { int m_finishing; };
struct hkThreadMemory_00dfd01c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dfd01c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dfd01c { hkBaseObject_00dfd01c() {} virtual ~hkBaseObject_00dfd01c() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dfd01c : hkBaseObject_00dfd01c {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dfd01c() : m_referenceCount(1) {} 
    hkReferencedObject_00dfd01c(hkFinishLoadedObjectFlag_00dfd01c) {}
    virtual ~hkReferencedObject_00dfd01c() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dfd01c* b = static_cast<hkReferencedObject_00dfd01c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dfd01c* b = static_cast<hkReferencedObject_00dfd01c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dfd01c> struct hkArray_00dfd01c { T_00dfd01c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dfd01c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dfd01c(hkFinishLoadedObjectFlag_00dfd01c) {}
  ~hkArray_00dfd01c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dfd01c), 24); }
  T_00dfd01c& operator[](int i) { return m_data[i]; } const T_00dfd01c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dfd01c* begin() { return m_data; }
  void pushBack(const T_00dfd01c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dfd01c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dfd01c { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00dfd01c { hkV_00dfd01c c[4];  }; struct Sw_00dfd01c { hkV_00dfd01c a, b; hkV_00dfd01c c, d, e; Sw_00dfd01c& operator=(const Sw_00dfd01c& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } }; struct MS_00dfd01c { Tf_00dfd01c m_0; Sw_00dfd01c m_64; hkV_00dfd01c m_144; float m_160, m_164, m_168; u8 m_172, m_173, m_174; }; struct FM_00dfd01c { u32 z[2]; u8 y; u8 m_9; u8 x[6]; MS_00dfd01c m_16; u32 w[4]; hkV_00dfd01c m_208, m_224; void g(FM_00dfd01c& o) const; };
void FM_00dfd01c::g(FM_00dfd01c& o) const { o.m_16 = m_16; o.m_208 = m_208; o.m_224 = m_224; o.m_9 = m_9; }
// as ._ZNK11FM_00dfd01c1gERS_ 00dfd01c
