import p5e; from p5e import *
PE=dict(C); C.clear()
for a in ('00ca04a0','00ca1428'):
  C[a]=[(l+k,s.replace('while (len > 0)','const char* s = p; while (len > 0)').replace('(b, p, k)','(b, s, k)').replace('p += k','s += k')) for l,s in PE[a] for k in 's']
for a in ('00dd5870','00dd5e40'):
  C[a]=[(l+str(n),s.replace('struct BB { u32 v; char z[12]; ~BB() { fn_00d84788(this); } };\nstruct I2 { virtual void w0(); };\nstruct T : BB, I2 { char y[172]; Hk<E> e;','struct stub_B0 { char z[12]; '+vt(n,'void q0()')+' virtual ~stub_B0() { fn_00d84788(this); } };\nstruct I2 { virtual void w0(); };\nstruct AE { E* d; int n; int cap; E& operator[](int i) { return d[i]; } };\nstruct T : stub_B0, I2 { char y[172]; AE e;').replace(' ~T(); void go();',' virtual ~T();').replace('extern int stub_vt[]; v = (u32)stub_vt; ','')) for l,s in PE[a][1:] for n in (16,17,18)]
for a in ('00e418e8','00e0bed8'):
  C[a]=[(l,s.replace(HK1,TL+HK1)) for l,s in PE[a]]
C['00b1154c']=[(l,s.replace('void go(int) __asm__(".fn_00b112d0"); };','};\n'+ni('void','fn_00b112d0','void*, int')).replace('a.d[i]->go(n)','stub_00b112d0(a.d[i], n)')) for l,s in PE['00b1154c']]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,44)
    except Exception as e: print(a,'EXC',str(e)[:200])
