// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d8c3b4 { char m_bool; hkBool_00d8c3b4() {} hkBool_00d8c3b4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d8c3b4 { int m_finishing; };
struct hkThreadMemory_00d8c3b4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d8c3b4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d8c3b4 {  virtual ~hkBaseObject_00d8c3b4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d8c3b4 : hkBaseObject_00d8c3b4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d8c3b4() { m_referenceCount = 1; } 
    hkReferencedObject_00d8c3b4(hkFinishLoadedObjectFlag_00d8c3b4) {}
    virtual ~hkReferencedObject_00d8c3b4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d8c3b4* b = static_cast<hkReferencedObject_00d8c3b4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d8c3b4* b = static_cast<hkReferencedObject_00d8c3b4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d8c3b4> struct hkArray_00d8c3b4 { T_00d8c3b4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d8c3b4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d8c3b4(hkFinishLoadedObjectFlag_00d8c3b4) {}
  ~hkArray_00d8c3b4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d8c3b4), 24); }
  T_00d8c3b4& operator[](int i) { return m_data[i]; } const T_00d8c3b4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d8c3b4* begin() { return m_data; }
  void pushBack(const T_00d8c3b4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d8c3b4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d8c3b4 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00d8c3b4 { hkV_00d8c3b4 c[4]; }; struct Sh_00d8c3b4 : hkReferencedObject_00d8c3b4 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void o13(); virtual void x(hkV_00d8c3b4& o) const; }; struct CT_00d8c3b4 { u32 z[6]; const Sh_00d8c3b4* m_24; u32 y; Tf_00d8c3b4 m_32; void g(hkV_00d8c3b4& o) const; }; static inline void tp(hkV_00d8c3b4& o, const Tf_00d8c3b4& t, const hkV_00d8c3b4& v) { V4 x = vec_splat(v.q, 0), y = vec_splat(v.q, 1), w = vec_splat(v.q, 2); V4 a = vec_madd(x, t.c[0].q, t.c[3].q); a = vec_madd(y, t.c[1].q, a); o.q = vec_madd(w, t.c[2].q, a); }
void CT_00d8c3b4::g(hkV_00d8c3b4& o) const { const Tf_00d8c3b4& t = m_32; const Sh_00d8c3b4* s = m_24; s->x(o); hkV_00d8c3b4& p = o; tp(p, t, p); }
// as ._ZNK11CT_00d8c3b41gER12hkV_00d8c3b4 00d8c3b4
