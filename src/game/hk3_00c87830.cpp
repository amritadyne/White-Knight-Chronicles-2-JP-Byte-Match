// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c87830 { char m_bool; hkBool_00c87830() {} hkBool_00c87830(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c87830 { int m_finishing; };
struct hkThreadMemory_00c87830 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c87830* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c87830 {  virtual ~hkBaseObject_00c87830() {} virtual void __first_virtual(); };
struct hkReferencedObject_00c87830 : hkBaseObject_00c87830 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00c87830() {} 
    hkReferencedObject_00c87830(hkFinishLoadedObjectFlag_00c87830) {}
    virtual ~hkReferencedObject_00c87830() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c87830* b = static_cast<hkReferencedObject_00c87830*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c87830* b = static_cast<hkReferencedObject_00c87830*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c87830> struct hkArray_00c87830 { T_00c87830* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c87830() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c87830(hkFinishLoadedObjectFlag_00c87830) {}
  ~hkArray_00c87830() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c87830), 24); }
  T_00c87830& operator[](int i) { return m_data[i]; } const T_00c87830& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c87830* begin() { return m_data; }
  void pushBack(const T_00c87830& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c87830)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct St_00c87830; extern "C" char* fn_a(); struct Ar_00c87830 { char* d; int n; int c; Ar_00c87830(char* p, int s, int k) : d(p), n(s), c(k) {} int getSize() const { return n; } const char* begin() const { return d; } const char& operator[](int i) const { return d[i]; } }; static inline char* al(int n) { return (char*)TM->allocateChunk(n, 23); }
struct St_00c87830 { Ar_00c87830 m; St_00c87830 f() const; int len() const { return m.n - 1; } const char* cs() const { return &m[0]; } St_00c87830(char* p, int s, int k) : m(p, s, k) {} St_00c87830(const St_00c87830& o); };
static inline char lo(char c) { if (c >= 'a' && c <= 'z') return c + (-32); return c; }
static inline int cv(char* p, const St_00c87830& s) { int i; for (i = 0; i < s.len(); i++) p[i] = lo(s.m.d[i]); p[i] = 0; return i; }
St_00c87830 St_00c87830::f() const { const St_00c87830& s = *this; const Ar_00c87830& q = m; char* p = al(m.getSize()); int i; for (i = 0; i < s.len(); i++) { p[i] = lo(q.d[i]); } p[s.len()] = 0; return St_00c87830(p, q.n, q.n); }
// as ._ZNK11St_00c878301fEv 00c87830
