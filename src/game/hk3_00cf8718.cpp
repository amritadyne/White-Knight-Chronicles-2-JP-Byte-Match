// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cf8718 { char m_bool; hkBool_00cf8718() {} hkBool_00cf8718(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cf8718 { int m_finishing; };
struct hkThreadMemory_00cf8718 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cf8718* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cf8718 {  virtual ~hkBaseObject_00cf8718() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cf8718 : hkBaseObject_00cf8718 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cf8718() { m_referenceCount = 1; } 
    hkReferencedObject_00cf8718(hkFinishLoadedObjectFlag_00cf8718) {}
    virtual ~hkReferencedObject_00cf8718() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cf8718* b = static_cast<hkReferencedObject_00cf8718*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cf8718* b = static_cast<hkReferencedObject_00cf8718*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cf8718> struct hkArray_00cf8718 { T_00cf8718* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cf8718() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cf8718(hkFinishLoadedObjectFlag_00cf8718) {}
  ~hkArray_00cf8718() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cf8718), 24); }
  T_00cf8718& operator[](int i) { return m_data[i]; } const T_00cf8718& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cf8718* begin() { return m_data; }
  void pushBack(const T_00cf8718& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cf8718)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Hd_00cf8718 { u32 a, b; Hd_00cf8718(const void* r, const char* n) __asm__("fn_00cd8a30"); hkBool_00cf8718 ok() const __asm__("fn_00cd86b4"); void* p() const __asm__("fn_00cd86d8"); const void* t() const __asm__("fn_00cd88ac"); }; extern "C" { int fn_00c94bcc(const void*); void fn_00c86d2c(void* d, const void* s, int n); } 
void f_00cf8718(const void* r, const char* a, const void* q, const char* b) { Hd_00cf8718 x(r, a); Hd_00cf8718 y(q, b); if (x.ok() && y.ok()) { fn_00c86d2c(y.p(), x.p(), fn_00c94bcc(y.t())); } }
// as ._Z10f_00cf8718PKvPKcS0_S2_ 00cf8718
