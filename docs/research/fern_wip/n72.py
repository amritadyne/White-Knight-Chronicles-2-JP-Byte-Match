from n65 import *
s=open(S+'/ty/00bde764_016.cpp').read(); J=[]
a0=re.search(r'(u32 w; )?Cf y; Cf z = y;.*?p->a_ = \(Ob\*\)m;',s)[0]; print(a0); print(re.search(r'struct V4 .*\n',s)[0][:300]); 
ct=re.search(r'struct Cf \{.*\n',s)[0]; print(ct)
rest='void* w = (void*)c->w; void* m = fn_0002baf8(208, K(10)); if (m) ct(m, &z, w); p->a_ = (Ob*)m;'
CT={'o':ct}
def z(seq,f): return ' '.join(f%(i,) for i in seq)
CT['h']='struct Cf { V4 p, q; Cf() { u32 h = (u32)this; %s } };\n'%z(range(8),'((u32*)h)[%d] = 0;')
CT['hp']='struct Cf { V4 p, q; Cf() { u32* h = (u32*)this; %s } };\n'%z(range(8),'h[%d] = 0;')
CT['cl']='struct Cf { V4 p, q; Cf() { cl(); } void cl() { %s } };\n'%z(range(8),'((u32*)this)[%d] = 0;')
CT['u8']='struct Cf { V4 p, q; Cf() { %s } };\n'%' '.join('((unsigned long long*)this)[%d] = 0;'%i for i in range(4))
CT['vz']='struct Cf { V4 p, q; Cf() { p.v = (__vector float)(0); q.v = p.v; } };\n'
CT['do']='struct Cf { V4 p, q; Cf() { do { %s } while (0); } };\n'%z(range(8),'((u32*)this)[%d] = 0;')
CT['bs']='struct Cf { V4 p, q; Cf() { __builtin_memset(this, 0, 32); } };\n'
CT['b28']='struct Cf { V4 p, q; Cf() { ((u32*)this)[7] = 0; __builtin_memset(this, 0, 28); } };\n'
CT['b282']='struct Cf { V4 p, q; Cf() { __builtin_memset(this, 0, 28); ((u32*)this)[7] = 0; } };\n'
CT['pod']='struct Cf { V4 p, q; };\n'
DC=['Cf y; Cf z = y; ','Cf y = Cf(); Cf z = y; ','Cf z = zr(); ','Cf y; Cf z; z = y; ','struct C8 { u32 w[8]; } __attribute__((aligned(16))) y = { { 0 } }; Cf z = (Cf&)y; ','struct C8 { u32 w[8]; } __attribute__((aligned(16))) y = { { 0, 0, 0, 0, 0, 0, 0, 0 } }; Cf z = (Cf&)y; ','Cf y; memset(&y, 0, 32); Cf z = y; ','static const Cf y0 = Cf(); Cf z = y0; ']
HE=['if (p->Pb::init(c) && he3(p)) {','while (p->Pb::init(c) && he3(p)) {','if (!p->Pb::init(c)) return 0; bool ok = he3(p); if (ok) {','if (p->Pb::init(c)) if (he3(p)) {','for (; p->Pb::init(c) && he3(p); ) {']
print(HE[0] in s, a0 in s)
s=s.replace('struct Ob {','extern "C" void* memset(void*, int, u32);\nstruct Ob {',1)
for cn,cc in CT.items():
  for di,d in enumerate(DC):
    if cn=='pod' and di<4: continue
    for hi,h in enumerate(HE):
      for gd in (0,1):
        y=s.replace(ct,cc).replace(HE[0],h).replace(a0,d+rest if not gd else '{ '+d+rest+' }')
        J.append((y,(cn,di,hi,gd)))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:12],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
open(S+'/bdk.cpp','w').write(J[R[0][2]][0])
print('=====')
import difflib
def cmpz(I):
    # fresh zero: li r0,0 between the he() test and the first stvx
    i=[k for k,y in enumerate(I) if 'stvx' in y]
    if not i: return False
    return any(re.match(r'li r\d+,0$',y) for y in I[max(0,i[0]-26):i[0]])
seen={}
for r in R:
    I=swd.compf('fn_00bde764',1,J[r[2]][0],['-O2','-fno-exceptions','-fpermissive'])
    if I!='x' and cmpz(I[1]): seen.setdefault((r[1][0],r[1][2]),(r[0],r[1],r[2]))
for k,v in list(seen.items())[:20]: print(k,v)
v=list(seen.values())
if v:
  I=swd.compf('fn_00bde764',1,J[v[0][2]][0],['-O2','-fno-exceptions','-fpermissive'])[1]
  print('\n'.join(list(difflib.unified_diff(T,I,n=1,lineterm=''))[2:60]))
