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
struct Hd { u8 t, ct, x, sz; u32 y[2]; float m_12; u32 d[1]; }; struct Bk { volatile int n; u32 z[3]; char d[4]; }; struct Ar { Bk** d; }; struct Tb; struct En { u32 a; void (*m_4)(const Hd*, void*, float, float, Tb&); u32 y[14]; }; struct Rw { u8 z[5840]; En e[1]; }; struct Tb { Rw* m_0; }; static inline void go(Hd* h, void* d, float o, float n, Tb& t) { En& e = t.m_0->e[h->ct]; if (e.m_4) e.m_4(h, d, o, n, t); }
void f(Ar& a, float o, float n, Tb& t) { int i = 0; for (;;) { Bk* b = a.d[i++]; char* p = b->d; char* e = (char*)b + (b->n + 16); do { Hd* h = (Hd*)p; switch (h->t) { case 4: case 5: case 12: case 13: if (h->m_12 == o) h->m_12 = n; else h->m_12 = -1.0f; p += h->sz; go(h, (char*)h + 32, o, n, t); break; case 0: p += h->sz; break; case 1: return; case 2: case 3: case 6: case 10: case 11: case 14: p += h->sz; go(h, (char*)h + 16, o, n, t); break; case 7: case 8: case 9: break;  } } while (p < e); } }
// as ._Z1fR2ArffR2Tb 00e7b0b0