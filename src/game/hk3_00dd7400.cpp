// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd7400 { char m_bool; hkBool_00dd7400() {} hkBool_00dd7400(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd7400 { int m_finishing; };
struct hkThreadMemory_00dd7400 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd7400* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd7400 {  virtual ~hkBaseObject_00dd7400() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd7400 : hkBaseObject_00dd7400 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dd7400() { m_referenceCount = 1; } 
    hkReferencedObject_00dd7400(hkFinishLoadedObjectFlag_00dd7400) {}
    virtual ~hkReferencedObject_00dd7400() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd7400* b = static_cast<hkReferencedObject_00dd7400*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd7400* b = static_cast<hkReferencedObject_00dd7400*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd7400> struct hkArray_00dd7400 { T_00dd7400* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd7400() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd7400(hkFinishLoadedObjectFlag_00dd7400) {}
  ~hkArray_00dd7400() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd7400), 24); }
  T_00dd7400& operator[](int i) { return m_data[i]; } const T_00dd7400& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd7400* begin() { return m_data; }
  void pushBack(const T_00dd7400& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd7400)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dd7400 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct T12_00dd7400 { u32 a, b, c; }; struct Ms_00dd7400 : hkReferencedObject_00dd7400 { hkArray_00dd7400<hkV_00dd7400> m_8; hkArray_00dd7400<u8> m_20; hkArray_00dd7400<u16> m_32; hkArray_00dd7400<u32> m_44; hkArray_00dd7400<u8> m_56; hkArray_00dd7400<T12_00dd7400> m_68; hkArray_00dd7400<u16> m_80;  void operator delete(void* p) { hkReferencedObject_00dd7400* b = static_cast<hkReferencedObject_00dd7400*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 38); }  virtual ~Ms_00dd7400(); };
Ms_00dd7400::~Ms_00dd7400() { }
// as ._ZN11Ms_00dd7400D0Ev 00dd7400
