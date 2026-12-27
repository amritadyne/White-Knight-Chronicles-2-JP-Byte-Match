// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00db0eec { char m_bool; hkBool_00db0eec() {} hkBool_00db0eec(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00db0eec { int m_finishing; };
struct hkThreadMemory_00db0eec { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00db0eec* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00db0eec {  virtual ~hkBaseObject_00db0eec() {} virtual void __first_virtual(); };
struct hkReferencedObject_00db0eec : hkBaseObject_00db0eec {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00db0eec() { m_referenceCount = 1; } 
    hkReferencedObject_00db0eec(hkFinishLoadedObjectFlag_00db0eec) {}
    virtual ~hkReferencedObject_00db0eec() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00db0eec* b = static_cast<hkReferencedObject_00db0eec*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00db0eec* b = static_cast<hkReferencedObject_00db0eec*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00db0eec> struct hkArray_00db0eec { T_00db0eec* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00db0eec() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00db0eec(hkFinishLoadedObjectFlag_00db0eec) {}
  ~hkArray_00db0eec() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00db0eec), 24); }
  T_00db0eec& operator[](int i) { return m_data[i]; } const T_00db0eec& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00db0eec* begin() { return m_data; }
  void pushBack(const T_00db0eec& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00db0eec)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00db0eec { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct VN_00db0eec : hkV_00db0eec { void ng(const hkV_00db0eec& a) { const V4 z = {0,0,0,0}; q = vec_sub(z, a.q); } }; struct PC_00db0eec { float m_4; PC_00db0eec() { m_4 = 3.40282e+38f; } virtual ~PC_00db0eec() {  } virtual void ad(const void* p); virtual void rs() { m_4 = 3.40282e+38f; } }; struct Cc_00db0eec : PC_00db0eec { hkV_00db0eec m_16; PC_00db0eec& m_32; Cc_00db0eec(const hkV_00db0eec& v, PC_00db0eec& c) : m_16(v), m_32(c) {  } virtual void ad(const void* p);  }; struct Ib_00db0eec { u32 a[8]; }; struct In_00db0eec : Ib_00db0eec { u32 z[28]; VN_00db0eec m_144; float m_160, m_164, m_168; }; struct Bo_00db0eec; extern "C" void fn_00db3de8(struct Ag_00db0eec& t, const Bo_00db0eec& a, const Bo_00db0eec& b, const In_00db0eec& i, PC_00db0eec& c, PC_00db0eec* s); struct Ag_00db0eec { void lc(const Bo_00db0eec& a, const Bo_00db0eec& b, const In_00db0eec& i, PC_00db0eec& c, PC_00db0eec* s); };
void Ag_00db0eec::lc(const Bo_00db0eec& a, const Bo_00db0eec& b, const In_00db0eec& i, PC_00db0eec& c, PC_00db0eec* s) { In_00db0eec t(i); const hkV_00db0eec& p = i.m_144; t.m_144.ng(p); Cc_00db0eec f(p, c); if (s) { Cc_00db0eec g(p, *s); fn_00db3de8(*this, b, a, t, f, &g); } else { fn_00db3de8(*this, b, a, t, f, 0); } }
// as ._ZN11Ag_00db0eec2lcERK11Bo_00db0eecS2_RK11In_00db0eecR11PC_00db0eecPS6_ 00db0eec
