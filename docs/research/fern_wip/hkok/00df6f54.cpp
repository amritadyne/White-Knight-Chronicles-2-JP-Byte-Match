// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Ty { T0,T1,T2,T3,T4,T5,T6,T7,T8 }; struct Qu { V4 v; }; struct Mx { float m[12]; }; struct Uf { u8 v; void operator=(const float& f) __asm__("fn_00cb71f4"); }; static inline float mx(float a, float b) { return (float)__fsel(a - b, a, b); } static inline float mn(float a, float b) { return (float)__fsel(a - b, b, a); } struct Mo : hkReferencedObject { u8 m_8; virtual void m4(float m); virtual void s5(); virtual void s6(); virtual void s7(); virtual void m8(const Mx& m); virtual void s9(); virtual void s10(); virtual void s11(); virtual void m12(const V4& c); u8 z[179]; Uf m_188, m_189; }; struct Sp : Mo { Sp(const V4& p, const Qu& q, bool b) __asm__("fn_00dfd134"); void* operator new(__SIZE_TYPE__ n, void* p) { return p; } }; struct SA : Sp { virtual void s5(); SA(const V4& p, const Qu& q) : Sp(p, q, false) { m_8 = 2; } }; struct SC_ : Sp { virtual void s5(); SC_(const V4& p, const Qu& q) : Sp(p, q, false) { m_8 = 7; } }; struct Bx : Mo { Bx(const V4& p, const Qu& q) __asm__("fn_00dfd7d0"); void* operator new(__SIZE_TYPE__ n, void* p) { return p; } }; struct Ky : Mo { Ky(const V4& p, const Qu& q) __asm__("fn_00dfe6dc"); void* operator new(__SIZE_TYPE__ n, void* p) { return p; } }; struct Th : Mo { Th(const V4& p, const Qu& q) __asm__("fn_00dff200"); void* operator new(__SIZE_TYPE__ n, void* p) { return p; } }; struct Fx : Mo { Fx(const V4& p, const Qu& q) __asm__("fn_00dfe310"); void* operator new(__SIZE_TYPE__ n, void* p) { return p; } };
void f(Ty t, const V4& p, const Qu& q, float m, const Mx& I, const V4& c, float ml, float ma, Mo* o) { switch (t) { case T1: { const float a = I.m[0]; const float d = I.m[10]; const float b = I.m[5]; const float hi = mx(a, mx(b, d)); const float lo = mn(a, mn(b, d)); if (lo > hi * 0.8f) new (o) SA(p, q); else new (o) Bx(p, q); break; } case T2: new (o) SA(p, q); break; case T3: new (o) Bx(p, q); break; case T4: ml = 1000000.0f; ma = 1000000.0f; new (o) Ky(p, q); break; case T7: new (o) SC_(p, q); break; case T6: new (o) Th(p, q); break; default: new (o) Fx(p, q); } if (t != T4) { o->m8(I); o->m12(c); o->m4(m); } o->m_188 = ml; o->m_189 = ma; }
// as ._Z1f2TyRKU8__vectorfRK2QufRK2MxS2_ffP2Mo 00df6f54
