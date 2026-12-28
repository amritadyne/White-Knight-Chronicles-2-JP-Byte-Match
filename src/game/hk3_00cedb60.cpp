#include <altivec.h>
#include <ppu_intrinsics.h>
#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
template <class T> struct HA { T* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); void pv(const T& v) { if (n == (c & 0x3fffffff)) rs(sizeof(T)); d[n++] = v; } T& ex() { if (n == (c & 0x3fffffff)) rs(sizeof(T)); T& r = d[n]; n++; return r; } }; struct En { const char* n; const char* p; }; static inline int sl(const char* s) { int n = 0; while (s[n]) n++; return n; } static inline En mk(const char* a, const char* c) { En e; e.n = a; e.p = c; return e; } static inline const char* ab(const void* p, int n) { return (const char*)p + n; } struct Sx { u32 z[10]; int m_36, m_40, m_44; }; struct Se { void ci(const char* b, HA<En>& o) const; int sz() const { return ((const Sx*)this)->m_40 - ((const Sx*)this)->m_36; } u32 z[10]; int m_36, m_40, m_44; void cn(const char* b, HA<En>& o) const; };
void Se::cn(const char* b, HA<En>& o) const { int z = m_40 - m_36; int i = 0; const char* t = ab(b, m_36); const Se* s_ = this; const char* b2 = b; while (z > i) { const int s = *(const int*)ab(t, i); i += 4; if (s == -1) break; const char* n = (const char*)ab((const void*)t, i); u32 l = 0; while (n[l]) l++; l++; while (l & 3) l++; i += l; En& e = o.ex(); const char* p = ab(b2, s); e.n = n; e.p = p; z = sz(); } }
// as ._ZNK2Se2cnEPKcR2HAI2EnE 00cedb60