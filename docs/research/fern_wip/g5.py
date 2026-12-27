from gt import *
G='/home/user/land/src/game/'
def flip(f,fn,ad,static,pen):
    t=open(G+f).read(); i=t.index('extern "C" void %s('%fn); body=t[i:]; h=t[:i]
    ty='hkBool' if pen else 'float'; ini='false' if pen else '3.40282e+38f'
    h=h.replace('struct hkBool { char v;','struct hkBool { char v; hkBool() {} hkBool(bool b) : v(b) {}')
    h=h.replace('struct Coll { void* vt; hkBool earlyOut;','struct Coll { %s earlyOut; Coll() { earlyOut = %s; } virtual void c0(); virtual ~Coll() {} '%(ty,ini))
    if not pen: h=h.replace('hkBool getEarlyOut() const { return earlyOut; }','')
    h+='struct Flip : Coll { Coll& c; Flip(Coll& o) : c(o) {} virtual void c0(); virtual ~Flip() {} };\n'
    b=body.replace('extern "C" void %s(void* t, '%fn,'static inline void body(')
    p='' if static else 'void* t, '
    m='extern "C" void fn_%s(%sconst hkpCdBody& a, const hkpCdBody& b, const hkpCollisionInput& in, Coll& o) { Flip c(o); body(b, a, in, c); }\n'%(ad,p)
    d=h+b+m
    return [d,d.replace('virtual ~Flip() {}',''),d.replace('virtual void c0(); virtual ~Coll() {}','virtual ~Coll() {} virtual void c0();'),d.replace('Coll() { earlyOut = %s; }'%ini,'Coll() : earlyOut(%s) {}'%ini)]
V('00dacba8',flip('hkpBvTreeAgent_closest.cpp','fn_00dab4c8','00dacba8',0,0))
V('00dab868',flip('hkpBvTreeAgent_closest.cpp','fn_00dab4c8','00dab868',1,0))
V('00dac7e0',flip('hkpBvTreeAgent_penetrations.cpp','fn_00dabff8','00dac7e0',0,1))
V('00dabc30',flip('hkpBvTreeAgent_penetrations.cpp','fn_00dabff8','00dabc30',1,1))
