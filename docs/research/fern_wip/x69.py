from alt2 import R
sm='struct Sm { void* m_0; int m_4, m_8; Sm() __asm__("fn_01056a94"); void in(const char* k, void* v) __asm__("fn_01056a84"); };'
s2=sm.replace('struct Sm','struct Sn').replace('Sm()','Sn()')
R('00d15d30',[(sm,[s2+' template <class T> struct Sq : Sn { }; typedef Sq<void*> Sm;',s2+' struct Sm : Sn { Sm() {} };',s2+' struct Sm { Sn m; Sm() {} void in(const char* k, void* v) { m.in(k, v); } };',
  sm.replace('Sm() __asm__("fn_01056a94");','Sm() { it(); } void it() __asm__("fn_01056a94");'), sm.replace('Sm() __asm__("fn_01056a94");','Sm() { it(this); } static void it(Sm*) __asm__("fn_01056a94");')]),
 ('struct hkResourceMap { virtual ~hkResourceMap() {}',['struct hkResourceMap { hkResourceMap() {} virtual ~hkResourceMap() {}','struct hkResourceMap { virtual ~hkResourceMap();']),
 ('(Rc* c) { Aq<Rh*> a; ',['(Rc* c) { Aq<Rh*> a; Rc& cc = *c; ','(Rc* cp) { Aq<Rh*> a; Rc* c = cp; ','(Rc* c) : m_4() { Aq<Rh*> a; ']),
 ('(Rc* c, Aq<Rh*>& a)',['(Rc* const c, Aq<Rh*>& a)','(Rc*& c, Aq<Rh*>& a)','(Rc* c_, Aq<Rh*>& a)'][:1])],sym='._ZN22hkContainerResourceMapC2EP2Rc',show=1500)
