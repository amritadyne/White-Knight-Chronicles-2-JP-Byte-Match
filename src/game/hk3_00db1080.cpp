// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00db1080 { char m_bool; hkBool_00db1080() {} hkBool_00db1080(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00db1080 { int m_finishing; };
struct hkThreadMemory_00db1080 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00db1080* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00db1080 {  virtual ~hkBaseObject_00db1080() {} virtual void __first_virtual(); };
struct hkReferencedObject_00db1080 : hkBaseObject_00db1080 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00db1080() { m_referenceCount = 1; } 
    hkReferencedObject_00db1080(hkFinishLoadedObjectFlag_00db1080) {}
    virtual ~hkReferencedObject_00db1080() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db1080* b = static_cast<hkReferencedObject_00db1080*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00db1080* b = static_cast<hkReferencedObject_00db1080*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00db1080> struct hkArray_00db1080 { T_00db1080* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00db1080() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00db1080(hkFinishLoadedObjectFlag_00db1080) {}
  ~hkArray_00db1080() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00db1080), 24); }
  T_00db1080& operator[](int i) { return m_data[i]; } const T_00db1080& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00db1080* begin() { return m_data; }
  void pushBack(const T_00db1080& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00db1080)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00db1080 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct VN_00db1080 : hkV_00db1080 { void ng(const hkV_00db1080& a) { const V4 z = {0,0,0,0}; q = vec_sub(z, a.q); } }; struct PC_00db1080 { float m_4; PC_00db1080() { m_4 = 3.40282e+38f; } virtual ~PC_00db1080() {  } virtual void ad(const void* p); virtual void rs() { m_4 = 3.40282e+38f; } }; struct Cc_00db1080 : PC_00db1080 { hkV_00db1080 m_16; PC_00db1080& m_32; Cc_00db1080(const hkV_00db1080& v, PC_00db1080& c) : m_16(v), m_32(c) {  } virtual void ad(const void* p);  }; struct Ib_00db1080 { u32 a[8]; }; struct In_00db1080 : Ib_00db1080 { u32 z[28]; VN_00db1080 m_144; float m_160, m_164, m_168; }; struct Bo_00db1080; extern "C" void fn_00da58d0(const Bo_00db1080& a, const Bo_00db1080& b, const In_00db1080& i, PC_00db1080& c, PC_00db1080* s); struct Ag_00db1080 { void lc(const Bo_00db1080& a, const Bo_00db1080& b, const In_00db1080& i, PC_00db1080& c, PC_00db1080* s); };
void Ag_00db1080::lc(const Bo_00db1080& a, const Bo_00db1080& b, const In_00db1080& i, PC_00db1080& c, PC_00db1080* s) { In_00db1080 t(i); const hkV_00db1080& p = i.m_144; t.m_144.ng(p); Cc_00db1080 f(p, c); if (s) { Cc_00db1080 g(p, *s); fn_00da58d0(b, a, t, f, &g); } else { fn_00da58d0(b, a, t, f, 0); } }
// as ._ZN11Ag_00db10802lcERK11Bo_00db1080S2_RK11In_00db1080R11PC_00db1080PS6_ 00db1080
