// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dfdb6c { char m_bool; hkBool_00dfdb6c() {} hkBool_00dfdb6c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dfdb6c { int m_finishing; };
struct hkThreadMemory_00dfdb6c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dfdb6c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dfdb6c {  virtual ~hkBaseObject_00dfdb6c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dfdb6c : hkBaseObject_00dfdb6c {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00dfdb6c() { m_referenceCount = 1; } hkReferencedObject_00dfdb6c(const hkReferencedObject_00dfdb6c&) { m_referenceCount = 1; }
    hkReferencedObject_00dfdb6c(hkFinishLoadedObjectFlag_00dfdb6c) {}
    virtual ~hkReferencedObject_00dfdb6c() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dfdb6c* b = static_cast<hkReferencedObject_00dfdb6c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dfdb6c* b = static_cast<hkReferencedObject_00dfdb6c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dfdb6c> struct hkArray_00dfdb6c { T_00dfdb6c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dfdb6c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dfdb6c(hkFinishLoadedObjectFlag_00dfdb6c) {}
  ~hkArray_00dfdb6c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dfdb6c), 24); }
  T_00dfdb6c& operator[](int i) { return m_data[i]; } const T_00dfdb6c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dfdb6c* begin() { return m_data; }
  void pushBack(const T_00dfdb6c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dfdb6c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dfdb6c { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
extern const hkV_00dfdb6c g_015571b0; struct M3_00dfdb6c { hkV_00dfdb6c a, b, c; }; extern "C" void fn_00cc1854(M3_00dfdb6c& o, const M3_00dfdb6c& a); struct BM_00dfdb6c { u32 z[4]; M3_00dfdb6c m_16; u32 y[32]; hkV_00dfdb6c m_192; void g(M3_00dfdb6c& o) const; }; static inline void sd(M3_00dfdb6c& o, float x, float y, float w) { hkV_00dfdb6c& a = o.a; hkV_00dfdb6c& c = o.c; hkV_00dfdb6c& b = o.b; a.zero(); b.zero(); c.zero(); a(0) = x; b(1) = y; c(2) = w; }
void BM_00dfdb6c::g(M3_00dfdb6c& o) const { hkV_00dfdb6c t; t.q = vec_max(m_192.q, g_015571b0.q); sd(o, 1.0f / t(0), 1.0f / t(1), 1.0f / t(2)); fn_00cc1854(o, m_16); }
// as ._ZNK11BM_00dfdb6c1gER11M3_00dfdb6c 00dfdb6c
