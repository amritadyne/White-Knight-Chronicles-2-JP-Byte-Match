#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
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
  ~hkArray() { if ((0x80000000 & m_capacityAndFlags) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct C { void* m_0; }; struct Ph; struct Ev { Ph* p; C* c; hkBool b; Ev(Ph* p_, C* c_, hkBool b_) : p(p_), c(c_), b(b_) {} }; struct Ln { virtual void a0(); virtual void rm(const Ev& e); }; struct Ar { C** d; int n; int c; int ix(C* p) const { for (int i = n - 1; i >= 0; i--) if (d[i] == p) return i; return -1; } void ra(int i) { C** e = d + i; n--; *e = d[n]; } }; struct La { Ln** d; int n; int c; Ln*& operator[](int i) { return d[i]; } }; struct Ph { u32 z[34]; La m_136; u32 y[47]; Ar m_336; u8 m_348; void fr(const Ev& e) { La& l = m_136; for (int i = l.n - 1; i >= 0; i--) { if (l[i]) l[i]->rm(e); } } void rm(C* c); };
void Ph::rm(C* c) {  if (c->m_0) { Ar& r = m_336; int i = r.n - 1; for (; i >= 0; i--) if (r.d[i] == c) goto fd; { Ev e(this, c, false); fr(e); } return; fd: { Ev e(this, c, true); fr(e); r.ra(i); m_348 = 1; } } }
// as ._ZN2Ph2rmEP1C 00e03ef8