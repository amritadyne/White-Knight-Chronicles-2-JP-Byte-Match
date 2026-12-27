// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00df6f54 { char m_bool; hkBool_00df6f54() {} hkBool_00df6f54(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00df6f54 { int m_finishing; };
struct hkThreadMemory_00df6f54 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00df6f54* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00df6f54 { hkBaseObject_00df6f54() {} virtual ~hkBaseObject_00df6f54() {} virtual void __first_virtual(); };
struct hkReferencedObject_00df6f54 : hkBaseObject_00df6f54 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00df6f54() : m_referenceCount(1) {} 
    hkReferencedObject_00df6f54(hkFinishLoadedObjectFlag_00df6f54) {}
    virtual ~hkReferencedObject_00df6f54() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00df6f54* b = static_cast<hkReferencedObject_00df6f54*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00df6f54* b = static_cast<hkReferencedObject_00df6f54*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00df6f54> struct hkArray_00df6f54 { T_00df6f54* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00df6f54() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00df6f54(hkFinishLoadedObjectFlag_00df6f54) {}
  ~hkArray_00df6f54() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00df6f54), 24); }
  T_00df6f54& operator[](int i) { return m_data[i]; } const T_00df6f54& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00df6f54* begin() { return m_data; }
  void pushBack(const T_00df6f54& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00df6f54)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Ty { T0,T1,T2,T3,T4,T5,T6,T7,T8 }; struct Qu_00df6f54 { V4 v; }; struct Mx_00df6f54 { float m[12]; }; struct Uf_00df6f54 { u8 v; void operator=(const float& f) __asm__("fn_00cb71f4"); }; static inline float mx(float a, float b) { return (float)__fsel(a - b, a, b); } static inline float mn(float a, float b) { return (float)__fsel(a - b, b, a); } struct Mo_00df6f54 : hkReferencedObject_00df6f54 { u8 m_8; virtual void m4(float m); virtual void s5(); virtual void s6(); virtual void s7(); virtual void m8(const Mx_00df6f54& m); virtual void s9(); virtual void s10(); virtual void s11(); virtual void m12(const V4& c); u8 z[179]; Uf_00df6f54 m_188, m_189; }; struct Sp_00df6f54 : Mo_00df6f54 { Sp_00df6f54(const V4& p, const Qu_00df6f54& q, bool b) __asm__("fn_00dfd134"); void* operator new(__SIZE_TYPE__ n, void* p) { return p; } }; struct SA_00df6f54 : Sp_00df6f54 { virtual void s5(); SA_00df6f54(const V4& p, const Qu_00df6f54& q) : Sp_00df6f54(p, q, false) { m_8 = 2; } }; struct SC_00df6f54 : Sp_00df6f54 { virtual void s5(); SC_00df6f54(const V4& p, const Qu_00df6f54& q) : Sp_00df6f54(p, q, false) { m_8 = 7; } }; struct Bx_00df6f54 : Mo_00df6f54 { Bx_00df6f54(const V4& p, const Qu_00df6f54& q) __asm__("fn_00dfd7d0"); void* operator new(__SIZE_TYPE__ n, void* p) { return p; } }; struct Ky_00df6f54 : Mo_00df6f54 { Ky_00df6f54(const V4& p, const Qu_00df6f54& q) __asm__("fn_00dfe6dc"); void* operator new(__SIZE_TYPE__ n, void* p) { return p; } }; struct Th_00df6f54 : Mo_00df6f54 { Th_00df6f54(const V4& p, const Qu_00df6f54& q) __asm__("fn_00dff200"); void* operator new(__SIZE_TYPE__ n, void* p) { return p; } }; struct Fx_00df6f54 : Mo_00df6f54 { Fx_00df6f54(const V4& p, const Qu_00df6f54& q) __asm__("fn_00dfe310"); void* operator new(__SIZE_TYPE__ n, void* p) { return p; } };
void f_00df6f54(Ty t, const V4& p, const Qu_00df6f54& q, float m, const Mx_00df6f54& I, const V4& c, float ml, float ma, Mo_00df6f54* o) { switch (t) { case T1: { const float a = I.m[0]; const float d = I.m[10]; const float b = I.m[5]; const float hi = mx(a, mx(b, d)); const float lo = mn(a, mn(b, d)); if (lo > hi * 0.8f) new (o) SA_00df6f54(p, q); else new (o) Bx_00df6f54(p, q); break; } case T2: new (o) SA_00df6f54(p, q); break; case T3: new (o) Bx_00df6f54(p, q); break; case T4: ml = 1000000.0f; ma = 1000000.0f; new (o) Ky_00df6f54(p, q); break; case T7: new (o) SC_00df6f54(p, q); break; case T6: new (o) Th_00df6f54(p, q); break; default: new (o) Fx_00df6f54(p, q); } if (t != T4) { o->m8(I); o->m12(c); o->m4(m); } o->m_188 = ml; o->m_189 = ma; }
// as ._Z10f_00df6f542TyRKU8__vectorfRK11Qu_00df6f54fRK11Mx_00df6f54S2_ffP11Mo_00df6f54 00df6f54
