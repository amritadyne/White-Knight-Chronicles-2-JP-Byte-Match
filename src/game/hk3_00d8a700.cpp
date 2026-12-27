// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d8a700 { char m_bool; hkBool_00d8a700() {} hkBool_00d8a700(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d8a700 { int m_finishing; };
struct hkThreadMemory_00d8a700 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d8a700* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d8a700 {  virtual ~hkBaseObject_00d8a700() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d8a700 : hkBaseObject_00d8a700 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d8a700() { m_referenceCount = 1; } 
    hkReferencedObject_00d8a700(hkFinishLoadedObjectFlag_00d8a700) {}
    virtual ~hkReferencedObject_00d8a700() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d8a700* b = static_cast<hkReferencedObject_00d8a700*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d8a700* b = static_cast<hkReferencedObject_00d8a700*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d8a700> struct hkArray_00d8a700 { T_00d8a700* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d8a700() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d8a700(hkFinishLoadedObjectFlag_00d8a700) {}
  ~hkArray_00d8a700() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d8a700), 24); }
  T_00d8a700& operator[](int i) { return m_data[i]; } const T_00d8a700& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d8a700* begin() { return m_data; }
  void pushBack(const T_00d8a700& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d8a700)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d8a700 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
union Iq_00d8a700 { V4 q; __vector signed int s; __vector unsigned int k; int i[4]; u32 u[4]; float f[4]; }; extern const __vector signed int g_01217270; struct BS_00d8a700 { hkV_00d8a700 z[2]; hkV_00d8a700 m_32; void g(const hkV_00d8a700& d, hkV_00d8a700& o) const; };
void BS_00d8a700::g(const hkV_00d8a700& d, hkV_00d8a700& o) const { hkV_00d8a700 v; v.q = m_32.q; for (int i = 0; i < 4; i++) *(u32*)&v(i) ^= *(const u32*)&d(i) & 0x80000000; const V4 z = {0,0,0,0}; Iq_00d8a700 s, t; t.q = v.q; const __vector signed int zi = {0,0,0,0}; s.s = vec_sums(vec_and((__vector signed int)vec_cmpgt(z, v.q), g_01217270), zi); t.i[3] = (s.i[3] & 14) | 0x3f000000; o.q = t.q; }
// as ._ZNK11BS_00d8a7001gERK12hkV_00d8a700RS0_ 00d8a700
