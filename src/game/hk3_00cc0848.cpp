// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cc0848 { char m_bool; hkBool_00cc0848() {} hkBool_00cc0848(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cc0848 { int m_finishing; };
struct hkThreadMemory_00cc0848 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cc0848* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cc0848 {  virtual ~hkBaseObject_00cc0848() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cc0848 : hkBaseObject_00cc0848 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cc0848() { m_referenceCount = 1; } 
    hkReferencedObject_00cc0848(hkFinishLoadedObjectFlag_00cc0848) {}
    virtual ~hkReferencedObject_00cc0848() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cc0848* b = static_cast<hkReferencedObject_00cc0848*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cc0848* b = static_cast<hkReferencedObject_00cc0848*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cc0848> struct hkArray_00cc0848 { T_00cc0848* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cc0848() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cc0848(hkFinishLoadedObjectFlag_00cc0848) {}
  ~hkArray_00cc0848() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cc0848), 24); }
  T_00cc0848& operator[](int i) { return m_data[i]; } const T_00cc0848& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cc0848* begin() { return m_data; }
  void pushBack(const T_00cc0848& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cc0848)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00cc0848 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00cc0848 { hkV_00cc0848 c[4]; };extern "C" hkBool_00cc0848 fn_00c8df28(const hkV_00cc0848& v);
hkBool_00cc0848 f_00cc0848(const Tf_00cc0848& t) { return fn_00c8df28(t.c[0]) && fn_00c8df28(t.c[1]) && fn_00c8df28(t.c[2]); }
// as ._Z10f_00cc0848RK11Tf_00cc0848 00cc0848
