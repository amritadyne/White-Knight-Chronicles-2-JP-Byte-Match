// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00df6268 { char m_bool; hkBool_00df6268() {} hkBool_00df6268(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00df6268 { int m_finishing; };
struct hkThreadMemory_00df6268 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00df6268* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00df6268 {  virtual ~hkBaseObject_00df6268() {} virtual void __first_virtual(); };
struct hkReferencedObject_00df6268 : hkBaseObject_00df6268 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00df6268() { m_referenceCount = 1; } 
    hkReferencedObject_00df6268(hkFinishLoadedObjectFlag_00df6268) {}
    virtual ~hkReferencedObject_00df6268() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00df6268* b = static_cast<hkReferencedObject_00df6268*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00df6268* b = static_cast<hkReferencedObject_00df6268*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00df6268> struct hkArray_00df6268 { T_00df6268* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00df6268() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00df6268(hkFinishLoadedObjectFlag_00df6268) {}
  ~hkArray_00df6268() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00df6268), 24); }
  T_00df6268& operator[](int i) { return m_data[i]; } const T_00df6268& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00df6268* begin() { return m_data; }
  void pushBack(const T_00df6268& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00df6268)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SmA_00df6268 { void** d; u16 n; u16 c; ~SmA_00df6268() { if ((c & 0x8000) == 0) TM->deallocateChunk(d, (c & 0x3fff) * 4, 24); } }; struct SB_00df6268 { SmA_00df6268 a; }; struct SX_00df6268 : SB_00df6268 { SmA_00df6268 b; }; struct SL_00df6268 : SX_00df6268 {  ~SL_00df6268(); };
SL_00df6268::~SL_00df6268() {}
// as ._ZN11SL_00df6268D1Ev 00df6268
