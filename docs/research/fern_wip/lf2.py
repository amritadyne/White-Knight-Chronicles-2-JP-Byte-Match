import lf1; from lf1 import *
Z=dict(F['00b31514']); F.clear()
for k,s in Z.items():
    if 'u32' not in k: continue
    s=s.replace('(int)h','h').replace('fn_01059308(int)','fn_01059308(u32)').replace('fn_01059408(int)','fn_01059408(u32)').replace('fn_00bcdc40(int)','fn_00bcdc40(u32)')
    for r in ('int','void'):
      t=s.replace('int fn_0','%s fn_0'%r)
      A_('00b31514',k+r,t); A_('00b31644',k+r,t.replace('D1Ev 00b31514','D2Ev 00b31644'))
      t2=t.replace('struct Tx {','struct Ts { @ void st() { fn_01059308(h); fn_01059408(h); fn_00bcdc40(h); } ~Ts() { st(); } };\nstruct Tx {')
for v in ('{}',';'):
 for y in itertools.permutations(('f10 = 1;','f8 = 0; fc = 0;','f18 = 0;')):
  for z in ('P2 a1c;','P3 a1c;','int f1c, f20;'):
   for i in ('',' : f10(1)'):
    y2=' '.join(y)+(' f20 = 0; f1c = 0;' if z[0]=='i' else '')
    if i: y2=y2.replace('f10 = 1;','')
    both('00b0c968','00b0c9dc',v[0]+i+z+y2,B8+AR3+'struct B0 : stub_C { B0() {} virtual ~B0() %s };\nstruct Cv : B0 { int f8, fc, f10, f14, f18; %s Cv(); virtual ~Cv(); };\nCv::Cv()%s { %s }\n'%(v,z,i,y2),'Cv')
TY3={'i':'int f20[4], f30[4], f40[4];','p':'void *f20[4], *f30[4], *f40[4];','o':'Op f20[4], f30[4], f40[4];','x':'int f20[4]; void* f30[4]; u32 f40[4];','f':'int f20[3][4];'}
L2={'a':LP['a'],'g':'for (u32 i = 0; i < 4; i++) { f10[i] = K; f20[i] = 0; f30[i] = 0; f40[i] = 0; }','h':'for (int i = 0; i < 4; ++i) { f40[i] = 0; f30[i] = 0; f20[i] = 0; f10[i] = K; }','i':'for (int i = 0; i < 4; i++) { f20[i] = 0; f30[i] = 0; f40[i] = 0; f10[i] = K; }','j':'for (int i = 0; i < 4; i++) { f20[i] = f30[i] = f40[i] = 0; f10[i] = K; }','k':'f10[0] = K; f10[1] = K; f10[2] = K; f10[3] = K; for (int i = 0; i < 4; i++) { f20[i] = 0; f30[i] = 0; f40[i] = 0; }'}
for n,h in (('1',A1),('2',A2)):
 for t,ty in TY3.items():
  for k,l in L2.items():
   if t in 'o' and k!='k': continue
   if t=='f': l=l.replace('f30','f20[1]').replace('f40','f20[2]').replace('f20[i]','f20[0][i]')
   if t=='o': l='f10[0] = K; f10[1] = K; f10[2] = K; f10[3] = K;'
   for e in (0,1):
    both('00b0d3e8','00b0d4c4',n+t+k+str(e),B8+AR3+h+'struct Cv : B0 { float f10[4]; %s Ar<int> a50; Ar<int> a5c; %sCv(); virtual ~Cv(); };\nCv::Cv() { %s }\n'%(ty,'void rs() { %s } '%l.replace('K','1.0f') if e else '','rs();' if e else l.replace('K','1.0f')),'Cv')
if __name__=='__main__': main()
