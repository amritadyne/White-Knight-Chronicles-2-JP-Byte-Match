// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fe9560 { char m_bool; hkBool_00fe9560() {} hkBool_00fe9560(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fe9560 { int m_finishing; };
struct hkThreadMemory_00fe9560 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fe9560* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fe9560 { hkBaseObject_00fe9560() { }  hkBaseObject_00fe9560(int) {} virtual ~hkBaseObject_00fe9560() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fe9560 : hkBaseObject_00fe9560 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00fe9560() { m_referenceCount = 1; } 
    hkReferencedObject_00fe9560(hkFinishLoadedObjectFlag_00fe9560) {}
    virtual ~hkReferencedObject_00fe9560() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fe9560* b = static_cast<hkReferencedObject_00fe9560*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fe9560* b = static_cast<hkReferencedObject_00fe9560*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fe9560> struct hkArray_00fe9560 { T_00fe9560* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fe9560() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fe9560(hkFinishLoadedObjectFlag_00fe9560) {}
  ~hkArray_00fe9560() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fe9560), 24); }
  T_00fe9560& operator[](int i) { return m_data[i]; } const T_00fe9560& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fe9560* begin() { return m_data; }
  void pushBack(const T_00fe9560& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fe9560)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00fe9560 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct C2_00fe9560 { union { V4 q; u8 b[16]; } u; hkV_00fe9560 m_16; };
void f_00fe9560(const hkV_00fe9560& v, const hkV_00fe9560& w, C2_00fe9560*& p) { C2_00fe9560* c = p; c->u.q = v.q; c->m_16 = w; c->u.b[3] = 25; p = c + 1; }
// as ._Z10f_00fe9560RK12hkV_00fe9560S1_RP11C2_00fe9560 00fe9560
