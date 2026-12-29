#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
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
  void pushBack(const T& t) { if (m_size == (0x3fffffff & m_capacityAndFlags)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" void fn_00e79080(); extern "C" void fn_00e7920c(); extern "C" void fn_00e79494(); extern "C" void fn_00e79454(); extern "C" void fn_00e79414(); extern "C" void fn_00e793d4(); extern "C" void fn_00e790cc(); extern "C" void fn_00e79314(); extern "C" void fn_00e792d0(); extern "C" void fn_00e79290(); extern "C" void fn_00e791a0(); extern "C" void fn_00e795d0(); struct Fe { void (*f[12])(); hkBool a, b, c; }; extern "C" void fn_00d7ad00(void* d, const Fe& f, int a, int b);
void f(void* d) { Fe e; e.f[0] = fn_00e79080; e.f[11] = fn_00e795d0; e.c = e.b = false; e.f[10] = fn_00e791a0; e.f[2] = fn_00e79494; e.f[3] = fn_00e79454; e.f[4] = fn_00e79414; e.f[5] = fn_00e793d4; e.f[6] = fn_00e790cc; e.f[7] = fn_00e79314; e.f[8] = fn_00e792d0; e.a = true; e.f[9] = fn_00e79290; e.f[1] = fn_00e7920c; fn_00d7ad00(d, e, 17, 22); fn_00d7ad00(d, e, 22, 22); }
// as ._Z1fPv 00e794bc