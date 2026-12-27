// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00db6ddc { char m_bool; hkBool_00db6ddc() {} hkBool_00db6ddc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00db6ddc { int m_finishing; };
struct hkThreadMemory_00db6ddc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00db6ddc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00db6ddc { hkBaseObject_00db6ddc() { }  hkBaseObject_00db6ddc(int) {} virtual ~hkBaseObject_00db6ddc() ; virtual void __first_virtual(); };
struct hkReferencedObject_00db6ddc : hkBaseObject_00db6ddc {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00db6ddc() : m_referenceCount(1) {} 
    hkReferencedObject_00db6ddc(hkFinishLoadedObjectFlag_00db6ddc) {}
    virtual ~hkReferencedObject_00db6ddc() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db6ddc* b = static_cast<hkReferencedObject_00db6ddc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00db6ddc* b = static_cast<hkReferencedObject_00db6ddc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00db6ddc> struct hkArray_00db6ddc { T_00db6ddc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00db6ddc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00db6ddc(hkFinishLoadedObjectFlag_00db6ddc) {}
  ~hkArray_00db6ddc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00db6ddc), 24); }
  T_00db6ddc& operator[](int i) { return m_data[i]; } const T_00db6ddc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00db6ddc* begin() { return m_data; }
  void pushBack(const T_00db6ddc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00db6ddc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00db6ddc { V4 q; void sn(const hkV_00db6ddc& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } static inline V4 d3(V4 a, V4 b) { V4 m = vec_madd(a, b, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } typedef __vector unsigned char VB; static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } struct Tf_00db6ddc { hkV_00db6ddc c0, c1, c2, c3; Tf_00db6ddc() {} hkV_00db6ddc& col(int i) { return (&c0)[i]; } const hkV_00db6ddc& col(int i) const { return (&c0)[i]; } Tf_00db6ddc(const Tf_00db6ddc& o) { hkV_00db6ddc* d = &c0; const hkV_00db6ddc* s = &o.c0; hkV_00db6ddc x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; } }; static inline void tp(hkV_00db6ddc& o, const Tf_00db6ddc& t, const hkV_00db6ddc& p) { V4 x = vec_splat(p.q, 0), y = vec_splat(p.q, 1), z = vec_splat(p.q, 2); x = vec_madd(x, t.col(0).q, t.col(3).q); y = vec_madd(y, t.col(1).q, x); o.q = vec_madd(z, t.col(2).q, y); } static inline void tps(const Tf_00db6ddc& f, const hkV_00db6ddc* in, int n, hkV_00db6ddc* out) { Tf_00db6ddc t(f); int i = n - 1; do { tp(out[i], t, in[i]); } while (--i >= 0); } struct Cv_00db6ddc { u32 z[4]; float m_16; u32 y[3]; hkV_00db6ddc m_32[3]; }; struct Cd_00db6ddc { const Cv_00db6ddc* m_0; u32 m_4; const Tf_00db6ddc* m_8; const Cd_00db6ddc* m_12; }; struct In_00db6ddc { u32 z[8]; float m_32; }; extern "C" void fn_00edc0a0(const hkV_00db6ddc* c, float ra, const hkV_00db6ddc* t, float rb, void* a, float tol, void* b, void* d);
void f_00db6ddc(const Cd_00db6ddc& a, const Cd_00db6ddc& b, const In_00db6ddc& in, void* x, void* y, void* z) { const Cv_00db6ddc* s = a.m_0; const Cv_00db6ddc* u = b.m_0; hkV_00db6ddc cp[2]; hkV_00db6ddc tr[3]; tps(*a.m_8, &s->m_32[0], 2, cp); tps(*b.m_8, u->m_32, 3, tr); fn_00edc0a0(cp, s->m_16, tr, u->m_16, x, in.m_32, y, z); }
// as ._Z10f_00db6ddcRK11Cd_00db6ddcS1_RK11In_00db6ddcPvS5_S5_ 00db6ddc
