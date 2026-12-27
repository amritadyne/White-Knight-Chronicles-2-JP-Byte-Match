// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c8a51c { char m_bool; hkBool_00c8a51c() {} hkBool_00c8a51c(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c8a51c { int m_finishing; };
struct hkThreadMemory_00c8a51c { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c8a51c* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c8a51c {  virtual ~hkBaseObject_00c8a51c() ; virtual void __first_virtual(); };
struct hkReferencedObject_00c8a51c : hkBaseObject_00c8a51c {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c8a51c() { m_referenceCount = 1; } hkReferencedObject_00c8a51c(const hkReferencedObject_00c8a51c&) { m_referenceCount = 1; }
    hkReferencedObject_00c8a51c(hkFinishLoadedObjectFlag_00c8a51c) {}
    virtual ~hkReferencedObject_00c8a51c() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c8a51c* b = static_cast<hkReferencedObject_00c8a51c*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c8a51c* b = static_cast<hkReferencedObject_00c8a51c*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c8a51c> struct hkArray_00c8a51c { T_00c8a51c* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c8a51c() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c8a51c(hkFinishLoadedObjectFlag_00c8a51c) {}
  ~hkArray_00c8a51c() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c8a51c), 24); }
  T_00c8a51c& operator[](int i) { return m_data[i]; } const T_00c8a51c& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c8a51c* begin() { return m_data; }
  void pushBack(const T_00c8a51c& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c8a51c)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Tf_00c8a51c { float m_f; float y[15]; const float& g(int i) const { return (&m_f)[i]; } hkBool_00c8a51c o() const; }; static inline bool fi(const float& f) { return ((*(const int*)&f) & 0x7f800000) != 0x7f800000; }
hkBool_00c8a51c Tf_00c8a51c::o() const {  for (int i = 0; i < 12; i++) { if (i == 3 || i == 11) continue; if (!fi(g(i))) return false; } return true; }
// as ._ZNK11Tf_00c8a51c1oEv 00c8a51c
