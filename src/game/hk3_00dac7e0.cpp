// hkpBvTreeAgent::staticGetPenetrations. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
#include "wkc2_hktimer.h"
extern __thread hk_mon_stream* hkMonitorStream__m_instance; extern const char S1[], S2[], S3[], S4[];
struct hkThreadMemory; extern __thread hkThreadMemory* hkThreadMemory__s_threadMemory; extern "C" void fn_00c8f930(hkThreadMemory*, void*, int, int);
struct hkVector4 { float v[4]; } __attribute__((aligned(16))); struct hkTransform { hkVector4 c[4]; hkTransform() {} }; struct hkAabb { hkVector4 lo, hi; };
extern "C" void fn_00c89c3c(hkTransform*, const void*, const void*);
template <class T> struct hkArray { T* d; int n; int cap; hkArray() {} hkArray(T* p, int s, int c) : d(p), n(s), cap(c | 0x80000000) {} T* begin() { return d; } T* end() { return d + n; }
  ~hkArray() { if (cap >= 0) fn_00c8f930(hkThreadMemory__s_threadMemory, d, (cap & 0x3fffffff) * sizeof(T), 24); } };
template <class T, int N> struct hkInplaceArray : hkArray<T> { T storage[N]; hkInplaceArray() : hkArray<T>(storage, 0, N) {} };
struct hkBool { char v; hkBool() {} hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct hkpShapeBuffer { char b[256]; } __attribute__((aligned(16))); struct hkpShape;
struct hkpShapeContainer { virtual ~hkpShapeContainer(); virtual int a() const; virtual u32 b() const; virtual u32 c(u32) const; virtual u32 f(u32) const; virtual const hkpShape* getChildShape(u32 key, hkpShapeBuffer& b) const; };
struct hkpShape { virtual ~hkpShape(); virtual void s2() const; virtual void s3() const; virtual void s4() const; virtual const hkpShapeContainer* getContainer() const; virtual void s6() const; virtual void s7() const;
  virtual void getAabb(const hkTransform&, float, hkAabb&) const; virtual void s9() const; virtual void s10() const; virtual void s11() const; virtual void s12() const; virtual void queryAabb(const hkAabb&, hkArray<u32>&) const; int z[2]; int type; };
struct hkpBvTreeShape : hkpShape {};
struct hkpCdBody { const hkpShape* shape; u32 key; const void* motion; const hkpCdBody* parent; hkpCdBody(const hkpCdBody* p) : motion(p->motion), parent(p) {} void setShape(const hkpShape* s, u32 k) { shape = s; key = k; } };
struct hkpCollisionInput; struct Coll { hkBool earlyOut; Coll() { earlyOut = false; } virtual void c0(); virtual ~Coll() {}  hkBool getEarlyOut() const { return earlyOut; } };
struct Filter { virtual ~Filter(); virtual void a(); virtual void b(); virtual void c(); virtual hkBool isCollisionEnabled(const hkpCollisionInput&, const hkpCdBody&, const hkpCdBody&, const hkpShapeContainer&, u32) const; };
typedef void (*Func)(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, Coll&);
struct Entry { void* create; Func pen; Func closest; Func linear; void* q; };
struct hkpCollisionDispatcher { char z[416]; u8 types[32][32]; u8 predTypes[32][32]; Entry entries[256]; Func getClosest(int a, int b) const { return entries[types[a][b]].closest; } Func getPen(int a, int b) const { return entries[types[a][b]].pen; } };
struct hkpCollisionInput { const hkpCollisionDispatcher* d; int z[7]; float tolerance; int y[3]; const Filter* filter; };
struct Flip : Coll { Coll& c; Flip(Coll& o) : c(o) {} virtual void c0(); virtual ~Flip() {} };
static inline void body(const hkpCdBody& a, const hkpCdBody& b, const hkpCollisionInput& in, Coll& o) {
  HK_TIMER_LIST(*hkMonitorStream__m_instance, S1, S2);
  hkAabb aabb;
  { hkTransform r; fn_00c89c3c(&r, b.motion, a.motion); a.shape->getAabb(r, in.tolerance, aabb); }
  const hkpBvTreeShape* s = static_cast<const hkpBvTreeShape*>(b.shape);
  hkInplaceArray<u32, 128> hits; s->queryAabb(aabb, hits);
  HK_TIMER(*hkMonitorStream__m_instance, S3, 12);
  {
    int ta = a.shape->type;
    hkpCdBody n(&b);
    u32* k = hits.begin(); u32* e = hits.end();
    const hkpShapeContainer* c = s->getContainer();
    for (; k != e; k++) { if (in.filter->isCollisionEnabled(in, a, b, *c, *k)) { hkpShapeBuffer buf; const hkpShape* ch = c->getChildShape(*k, buf); n.setShape(ch, *k); in.d->getPen(ta, ch->type)(a, n, in, o); if (o.getEarlyOut()) break; } }
  }
  HK_TIMER(*hkMonitorStream__m_instance, S4, 12);
}
extern "C" void fn_00dac7e0(void* t, const hkpCdBody& a, const hkpCdBody& b, const hkpCollisionInput& in, Coll& o) { Flip c(o); body(b, a, in, c); }
