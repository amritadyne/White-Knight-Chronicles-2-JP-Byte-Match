// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cb9a40 { char m_bool; hkBool_00cb9a40() {} hkBool_00cb9a40(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cb9a40 { int m_finishing; };
struct hkThreadMemory_00cb9a40 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cb9a40* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cb9a40 { virtual ~hkBaseObject_00cb9a40() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cb9a40 : hkBaseObject_00cb9a40 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cb9a40() { m_referenceCount = 1; }
    hkReferencedObject_00cb9a40(hkFinishLoadedObjectFlag_00cb9a40) {}
    virtual ~hkReferencedObject_00cb9a40() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cb9a40* b = static_cast<hkReferencedObject_00cb9a40*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cb9a40* b = static_cast<hkReferencedObject_00cb9a40*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cb9a40> struct hkArray_00cb9a40 { T_00cb9a40* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cb9a40() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cb9a40(hkFinishLoadedObjectFlag_00cb9a40) {}
  ~hkArray_00cb9a40() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cb9a40), 24); }
  T_00cb9a40& operator[](int i) { return m_data[i]; } const T_00cb9a40& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cb9a40* begin() { return m_data; }
  void pushBack(const T_00cb9a40& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cb9a40)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct TM3_00cb9a40 { u32 z[9]; int m_max; struct FL_00cb9a40 { void* head; int cnt; void put(void* p) { void** q = (void**)p; cnt++; *q = head; head = q; } } m_free[40]; void full(int row, void* p, int c) __asm__("fn_00c8e590");
 void rel(void* p, int row, int c) { if (m_free[row].cnt >= m_max) full(row, p, c); else m_free[row].put(p); } };
void f_00cb9a40(void* p) { if (p) ((TM3_00cb9a40*)TM)->rel(p, 1, 29); }
// as ._Z10f_00cb9a40Pv 00cb9a40
