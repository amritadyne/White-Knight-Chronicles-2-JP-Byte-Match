// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d77a80 { char m_bool; hkBool_00d77a80() {} hkBool_00d77a80(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d77a80 { int m_finishing; };
struct hkThreadMemory_00d77a80 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d77a80* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d77a80 {  virtual ~hkBaseObject_00d77a80() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d77a80 : hkBaseObject_00d77a80 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d77a80() { m_referenceCount = 1; } 
    hkReferencedObject_00d77a80(hkFinishLoadedObjectFlag_00d77a80) {}
    virtual ~hkReferencedObject_00d77a80() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d77a80* b = static_cast<hkReferencedObject_00d77a80*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d77a80* b = static_cast<hkReferencedObject_00d77a80*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d77a80> struct hkArray_00d77a80 { T_00d77a80* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d77a80() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d77a80(hkFinishLoadedObjectFlag_00d77a80) {}
  ~hkArray_00d77a80() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d77a80), 24); }
  T_00d77a80& operator[](int i) { return m_data[i]; } const T_00d77a80& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d77a80* begin() { return m_data; }
  void pushBack(const T_00d77a80& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d77a80)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SC_00d77a80 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void ob(const char* n, const void* p, int f); virtual void o5(); void od(const char* n, const void* p) __asm__("fn_00c8e898"); virtual void ar(int c, const char* n, const void* p, int u, int a); }; extern "C" int fn_00cd9adc(int n); template <class T_00d77a80> static inline void sa(SC_00d77a80* c, const char* nm, const hkArray_00d77a80<T_00d77a80>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d77a80)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T_00d77a80), s); } }struct Cd_00d77a80 : hkReferencedObject_00d77a80 { u32 z; void* m_12[8][8]; u8 y[7320]; hkArray_00d77a80<u64> m_7588; void* m_7600; void* m_7604; void* m_7608; void* m_7612; void cs(SC_00d77a80* c) const; }; void Cd_00d77a80::cs(SC_00d77a80* c) const { if (m_7600) { c->od("DebugTable", m_7600); c->od("DebugTable", m_7604); c->od("DebugTable", m_7608); c->od("DebugTable", m_7612); } sa(c, "shapeInheritanceArray", m_7588); for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) c->ob("contactMgrFactory", m_12[i][j], 0); }
// as ._ZNK11Cd_00d77a802csEP11SC_00d77a80 00d77a80
