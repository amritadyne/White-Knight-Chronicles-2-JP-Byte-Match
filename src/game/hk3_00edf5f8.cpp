// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00edf5f8 { char m_bool; hkBool_00edf5f8() {} hkBool_00edf5f8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00edf5f8 { int m_finishing; };
struct hkThreadMemory_00edf5f8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00edf5f8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00edf5f8 {  virtual ~hkBaseObject_00edf5f8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00edf5f8 : hkBaseObject_00edf5f8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00edf5f8() { m_referenceCount = 1; } 
    hkReferencedObject_00edf5f8(hkFinishLoadedObjectFlag_00edf5f8) {}
    virtual ~hkReferencedObject_00edf5f8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00edf5f8* b = static_cast<hkReferencedObject_00edf5f8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00edf5f8* b = static_cast<hkReferencedObject_00edf5f8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00edf5f8> struct hkArray_00edf5f8 { T_00edf5f8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00edf5f8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00edf5f8(hkFinishLoadedObjectFlag_00edf5f8) {}
  ~hkArray_00edf5f8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00edf5f8), 24); }
  T_00edf5f8& operator[](int i) { return m_data[i]; } const T_00edf5f8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00edf5f8* begin() { return m_data; }
  void pushBack(const T_00edf5f8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00edf5f8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Ba_00edf5f8 : hkReferencedObject_00edf5f8 { u32 z[10]; virtual ~Ba_00edf5f8() __asm__("fn_00e23344"); virtual void b0(); }; struct Mb_00edf5f8 { u32 z[3]; ~Mb_00edf5f8() __asm__("fn_00cb8e40"); }; struct E112_00edf5f8 { u32 z[28]; };
struct AD_00edf5f8 : Ba_00edf5f8 { hkArray_00edf5f8<E112_00edf5f8> m_48; Mb_00edf5f8 m_60; hkReferencedObject_00edf5f8* m_72; virtual ~AD_00edf5f8(); virtual void a0(); };
AD_00edf5f8::~AD_00edf5f8() { delete m_72; }
// as ._ZN11AD_00edf5f8D1Ev 00edf5f8
// as ._ZN11AD_00edf5f8D2Ev 00edf8f4
