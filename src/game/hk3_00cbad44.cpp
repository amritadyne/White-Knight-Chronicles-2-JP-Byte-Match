// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cbad44 { char m_bool; hkBool_00cbad44() {} hkBool_00cbad44(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cbad44 { int m_finishing; };
struct hkThreadMemory_00cbad44 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cbad44* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cbad44 {  virtual ~hkBaseObject_00cbad44() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cbad44 : hkBaseObject_00cbad44 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cbad44() { m_referenceCount = 1; } 
    hkReferencedObject_00cbad44(hkFinishLoadedObjectFlag_00cbad44) {}
    virtual ~hkReferencedObject_00cbad44() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cbad44* b = static_cast<hkReferencedObject_00cbad44*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cbad44* b = static_cast<hkReferencedObject_00cbad44*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cbad44> struct hkArray_00cbad44 { T_00cbad44* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cbad44() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cbad44(hkFinishLoadedObjectFlag_00cbad44) {}
  ~hkArray_00cbad44() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cbad44), 24); }
  T_00cbad44& operator[](int i) { return m_data[i]; } const T_00cbad44& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cbad44* begin() { return m_data; }
  void pushBack(const T_00cbad44& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cbad44)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Cl_00cbad44 { hkBool_00cbad44 hv() const __asm__("fn_00c931ac"); }; struct Wr_00cbad44 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void a(const char* n, const void* p, int k, int j); virtual void b(const Cl_00cbad44* c, const char* n, const void* p); };
void f_00cbad44(const void* p, const Cl_00cbad44& c, Wr_00cbad44& w) { if (p) { if (c.hv()) w.a(0, p, 1, 1); else w.b(&c, 0, p); } }
// as ._Z10f_00cbad44PKvRK11Cl_00cbad44R11Wr_00cbad44 00cbad44
