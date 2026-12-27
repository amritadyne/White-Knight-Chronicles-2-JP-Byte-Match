// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
extern int pad0_; extern int pad1_; extern int pad2_; extern int pad3_; extern int pad4_; extern int pad5_; extern int pad6_; extern int pad7_; extern int pad8_; extern int pad9_; extern int pad10_; extern int pad11_; extern int pad12_; extern int pad13_; extern int pad14_; extern int pad15_; extern int pad16_; extern int pad17_; extern int pad18_; extern int pad19_; extern int pad20_; extern int pad21_; extern int pad22_; extern int pad23_; extern int pad24_; extern int pad25_; extern int pad26_; extern int pad27_; extern int pad28_; extern int pad29_; extern int pad30_;
typedef vector float V4;
struct hkBool_00ca6274 { char m_bool; hkBool_00ca6274() {} hkBool_00ca6274(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ca6274 { int m_finishing; };
struct hkThreadMemory_00ca6274 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ca6274* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ca6274 { hkBaseObject_00ca6274() {} virtual ~hkBaseObject_00ca6274() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ca6274 : hkBaseObject_00ca6274 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00ca6274() : m_referenceCount(1) {} hkReferencedObject_00ca6274(const hkReferencedObject_00ca6274&) { m_referenceCount = 1; }
    hkReferencedObject_00ca6274(hkFinishLoadedObjectFlag_00ca6274) {}
    virtual ~hkReferencedObject_00ca6274() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ca6274* b = static_cast<hkReferencedObject_00ca6274*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ca6274* b = static_cast<hkReferencedObject_00ca6274*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ca6274> struct hkArray_00ca6274 { T_00ca6274* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ca6274() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ca6274(hkFinishLoadedObjectFlag_00ca6274) {}
  ~hkArray_00ca6274() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ca6274), 24); }
  T_00ca6274& operator[](int i) { return m_data[i]; } const T_00ca6274& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ca6274* begin() { return m_data; }
  void pushBack(const T_00ca6274& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ca6274)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" void fn_00c86d2c(void* d, const void* s, int n); struct SB_00ca6274 { int m_0; int m_4; hkArray_00ca6274<char*> m_8; void r(char* b, int n, int o); };
void SB_00ca6274::r(char* b, int n, int o) { int i = o / m_0; o -= m_0 * i; while (n > 0) { const int c = (i < m_8.getSize() - 1 ? m_0 : m_4) - o; const char* s = m_8[i] + o; i++; if (n <= c) { fn_00c86d2c(b, s, n); break; } fn_00c86d2c(b, s, c); n -= c; b += c; o = 0; } }
// as ._ZN11SB_00ca62741rEPcii 00ca6274
