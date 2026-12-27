#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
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
struct Ac; struct Sa; extern "C" void fn_01056b94(Sa* s, int n); struct Sa { Ac** d; u16 n; u16 c; Sa() ;  void pb(Ac* a) { if (n == (c & 0x3fff)) fn_01056b94(this, 4); d[n++] = a; } }; struct Is { u32 z[8]; u16 m_32; u32 y[9]; void** m_72; void r1(Ac* a) __asm__("fn_00e70550"); void a1(Ac* a) __asm__("fn_00e7034c"); }; struct Ac { u32 z[3]; Is* m_12; }; struct En { u32 z[50]; Is* m_200; u32 y[7]; u8 m_232; u8 x[287]; Sa m_520; bool fx() const { return m_232 == 5; } }; struct Wo; extern "C" void fn_00e44bb8(Wo* w, En* e, void* f);
void f(u64 w_, Ac* a, En* e) { Wo* w = (Wo*)(u32)w_; e->m_520.pb(a); Is* s = a->m_12; if (s->m_32 == 0xffff && !e->fx()) { s->r1(a); e->m_200->a1(a); } else if (e->m_200 == s) return; else if (!e->fx()) fn_00e44bb8(w, e, s->m_72[0]); }
// as ._Z1fyP2AcP2En 00e07580
