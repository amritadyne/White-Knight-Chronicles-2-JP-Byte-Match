import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n485; from n485 import *
N2={}
B0='union { u32 cnt; u16 s[2]; };'
N2['bfs']='struct __attribute__((aligned(8))) Nd { u32 w; union { u32 cnt; u16 s[2]; };'
N2['fl']='struct Nd { u32 w; union { u32 cnt; u16 s[2]; float f; };'
N2['dbl']='struct Nd { union { double dd; struct { u32 w; union { u32 cnt; u16 s[2]; }; }; };'
N2['fl2']='struct Nd { union { float f2[2]; struct { u32 w; union { u32 cnt; u16 s[2]; }; }; };'
N2['pk']='struct __attribute__((packed)) Nd { u32 w; union { u32 cnt; u16 s[2]; };'
N2['pk8']='struct __attribute__((packed, aligned(8))) Nd { u32 w; union { u32 cnt; u16 s[2]; };'
N2['u16']='union Nd { struct { u32 w; u32 cnt; }; struct { u16 pd[2]; u16 s[2]; }; '
N2['u8']='union Nd { struct { u32 w; u32 cnt; }; struct { u16 pd[2]; u16 s[2]; }; u8 c[8]; '
N2['ch']='struct Nd { u8 z[0]; u32 w; union { u32 cnt; u16 s[2]; };'
N2['vec']='struct Nd { union { vector float vv[0]; struct { u32 w; union { u32 cnt; u16 s[2]; }; }; };'
N2['ld']='struct Nd { union { u64 r[1]; struct { u32 w; union { u32 cnt; u16 s[2]; }; }; };'
J=[(b.replace(o,v),k) for k,v in N2.items()]
J+=[(b.replace(o,'struct __attribute__((aligned(8))) Nd { u32 w; union { u32 cnt; u16 s[2]; };').replace('Nd n = *nd;',g),'g%d'%i) for i,g in enumerate(['Nd n[1]; n[0] = *nd;','union { Nd x; u32 z[2]; } n_; n_.x = *nd; Nd& n = n_.x;','struct { Nd x; } n_; n_.x = *nd; Nd& n = n_.x;','volatile Nd& vn = *(volatile Nd*)nd; Nd n; *(volatile u64*)&n = *(const u64*)nd;','Nd n; fn_cp(&n, nd);','Nd n_[2]; Nd& n = n_[0]; n = *nd;','union { Nd x; V q; } n_; n_.x = *nd; Nd& n = n_.x;'])]
J=[(t.replace('n.','n[0].') if k=='g0' else t,k) for t,k in J]
if __name__=='__main__':
  r=run('01022dc8',SY,J,HK); print([(z[0],J[z[2]][1],z[1][:100] if z[0]>9000 else '') for z in r][:30]); open(S+'/w81.cpp','w').write(J[r[0][2]][0])
