// hkpShapeCollectionAgent::getPenetrations. Its logic and class layout were read with the help of the public
// Fallout: New Vegas decompilation (github.com/momusdigital/fnv_decomp, CC0).
#include "wkc2.h"
#include "wkc2_hktimer.h"
extern __thread hk_mon_stream* hkMonitorStream__m_instance;
extern const char S1[], S2[];
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct hkpShapeBuffer { char b[256]; } __attribute__((aligned(16)));
struct hkpShape;
struct hkpShapeContainer { virtual ~hkpShapeContainer(); virtual int getNumChildShapes() const; virtual u32 getFirstKey() const; virtual u32 getNextKey(u32) const;
  virtual u32 getCollisionFilterInfo(u32) const; virtual const hkpShape* getChildShape(u32 key, hkpShapeBuffer& buffer) const; };
struct hkpShape { virtual ~hkpShape(); virtual void stats(void*, const void*) const; virtual void s3() const; virtual void s4() const; virtual const hkpShapeContainer* getContainer() const; };
struct hkpCdBody { const hkpShape* shape; u32 key; const void* motion; const hkpCdBody* parent;
  hkpCdBody(const hkpCdBody* p) : motion(p->motion), parent(p) {}
  void setShape(const hkpShape* s, u32 k) { shape = s; key = k; } };
struct hkBool { char v; operator bool() const { return v != 0; } };
struct hkpCdBodyPairCollector { void* vt; hkBool earlyOut; hkBool getEarlyOut() const { return earlyOut; } };
struct hkpCdPointCollector; struct hkpCollisionInput; struct hkpProcessCollisionOutput;
struct hkpCollisionAgent { virtual ~hkpCollisionAgent(); virtual void v2(); virtual void v3();
  virtual void getPenetrations(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpCdBodyPairCollector&);
  virtual void getClosestPoints(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpCdPointCollector&);
  virtual void linearCast(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpCdPointCollector&, hkpCdPointCollector*);
  virtual void processCollision(const hkpCdBody&, const hkpCdBody&, const hkpCollisionInput&, hkpProcessCollisionOutput&);
  virtual void cleanup(void*); int ref; void* mgr; };
struct KeyAgentPair { u32 key; hkpCollisionAgent* agent; };
struct hkpShapeCollectionAgent : hkpCollisionAgent { hkArray<KeyAgentPair> agents; };
extern "C" void fn_00db42e0(hkpShapeCollectionAgent* t, const hkpCdBody& a, const hkpCdBody& b, const hkpCollisionInput& in, hkpCdBodyPairCollector& o) {
  HK_TIMER(*hkMonitorStream__m_instance, S1, 12);
  {
    const hkpShapeContainer* c = a.shape->getContainer();
    hkpCdBody n(&a);
    hkpShapeBuffer buf;
    hkArray<KeyAgentPair>& ar = t->agents; KeyAgentPair* e = ar.d; int m = ar.n;
    for (int i = 0; i < m; i++) { n.setShape(c->getChildShape(e->key, buf), e->key); e->agent->getPenetrations(n, b, in, o); if (o.getEarlyOut()) break; e++; }
  }
  HK_TIMER(*hkMonitorStream__m_instance, S2, 12);
}
