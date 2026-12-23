from dt100 import *
if __name__=='__main__':
  flags(HK)
  a='00c9194c'; it=[]
  LV=['{ if (--depth == 0) { owner = -1; fn_01057a48(this); fn_0105af28(mutex); } }','{ --depth; if (depth == 0) { owner = -1; fn_01057a48(this); fn_0105af28(mutex); } }','{ if (--depth != 0) return; owner = -1; fn_01057a48(this); fn_0105af28(mutex); }']
  h0=HD[HD.index("void leave() ")+13:HD.index("};\nstruct Lock ")].strip()
  TP=TL.replace('extern __thread tlsr tls_00bdd1b0_0','extern __thread hktm* tls_p').replace('struct tlsr { void* f_0; };\n','struct hktm { void m(void*, int, int) throw(); };\n')
  R1='struct RO { virtual ~RO() {} u16 size; s16 refs; };\n'
  DL='void operator delete(void* p) { tls_p->m(p, static_cast<RO*>(p)->size, 1); } '
  for e in range(3):
   for u in range(3):
    for li,lv in enumerate(LV):
     H=hd(e,u); assert h0 in H; H=H.replace(h0,lv)
     for cn in ('fn','nd'):
      it.append((f'{e}{u}{li}{cn}0',H+TP+R1+'struct M1 : RO { virtual ~M1() {} };\n'+CS(cn)+'struct D : M1 { '+DL+'virtual ~D(); int w[4]; Cs l; };\nD::~D() {}\n// as ._ZN1DD0Ev '+a+'\n'))
      it.append((f'{e}{u}{li}{cn}1',H+TP+'struct RO { virtual ~RO() {} u16 size; s16 refs; '+DL+'};\n'+'struct M1 : RO { virtual ~M1() {} };\n'+CS(cn)+'struct D : M1 { virtual ~D(); int w[4]; Cs l; };\nD::~D() {}\n// as ._ZN1DD0Ev '+a+'\n'))
  r=sweep(a,it,6)
