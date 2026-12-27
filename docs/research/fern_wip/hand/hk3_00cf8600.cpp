// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cf8600 { char m_bool; hkBool_00cf8600() {} hkBool_00cf8600(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cf8600 { int m_finishing; };
struct hkThreadMemory_00cf8600 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cf8600* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cf8600 {  virtual ~hkBaseObject_00cf8600() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cf8600 : hkBaseObject_00cf8600 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cf8600() { m_referenceCount = 1; } 
    hkReferencedObject_00cf8600(hkFinishLoadedObjectFlag_00cf8600) {}
    virtual ~hkReferencedObject_00cf8600() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cf8600* b = static_cast<hkReferencedObject_00cf8600*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cf8600* b = static_cast<hkReferencedObject_00cf8600*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cf8600> struct hkArray_00cf8600 { T_00cf8600* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cf8600() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cf8600(hkFinishLoadedObjectFlag_00cf8600) {}
  ~hkArray_00cf8600() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cf8600), 24); }
  T_00cf8600& operator[](int i) { return m_data[i]; } const T_00cf8600& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cf8600* begin() { return m_data; }
  void pushBack(const T_00cf8600& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cf8600)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct M1_00cf8600 { const char* m_0; u32 z[3]; u16 m_16, m_18; }; struct SW_00cf8600 { u32 z[6]; SW_00cf8600(void* p, int n, hkBool_00cf8600 b) __asm__("._ZN22hkBufferedStreamWriterC1EPvi6hkBool"); ~SW_00cf8600() __asm__("._ZN22hkBufferedStreamWriterD1Ev"); int sk(int o, int w) __asm__("fn_00ca8654"); }; struct Cl_00cf8600 { int sz() const __asm__("fn_00c92bb8"); int nm() const __asm__("fn_00c92ae0"); const M1_00cf8600& gm(int i) const __asm__("fn_00c92b10"); const M1_00cf8600* mb(const char* n) const __asm__("fn_00c93460"); int gd(int i, SW_00cf8600& w) const __asm__("fn_00c93cb0"); }; struct C2_00cf8600; void f(void* p, C2_00cf8600& o, const Cl_00cf8600& c); struct C2_00cf8600 : Cl_00cf8600 {}; 
void f_00cf8600(void* p, Cl_00cf8600& o, C2_00cf8600& c) { SW_00cf8600 w(p, c.sz(), false); for (int i = 0; i < c.nm(); i++) { const M1_00cf8600& m = c.gm(i); if (o.mb(m.m_0) == 0) { w.sk(m.m_18, 0); c.gd(i, w); } } }
// as ._Z10f_00cf8600PvR11Cl_00cf8600R11C2_00cf8600 00cf8600
