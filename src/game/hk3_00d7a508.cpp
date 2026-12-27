// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d7a508 { char m_bool; hkBool_00d7a508() {} hkBool_00d7a508(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d7a508 { int m_finishing; };
struct hkThreadMemory_00d7a508 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d7a508* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d7a508 { hkBaseObject_00d7a508() {} virtual ~hkBaseObject_00d7a508() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d7a508 : hkBaseObject_00d7a508 {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d7a508() { m_referenceCount = 1; } hkReferencedObject_00d7a508(const hkReferencedObject_00d7a508&) { m_referenceCount = 1; }
    hkReferencedObject_00d7a508(hkFinishLoadedObjectFlag_00d7a508) {}
    virtual ~hkReferencedObject_00d7a508() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d7a508* b = static_cast<hkReferencedObject_00d7a508*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d7a508* b = static_cast<hkReferencedObject_00d7a508*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d7a508> struct hkArray_00d7a508 { T_00d7a508* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d7a508() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d7a508(hkFinishLoadedObjectFlag_00d7a508) {}
  ~hkArray_00d7a508() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d7a508), 24); }
  T_00d7a508& operator[](int i) { return m_data[i]; } const T_00d7a508& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d7a508* begin() { return m_data; }
  void pushBack(const T_00d7a508& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d7a508)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ro_00d7a508 : hkReferencedObject_00d7a508 { void rr() __asm__("fn_00c922e8"); void ar() __asm__("fn_00c91ca4"); }; struct Tx_00d7a508 { void fr(void* p) __asm__("fn_00c90708"); }; struct E8_00d7a508 { u32 a, b; }; struct CD_00d7a508 : hkReferencedObject_00d7a508 { u32 z; Ro_00d7a508* m_12[8][8]; u32 y[1830]; hkArray_00d7a508<E8_00d7a508> m_7588; void* m_7600; void* m_7604; void* m_7608; void* m_7612; virtual ~CD_00d7a508(); };
CD_00d7a508::~CD_00d7a508() { if (m_7600) { ((Tx_00d7a508*)TM)->fr(m_7600); ((Tx_00d7a508*)TM)->fr(m_7604); ((Tx_00d7a508*)TM)->fr(m_7608); ((Tx_00d7a508*)TM)->fr(m_7612); m_7600 = 0; m_7604 = 0; m_7608 = 0; m_7612 = 0; } for (int i = 0; i < 8; i++) { for (int j = 0; j < 8; j++) { if (m_12[i][j]) m_12[i][j]->rr(); } } }
// as ._ZN11CD_00d7a508D1Ev 00d7a508
