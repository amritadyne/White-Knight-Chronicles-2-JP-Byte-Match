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
struct hkBaseObject { hkBaseObject() { }  hkBaseObject(int) {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
template <class T> struct Aq { T* m_data; int m_size; int m_capacityAndFlags; Aq() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {} ~Aq() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); } T& operator[](int i) { return m_data[i]; } int getSize() const { return m_size; } void pb(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size++] = t; } }; struct Rh { virtual ~Rh(); virtual void a(); virtual void b(); virtual void c(); virtual const char* gn(char* b) const; }; struct Rc { virtual ~Rc(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual Rh* fr(const char* n, const void* t, Rh* p); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual Rc* fc(const char* n, Rc* p); }; struct Em {}; struct Sm { void* m_0; int m_4, m_8; Sm(Em t = Em()) __asm__("fn_01056a94"); void in(const char* k, void* v) __asm__("fn_01056a84"); }; 
extern "C" { static void __attribute__((noinline)) stub_00d156d8(void* a, void* b) { __asm__ volatile ("" : : "r"(a), "r"(b)); } }
static inline void gh(Rc* c, Aq<Rh*>& a) { stub_00d156d8(c, &a); }
 struct hkResourceMap { virtual ~hkResourceMap() {} virtual void* fo(const char*) const = 0; }; struct hkContainerResourceMap_L0 : hkResourceMap { virtual ~hkContainerResourceMap_L0() {} }; struct hkContainerResourceMap : hkContainerResourceMap_L0 { Sm m_4; hkContainerResourceMap(Rc* c); virtual void* fo(const char*) const; }; static inline void gi(Rc* c, Aq<Rh*>& a) { Rc* x = c->fc(0, 0); while (x) { gh(x, a); x = c->fc(0, x); } Rh* h = c->fr(0, 0, 0); while (h) { a.pb(h); h = c->fr(0, 0, h); } }  hkContainerResourceMap::hkContainerResourceMap(Rc* c) { Aq<Rh*> a; gi(c, a); for (int i = 0; i < a.getSize(); i++) { char b[32]; Rh* h = a[i]; m_4.in(h->gn(b), h); } }


// as ._ZN22hkContainerResourceMapC2EP2Rc 00d15d30
// as ._ZN22hkContainerResourceMapC1EP2Rc 00d15fa0
