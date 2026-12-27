#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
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
enum Mt { M0, M5 = 5 }; struct Is; struct Wo; struct Mg; struct Cb { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void v10(); virtual void v11(Mg& m); }; struct Dm; struct Wo { u32 z[2]; Cb* m_8; u32 y[28]; Dm* m_124; }; struct Ar { char** d; u32 n; int c; }; struct Is { u32 z[6]; Wo* m_24; u32 y[2]; u32 m_36 : 8, m_f : 2, m_r : 22; u32 x[11]; u32 m_84[2]; Ar m_92; u32 w[2]; }; struct Bo { u32 z[50]; Is* m_200; u32 y[7]; u8 m_232; }; struct Cl { u32 z[4]; s8 m_16; }; struct Mg { u32 z[2]; Cb* m_8; u32 y; Cl* m_16; Cl* m_20; }; extern "C" void fn_00e81f58(void* t, Mg& m, Dm* d); static inline Bo* gb(const Cl* c) { return (Bo*)((char*)c + c->m_16); } static inline bool has(const Is* s, const char* m) { const Ar& a = s->m_92; for (int i = 0; i < a.n; i++) { const char* p = a.d[i]; if (p <= m && p + 512 > m) return true; } return false; } void f(Mg& m) { gb(m.m_16)->m_200->m_24->m_8->v11(m); Cl* const* pr = &m.m_16; Bo* b = gb(pr[1]); Bo* a = gb(pr[0]); Is* s = a->m_200; Is* y = b->m_200; if (s == y) { s->m_f = 1; } else if (a->m_232 == 5) s = y; else if (b->m_232 == 5) { } else { const hkBool k = !(s->m_92.n > y->m_92.n); const bool q = has(k ? s : y, (const char*)&m); if (k == q) y = s; s->m_f = 1; s = y; b->m_200->m_f = 1; } Cb* z = m.m_8; fn_00e81f58(s->m_84, m, s->m_24->m_124); z->v10(); }
// as ._Z1fR2Mg 00e375e8