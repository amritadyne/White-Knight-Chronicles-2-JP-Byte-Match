// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00daebcc { char m_bool; hkBool_00daebcc() {} hkBool_00daebcc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00daebcc { int m_finishing; };
struct hkThreadMemory_00daebcc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00daebcc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00daebcc {  virtual ~hkBaseObject_00daebcc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00daebcc : hkBaseObject_00daebcc {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00daebcc() { m_referenceCount = 1; } 
    hkReferencedObject_00daebcc(hkFinishLoadedObjectFlag_00daebcc) {}
    virtual ~hkReferencedObject_00daebcc() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00daebcc* b = static_cast<hkReferencedObject_00daebcc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00daebcc* b = static_cast<hkReferencedObject_00daebcc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00daebcc> struct hkArray_00daebcc { T_00daebcc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00daebcc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00daebcc(hkFinishLoadedObjectFlag_00daebcc) {}
  ~hkArray_00daebcc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00daebcc), 24); }
  T_00daebcc& operator[](int i) { return m_data[i]; } const T_00daebcc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00daebcc* begin() { return m_data; }
  void pushBack(const T_00daebcc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00daebcc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00daebcc { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct VN_00daebcc : hkV_00daebcc { void ng(const hkV_00daebcc& a) { const V4 z = {0,0,0,0}; q = vec_sub(z, a.q); } }; struct PC_00daebcc { float m_4; PC_00daebcc() { m_4 = 3.40282e+38f; } virtual ~PC_00daebcc() {  } virtual void ad(const void* p); virtual void rs() { m_4 = 3.40282e+38f; } }; struct Cc_00daebcc : PC_00daebcc { hkV_00daebcc m_16; PC_00daebcc& m_32; Cc_00daebcc(const hkV_00daebcc& v, PC_00daebcc& c) : m_16(v), m_32(c) {  } virtual void ad(const void* p);  }; struct Ib_00daebcc { u32 a[8]; }; struct In_00daebcc : Ib_00daebcc { u32 z[28]; VN_00daebcc m_144; float m_160, m_164, m_168; }; struct Bo_00daebcc; extern "C" void fn_00dac3a8(struct Ag_00daebcc& t, const Bo_00daebcc& a, const Bo_00daebcc& b, const In_00daebcc& i, PC_00daebcc& c, PC_00daebcc* s); struct Ag_00daebcc { void lc(const Bo_00daebcc& a, const Bo_00daebcc& b, const In_00daebcc& i, PC_00daebcc& c, PC_00daebcc* s); };
void Ag_00daebcc::lc(const Bo_00daebcc& a, const Bo_00daebcc& b, const In_00daebcc& i, PC_00daebcc& c, PC_00daebcc* s) { In_00daebcc t(i); const hkV_00daebcc& p = i.m_144; t.m_144.ng(p); Cc_00daebcc f(p, c); if (s) { Cc_00daebcc g(p, *s); fn_00dac3a8(*this, b, a, t, f, &g); } else { fn_00dac3a8(*this, b, a, t, f, 0); } }
// as ._ZN11Ag_00daebcc2lcERK11Bo_00daebccS2_RK11In_00daebccR11PC_00daebccPS6_ 00daebcc
