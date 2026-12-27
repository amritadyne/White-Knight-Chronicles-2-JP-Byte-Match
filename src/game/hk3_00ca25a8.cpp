// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca25a8 { char m_bool; hkBool_00ca25a8() {} hkBool_00ca25a8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca25a8 { int m_finishing; };
struct hkThreadMemory_00ca25a8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca25a8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca25a8 {  virtual ~hkBaseObject_00ca25a8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca25a8 : hkBaseObject_00ca25a8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca25a8() { m_referenceCount = 1; } 
    hkReferencedObject_00ca25a8(hkFinishLoadedObjectFlag_00ca25a8) {}
    virtual ~hkReferencedObject_00ca25a8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca25a8* b = static_cast<hkReferencedObject_00ca25a8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca25a8* b = static_cast<hkReferencedObject_00ca25a8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
extern "C" void fn_00c86700(void* a, int n, int s);
template <class T_00ca25a8> struct hkArray_00ca25a8 { T_00ca25a8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca25a8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca25a8(hkFinishLoadedObjectFlag_00ca25a8) {}
  ~hkArray_00ca25a8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca25a8), 24); }
  T_00ca25a8& operator[](int i) { return m_data[i]; } const T_00ca25a8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca25a8* begin() { return m_data; }
  void pushBack(const T_00ca25a8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca25a8)); m_data[m_size] = t; m_size++; }
  void reserve(int n) { int c = m_capacityAndFlags & 0x3fffffff; if (c < n) fn_00c86700(this, 2 * c > n ? 2 * c : n, sizeof(T_00ca25a8)); }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SW_00ca25a8 : hkReferencedObject_00ca25a8 { virtual void w0(); }; struct ASW_00ca25a8 : SW_00ca25a8 { hkArray_00ca25a8<char>* m_a; int m_o; int m_n; ASW_00ca25a8(hkArray_00ca25a8<char>* a, int n) : m_a(a), m_o(a->m_size), m_n(n) { m_a->reserve(m_a->m_size + 1); (*m_a)[m_a->m_size] = 0; } virtual void w1(); };
struct OS_00ca25a8 : hkReferencedObject_00ca25a8 { hkReferencedObject_00ca25a8* m_w; OS_00ca25a8(hkArray_00ca25a8<char>& a); virtual void o0(); };
OS_00ca25a8::OS_00ca25a8(hkArray_00ca25a8<char>& a) { m_w = new ASW_00ca25a8(&a, 1); }
// as ._ZN11OS_00ca25a8C1ER16hkArray_00ca25a8IcE 00ca25a8
// as ._ZN11OS_00ca25a8C2ER16hkArray_00ca25a8IcE 00ca281c
