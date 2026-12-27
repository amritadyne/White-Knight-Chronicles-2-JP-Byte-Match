// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fe9538 { char m_bool; hkBool_00fe9538() {} hkBool_00fe9538(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fe9538 { int m_finishing; };
struct hkThreadMemory_00fe9538 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fe9538* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fe9538 {  virtual ~hkBaseObject_00fe9538() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fe9538 : hkBaseObject_00fe9538 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fe9538() { m_referenceCount = 1; } 
    hkReferencedObject_00fe9538(hkFinishLoadedObjectFlag_00fe9538) {}
    virtual ~hkReferencedObject_00fe9538() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fe9538* b = static_cast<hkReferencedObject_00fe9538*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fe9538* b = static_cast<hkReferencedObject_00fe9538*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fe9538> struct hkArray_00fe9538 { T_00fe9538* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fe9538() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fe9538(hkFinishLoadedObjectFlag_00fe9538) {}
  ~hkArray_00fe9538() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fe9538), 24); }
  T_00fe9538& operator[](int i) { return m_data[i]; } const T_00fe9538& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fe9538* begin() { return m_data; }
  void pushBack(const T_00fe9538& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fe9538)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00fe9538 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct C2_00fe9538 { union { V4 q; u8 b[16]; } u; int m_16; u32 z[3]; };
void f_00fe9538(const hkV_00fe9538& v, int k, C2_00fe9538*& p) { C2_00fe9538* c = p; c->u.q = v.q; c->u.b[3] = 26; c->m_16 = k; p = c + 1; }
// as ._Z10f_00fe9538RK12hkV_00fe9538iRP11C2_00fe9538 00fe9538
