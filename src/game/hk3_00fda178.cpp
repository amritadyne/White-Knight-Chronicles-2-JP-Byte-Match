// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00fda178 { char m_bool; hkBool_00fda178() {} hkBool_00fda178(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00fda178 { int m_finishing; };
struct hkThreadMemory_00fda178 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00fda178* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00fda178 {  virtual ~hkBaseObject_00fda178() {} virtual void __first_virtual(); };
struct hkReferencedObject_00fda178 : hkBaseObject_00fda178 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00fda178() { m_referenceCount = 1; } 
    hkReferencedObject_00fda178(hkFinishLoadedObjectFlag_00fda178) {}
    virtual ~hkReferencedObject_00fda178() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00fda178* b = static_cast<hkReferencedObject_00fda178*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00fda178* b = static_cast<hkReferencedObject_00fda178*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00fda178> struct hkArray_00fda178 { T_00fda178* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00fda178() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00fda178(hkFinishLoadedObjectFlag_00fda178) {}
  ~hkArray_00fda178() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00fda178), 24); }
  T_00fda178& operator[](int i) { return m_data[i]; } const T_00fda178& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00fda178* begin() { return m_data; }
  void pushBack(const T_00fda178& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00fda178)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00fda178 { V4 q; void sn(const hkV_00fda178& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct Pr_00fda178 { u32 a; int b; Pr_00fda178() {} Pr_00fda178(const Pr_00fda178& o) { *(unsigned long long*)this = *(const unsigned long long*)&o; } void operator=(const Pr_00fda178& o) { *(unsigned long long*)this = *(const unsigned long long*)&o; } }; struct B8_00fda178 { unsigned long long a, b; }; struct BA_00fda178 { hkV_00fda178 q; }; 
int f_00fda178(Pr_00fda178* h, const B8_00fda178* s, BA_00fda178* d, u32 k, u32 o, int n) { Pr_00fda178 p; p.a = o & 0x7fffffff; p.b = n; h[k] = p; for (int i = 0; i < n; i++) { union { B8_00fda178 b; V4 q; } u; u.b = s[o + i]; d[o + i].q.q = u.q; } return n * 2 - 2; }
// as ._Z10f_00fda178P11Pr_00fda178PK11B8_00fda178P11BA_00fda178jji 00fda178
