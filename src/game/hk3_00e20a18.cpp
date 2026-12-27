// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e20a18 { char m_bool; hkBool_00e20a18() {} hkBool_00e20a18(bool b) { m_bool = b; }  operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e20a18 { int m_finishing; };
struct hkThreadMemory_00e20a18 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e20a18* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e20a18 {  virtual ~hkBaseObject_00e20a18() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e20a18 : hkBaseObject_00e20a18 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e20a18() { m_referenceCount = 1; } 
    hkReferencedObject_00e20a18(hkFinishLoadedObjectFlag_00e20a18) {}
    virtual ~hkReferencedObject_00e20a18() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e20a18* b = static_cast<hkReferencedObject_00e20a18*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e20a18* b = static_cast<hkReferencedObject_00e20a18*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e20a18> struct hkArray_00e20a18 { T_00e20a18* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e20a18() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e20a18(hkFinishLoadedObjectFlag_00e20a18) {}
  ~hkArray_00e20a18() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e20a18), 24); }
  T_00e20a18& operator[](int i) { return m_data[i]; } const T_00e20a18& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e20a18* begin() { return m_data; }
  void pushBack(const T_00e20a18& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e20a18)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct La_00e20a18 { virtual ~La_00e20a18() {} virtual void a0(); virtual void a1(); }; struct Lb_00e20a18 { virtual ~Lb_00e20a18() {} virtual void b0(); virtual void b1(); }; struct Lc_00e20a18 { virtual ~Lc_00e20a18() {} virtual void c0(); };
struct BB_00e20a18 : hkReferencedObject_00e20a18, La_00e20a18, Lb_00e20a18, Lc_00e20a18 { int m_20; hkReferencedObject_00e20a18* m_ph[6]; int m_48, m_52; hkArray_00e20a18<void*> m_a; virtual ~BB_00e20a18(); virtual void q0(); virtual void q1(); virtual void q2(); virtual void q3(); virtual void q4(); virtual void q5(); };
BB_00e20a18::~BB_00e20a18() { for (int i = 0; i < 6; i++) { if (m_ph[i]) { m_ph[i]->removeReference(); m_ph[i] = 0; } } }
// as ._ZN11BB_00e20a18D1Ev 00e20a18
// as ._ZN11BB_00e20a18D2Ev 00e20b80
