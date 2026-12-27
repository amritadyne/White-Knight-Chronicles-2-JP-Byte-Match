#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return 0 != m_bool; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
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
struct Cl; struct Mb { u32 z[3]; u8 m_12; u8 m_13; u16 m_14, m_16; const Cl* sc() const __asm__("fn_00c94ab0"); }; struct Cl { int nd() const __asm__("fn_00c92b90"); const Mb& dm(int i) const __asm__("fn_00c92b9c"); const Cl* gp() const __asm__("fn_00c92980"); int os() const __asm__("fn_00c92bb8"); hkBool hv() const __asm__("fn_00c931ac"); }; hkBool pod(const Cl& c) __asm__("fn_00cbae38"); struct Cb { virtual void c0(); virtual void c1(); virtual void c2(); virtual void c3(); virtual void ap(void* a, char* p, int n); virtual void av(const Cl& c, void* a, char* p, int n); }; static inline bool ip(const Cl& c) { const Cl* k = &c; do { const int n = k->nd(); for (int i = 0; i < n; i++) { const Mb& m = k->dm(i); switch (m.m_12) { case 1: case 2: case 3: case 4: case 5: case 6: case 7: case 8: case 9: case 10: case 11: case 12: case 13: case 14: case 15: case 16: case 17: case 18: case 21: case 24: case 30: case 31: case 32: break; case 25: if (!pod(*m.sc())) return false; break; default: return false; } if (m.m_16 & 0x200) continue; } k = k->gp(); } while (k); return true; }
void f(void* a, const Cl& c, char* p, int n, Cb* x) { if (n == 0) return; if (!ip(c)) { char* q = p; const int s = c.os(); if (c.hv()) { for (int i = 0; i < n; i++) x->ap(a, q + i * s, 1); } else { for (int i = 0; i < n; i++) x->av(c, a, p, 1), p += s; } } }
// as ._Z1fPvRK2ClPciP2Cb 00cbb118