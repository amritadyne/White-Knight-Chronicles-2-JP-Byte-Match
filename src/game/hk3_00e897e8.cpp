// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e897e8 { char m_bool; hkBool_00e897e8() {} hkBool_00e897e8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e897e8 { int m_finishing; };
struct hkThreadMemory_00e897e8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e897e8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e897e8 {  virtual ~hkBaseObject_00e897e8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e897e8 : hkBaseObject_00e897e8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e897e8() { m_referenceCount = 1; } 
    hkReferencedObject_00e897e8(hkFinishLoadedObjectFlag_00e897e8) {}
    virtual ~hkReferencedObject_00e897e8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e897e8* b = static_cast<hkReferencedObject_00e897e8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e897e8* b = static_cast<hkReferencedObject_00e897e8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e897e8> struct hkArray_00e897e8 { T_00e897e8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e897e8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e897e8(hkFinishLoadedObjectFlag_00e897e8) {}
  ~hkArray_00e897e8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e897e8), 24); }
  T_00e897e8& operator[](int i) { return m_data[i]; } const T_00e897e8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e897e8* begin() { return m_data; }
  void pushBack(const T_00e897e8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e897e8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Tx_00e897e8 { void fr(void* p) __asm__("fn_00c90708"); }; struct hkV_00e897e8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct D_00e88398_00e897e8 : hkReferencedObject_00e897e8 { u32 z[38]; virtual ~D_00e88398_00e897e8(); }; struct Nd_00e897e8 { u32 m_0; hkArray_00e897e8<u16> m_4; }; struct Ax_00e897e8 { hkArray_00e897e8<u32> a; }; struct A3_00e897e8 : D_00e88398_00e897e8 { hkArray_00e897e8<hkV_00e897e8> m_160; Ax_00e897e8 m_172[3]; int m_208; u32 m_212; Nd_00e897e8* m_216;  void operator delete(void* p) { hkReferencedObject_00e897e8* b = static_cast<hkReferencedObject_00e897e8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 34); }  virtual ~A3_00e897e8(); };
A3_00e897e8::~A3_00e897e8() { for (int i = 0; i < m_208; i++) m_216[i].~Nd_00e897e8(); ((Tx_00e897e8*)TM)->fr(m_216); }
// as ._ZN11A3_00e897e8D0Ev 00e897e8
