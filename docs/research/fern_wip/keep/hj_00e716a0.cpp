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
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Sc { const int* p; int n; }; struct Ot { u32 z; int m_4, m_8, m_12; };
void f(const Sc* s, Ot* o) { __typeof__(s->p) b697 = s->p; const int* p = b697; const int* e = p + s->n; while (p < e) { switch (*p) { case 0: return; case 3: case 4: case 5: case 24: p++; break; case 6: case 17: case 18: o->m_4 += 48; o->m_8 += 1; o->m_12 += 1; p++; break; case 7: case 13: o->m_4 += 144; o->m_8 += 3; o->m_12 += 3; break; case 12: o->m_4 += 96; o->m_8 += 2; o->m_12 += 2; p++; break; case 14: o->m_4 += 64; o->m_8 += 1; o->m_12 += 3; p++; break; case 15: o->m_4 += 80; o->m_8 += 1; o->m_12 += 3; p++; break; case 16: o->m_4 += 64; o->m_8 += 1; o->m_12 += 1; p++; break; case 19: o->m_4 += 48; o->m_8 += 1; o->m_12 += 1; break; p += 2; case 20: o->m_4 += 48; o->m_8 += 1; o->m_12 += 2; p++; break; case 21: o->m_4 += 64; o->m_8 += 1; o->m_12 += 2; p++; break; default: break; } p++; } }
// as ._Z1fPK2ScP2Ot 00e716a0