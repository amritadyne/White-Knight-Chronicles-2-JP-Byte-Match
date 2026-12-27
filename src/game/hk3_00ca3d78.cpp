// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ca3d78 { char m_bool; hkBool_00ca3d78() {} hkBool_00ca3d78(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca3d78 { int m_finishing; };
struct hkThreadMemory_00ca3d78 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca3d78* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca3d78 {  virtual ~hkBaseObject_00ca3d78() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca3d78 : hkBaseObject_00ca3d78 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca3d78() { m_referenceCount = 1; } 
    hkReferencedObject_00ca3d78(hkFinishLoadedObjectFlag_00ca3d78) {}
    virtual ~hkReferencedObject_00ca3d78() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca3d78* b = static_cast<hkReferencedObject_00ca3d78*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca3d78* b = static_cast<hkReferencedObject_00ca3d78*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca3d78> struct hkArray_00ca3d78 { T_00ca3d78* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca3d78() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca3d78(hkFinishLoadedObjectFlag_00ca3d78) {}
  ~hkArray_00ca3d78() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca3d78), 24); }
  T_00ca3d78& operator[](int i) { return m_data[i]; } const T_00ca3d78& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca3d78* begin() { return m_data; }
  void pushBack(const T_00ca3d78& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca3d78)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Al_00ca3d78 { virtual void a0(); virtual void fr(void* p); }; struct SR_00ca3d78 : hkReferencedObject_00ca3d78 { virtual ~SR_00ca3d78() {} virtual void s0(); }; struct BS_00ca3d78 : SR_00ca3d78 { hkReferencedObject_00ca3d78* m_8; char* m_12; virtual ~BS_00ca3d78(); virtual void s0(); };
BS_00ca3d78::~BS_00ca3d78() { m_8->removeReference(); ((Al_00ca3d78*)TM)->fr(m_12); }
// as ._ZN11BS_00ca3d78D0Ev 00ca3d78
