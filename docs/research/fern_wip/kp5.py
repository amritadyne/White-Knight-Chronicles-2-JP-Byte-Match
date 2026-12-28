from hv1 import *; import itertools
s=open(S+'/hp/kp4.cpp').read(); init('00cc0904',s); J=[(s,'0')]
i=s.index('SR R3::det() const {'); e=s.index('// as')
q0='struct SR { V4 v; SR() {} SR(V4 q) : v(q) {} SR(const SR& o) : v(o.v) {}'; assert q0 in s
Q=[q0,q0.replace('SR(const SR& o) : v(o.v) {}','SR(const SR& o) { v = o.v; }'),q0.replace('SR(const SR& o) : v(o.v) {}','SR(const SR& o) { *this = o; } SR& operator=(const SR& o) { v = o.v; return *this; }'),q0.replace('SR(const SR& o) : v(o.v) {}','~SR() {}'),q0.replace('SR(const SR& o) : v(o.v) {}','SR(const SR& o) : v(o.v) {} ~SR() {}')+' ',q0.replace('V4 v;','W w_;').replace('v(q)','w_(q)') if 0 else q0,
 q0.replace('v(q) {}','v() { v = q; }'),q0.replace('SR(V4 q) : v(q) {}','SR(V4 q) { SR* t = this; t->v = q; }'),q0.replace('SR(V4 q) : v(q) {}','SR(V4 q) { store(q); } inline void store(V4 q) { v = q; }'),q0.replace('SR(V4 q) : v(q) {}','SR(V4 q) { vec_st(q, 0, (float*)&v); }'),q0.replace('SR(V4 q) : v(q) {}','SR(V4 q) { vec_st(q, 0, &v); }'),q0.replace('SR(V4 q) : v(q) {}','SR(V4 q) { ((UF&)*this).q = q; }')]
pre='W u; row(u, 0); W v; row(v, 1); W w; row(w, 2); W x; x.crs(v, w); '
B=['return SR(hd(u, x));','SR r; r.v = hd(u, x); return r;','SR r(hd(u, x)); return r;','SR r; r = SR(hd(u, x)); return r;','const SR r(hd(u, x)); return SR(r);','SR r; u.dt(x, r); return r;','SR r; SR& z = r; z.v = hd(u, x); return z;','SR r; vec_st(hd(u, x), 0, &r.v); return r;','SR r; ((UF&)r).q = hd(u, x); return r;']
for (a,q),(b,t) in itertools.product(enumerate(Q),enumerate(B)):
  J.append((s[:i].replace(q0,q).replace('inline SR dS(const W& b) const;','inline SR dS(const W& b) const; inline void dt(const W& b, SR& r) const;')+'inline void W::dt(const W& b, SR& r) const { r.v = hsum(vec_madd(q, b.q, ZERO())); }\nSR R3::det() const { '+pre+t+' }\n'+s[e:],(a,b)))
# out-param returning reference / pointer
for k,(sg,t,nm) in enumerate([('static SR& detf(SR& o, const M3& m)','o.v = hd(u, x); return o;','_Z4detfR2SRRK2M3'),('static SR* detf(SR* o, const M3& m)','o->v = hd(u, x); return o;','_Z4detfP2SRRK2M3'),('static SR& detf(SR& o, const M3& m)','o = SR(hd(u, x)); return o;','_Z4detfR2SRRK2M3')]):
  J.append((s[:i]+sg.replace('static ','')+' { '+pre.replace('row(','m.row(')+t+' }\n// as .'+nm+' 00cc0904\n',('x',k)))
ys=[re.findall(r'// as \.(\S+)',j[0])[-1] for j in J]
A=[j for j,y in zip(J,ys) if y==ys[0]]; ev(A,out='hp/kp5',top=5)
for j,y in zip(J,ys):
  if y!=ys[0]: gmk.Y=y; print(ev([j],out='hp/kp5_%d'%j[1][1],top=0)[0][:2],j[1])
