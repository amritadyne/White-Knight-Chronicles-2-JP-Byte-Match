// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d21c40 { char m_bool; hkBool_00d21c40() {} hkBool_00d21c40(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d21c40 { int m_finishing; };
struct hkThreadMemory_00d21c40 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d21c40* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d21c40 {  virtual ~hkBaseObject_00d21c40() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d21c40 : hkBaseObject_00d21c40 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d21c40() { m_referenceCount = 1; } 
    hkReferencedObject_00d21c40(hkFinishLoadedObjectFlag_00d21c40) {}
    virtual ~hkReferencedObject_00d21c40() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d21c40* b = static_cast<hkReferencedObject_00d21c40*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d21c40* b = static_cast<hkReferencedObject_00d21c40*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d21c40> struct hkArray_00d21c40 { T_00d21c40* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d21c40() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d21c40(hkFinishLoadedObjectFlag_00d21c40) {}
  ~hkArray_00d21c40() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d21c40), 24); }
  T_00d21c40& operator[](int i) { return m_data[i]; } const T_00d21c40& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d21c40* begin() { return m_data; }
  void pushBack(const T_00d21c40& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d21c40)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" { int fn_00c86adc(const char*); void fn_00c86fcc(char* d, const char* s); } struct Ca_00d21c40 { char* d; int n; int c; void rr(int n, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (o < k) { const int c2 = o * 2; rr(k < c2 ? c2 : k, 1); } } }; struct Ss_00d21c40 : Ca_00d21c40 { void st(const char* t) { const int n = fn_00c86adc(t) + 1; rv(n); this->n = n; fn_00c86fcc(d, t); } }; struct SB_00d21c40 { u32 z[3]; Ss_00d21c40 m_12; }; struct Sc_00d21c40 { u32 z[3]; Ss_00d21c40 m_12; void s(const char* t); };
void Sc_00d21c40::s(const char* t) { m_12.st(t); }
// as ._ZN11Sc_00d21c401sEPKc 00d21c40
