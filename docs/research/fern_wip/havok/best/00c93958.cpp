#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
struct Mb { const char* m_0; const void* m_4; const void* m_8; u8 m_12; u8 z[11]; const void* gc() const __asm__("fn_00c94ab8"); const void* ge() const __asm__("fn_00c94ac0"); int gv(const void* p) const __asm__("fn_00c956a8"); }; struct Ti { u32 z[2]; s16 m_8; int sz() const { return m_8; } }; const Ti& tt(u8 t) __asm__("fn_00c94a8c"); extern "C" void* fn_00c86d2c(void* d, const void* s, int n); enum RE { RS = 0, RF = 1 }; struct RR { RE e; RR(RE x) : e(x) {} }; struct Tu { int m_0; u32 y[3]; int m_16; const void* m_20; RE sr(const void* p, int t) { const Ti* x = &tt(t); if (x->m_8 > 64u) return RF; m_0 = t; fn_00c86d2c(&m_16, p, x->m_8); return RS; } RE s2(const void* p, int t, const Ti* x) { if (x->m_8 > 64u) return RF; m_0 = t; fn_00c86d2c(&m_16, p, x->m_8); return RS; } }; struct Kl { u32 z[6]; const Mb* m_24; int m_28; const int* m_32; RE gd(int i, Tu& o) const; };
RE Kl::gd(int i, Tu& o) const { if (m_32 != 0) { const int off = m_32[i]; if (off >= 0) { const char* p = (const char*)m_32 + off; const Mb& m = m_24[i]; const int t = m.m_12; if (t == 20) { const int v = *(const int*)p; const void* c = m.gc(); o.m_0 = t; o.m_16 = v; o.m_20 = c; return RS; } if (t == 24) { const int v = m.gv(p); const void* c = m.ge(); o.m_0 = t; o.m_16 = v; o.m_20 = c; return RS; } return o.sr(p, t); } } return RF; }
// as ._ZNK2Kl2gdEiR2Tu 00c93958