exec(open(__import__('os').environ['S']+'/n74.py').read().split('WP=[')[0])
J=[]
HB={'or':'return !(t->b_ || t->c_);','ee':'if (t->b_) return 0; if (t->c_) return 0; return 1;','e1':'if (t->b_ || t->c_) return 0; return 1;','pe':'if (t->b_ == 0 && t->c_ == 0) return 1; return 0;','r1':'int r = 0; if (!t->b_ && !t->c_) r = 1; return r;','r2':'int r = 1; if (t->b_ || t->c_) r = 0; return r;','n2':'if (!t->b_) { if (!t->c_) return 1; } return 0;','m1':'if (t->b_) return 0; return t->c_ == 0;','m2':'if (t->b_) return 0; return !t->c_;','te':'return t->b_ ? 0 : t->c_ ? 0 : 1;','an':'return !t->b_ && !t->c_;','n3':'if (t->b_ != 0) return 0; else if (t->c_ != 0) return 0; else return 1;'}
RT=['int','bool']
IF=['if (p->Pb::init(c) && HE) {','if (!p->Pb::init(c)) return 0; if (HE) {','if (p->Pb::init(c)) if (HE) {','if (!p->Pb::init(c) || !HE) return 0; {','if (!p->Pb::init(c)) return 0; if (!HE) return 0; {','int ok = p->Pb::init(c); if (ok) ok = HE; if (ok) {','if ((p->Pb::init(c) ? HE : 0)) {','if (p->Pb::init(c) != 0 && HE != 0) {']
old='if (p->Pb::init(c) && hi(p)) {'; print(old in b)
for hn,hb in HB.items():
  for rt in RT:
    for ii,ift in enumerate(IF):
      for it in ('int','bool'):
        for hd in (0,1):
          y=b.replace(old,ift.replace('HE','hq(p)'))
          if hd: y=y.replace('long long h = (u32)p;','long long h = (u32)q;').replace('P* p2 = p;','')
          h=H.replace('int init(const Cfg* c)',it+' init(const Cfg* c)')+'static inline %s hq(P* t) { %s }\n'%(rt,hb)
          J.append((h+y,(hn,rt,ii,it,hd)))
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bde764',k,x,['-O2','-fno-exceptions','-fpermissive'])
    if q=='x': return (9999,n,k,0,0)
    I=q[1]; i=[k for k,y in enumerate(I) if 'stvx' in y][0]
    return (bat.sc(T,I),n,k,'li r0,0' in I[i-22:i],any(re.match(r'stw r3,24\(',y) for y in I))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:4],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
print('both',*[r for r in R if r[3] and r[4]][:6],sep='\n'); print('fresh',*[r for r in R if r[3]][:6],sep='\n')
r=([r for r in R if r[3] and r[4]] or [r for r in R if r[3]])[0]
open(S+'/bdk.cpp','w').write(J[r[2]][0])
