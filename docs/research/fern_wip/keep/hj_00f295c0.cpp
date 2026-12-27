#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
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
struct Ac { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual int ty(); }; struct En; struct Ci { u32 z[3]; Ac* m_12; u32 m_16; En* m_20; En* m_24; }; extern "C" { int fn_00df2bac(const En*); Ci* fn_00df313c(const En*, int); } struct Cl { u32 z[4]; s8 m_16; u8 y[7]; s8 m_24; En* en() const { return m_24 == 1 ? (En*)((char*)this + m_16) : 0; } }; static inline bool lt(const En* a, const En* b) { return fn_00df2bac(a) <= fn_00df2bac(b); } struct Cb { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual hkBool ie(const Cl& a, const Cl& b) const; }; struct Cf { u32 z[13]; Cb* m_52; hkBool ie(const Cl& a, const Cl& b) const; };
hkBool Cf::ie(const Cl& a, const Cl& b) const { En* e1 = a.en(); En* e2 = b.en(); if (m_52) { hkBool r = m_52->ie(a, b); if (!r) return r; } if (e1 && e2) { En* s; if (!(fn_00df2bac(e1) <= fn_00df2bac(e2))) { s = e2; } else { s = e1; e1 = e2; } const int n = fn_00df2bac(s); for (int i = 0; i < n; i++) { Ci* c = fn_00df313c(s, i); if (c && c->m_12->ty() != 11 && (c->m_20 == e1 || c->m_24 == e1)) return false; } } return true; }
// as ._ZNK2Cf2ieERK2ClS2_ 00f295c0