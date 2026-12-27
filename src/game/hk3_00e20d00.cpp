// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e20d00 { char m_bool; hkBool_00e20d00() {} hkBool_00e20d00(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e20d00 { int m_finishing; };
struct hkThreadMemory_00e20d00 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e20d00* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e20d00 {  virtual ~hkBaseObject_00e20d00() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e20d00 : hkBaseObject_00e20d00 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e20d00() { m_referenceCount = 1; } 
    hkReferencedObject_00e20d00(hkFinishLoadedObjectFlag_00e20d00) {}
    virtual ~hkReferencedObject_00e20d00() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e20d00* b = static_cast<hkReferencedObject_00e20d00*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e20d00* b = static_cast<hkReferencedObject_00e20d00*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e20d00> struct hkArray_00e20d00 { T_00e20d00* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e20d00() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e20d00(hkFinishLoadedObjectFlag_00e20d00) {}
  ~hkArray_00e20d00() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e20d00), 24); }
  T_00e20d00& operator[](int i) { return m_data[i]; } const T_00e20d00& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e20d00* begin() { return m_data; }
  void pushBack(const T_00e20d00& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e20d00)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Rr_00e20d00 { void rr() __asm__("fn_00c922e8"); }; struct L1_00e20d00 { virtual ~L1_00e20d00() {} virtual void a1(); virtual void b1(); }; struct L2_00e20d00 { virtual ~L2_00e20d00() {} virtual void a2(); virtual void b2(); }; struct L3_00e20d00 { virtual ~L3_00e20d00() {} virtual void a3(); }; struct BB_00e20d00 : hkReferencedObject_00e20d00, L1_00e20d00, L2_00e20d00, L3_00e20d00 { u32 m_20; Rr_00e20d00* m_24[6]; u32 m_48, m_52; hkArray_00e20d00<void*> m_56; virtual ~BB_00e20d00(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); void operator delete(void* p) { hkReferencedObject_00e20d00* b = static_cast<hkReferencedObject_00e20d00*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 13); }  };
BB_00e20d00::~BB_00e20d00() { for (int i = 0; i < 6; i++) { if (m_24[i]) { m_24[i]->rr(); m_24[i] = 0; } } }
// as ._ZN11BB_00e20d00D0Ev 00e20d00
