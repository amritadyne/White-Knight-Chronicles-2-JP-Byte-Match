import lc4; from lc4 import *
F.clear()
BB='struct Am : stub_C { Bf b; Am() {} };\nstruct A0 : Am { A0() {} virtual ~A0() {} };\nstruct B0 : A0 { int f10, f14; Ar<int> a18; B0() : f10(0), f14(0) {} virtual ~B0() {} };\n'
def inits(ks):
    for p in itertools.permutations(ks): yield 'b'+''.join(p),'',' '.join(x+' = 0;' for x in p)
    for i in range(1,len(ks)+1): yield 'i%d'%i,' : '+', '.join(x+'(0)' for x in ks[:i]),' '.join(x+' = 0;' for x in ks[i:])
for n,a,b in inits(['f24','f28','f2c']):
  for mem in ('int f24, f28, f2c;','int f24; P3 f28;','int f24, f28, f2c; @'):
    if mem=='int f24; P3 f28;' : b2=re.sub(r'f2[8c] = 0; ?','',b); a2=' : f24(0)' if a else ''
    else: a2,b2=a,b
    both('00b23bcc','00b23c64',n+str(len(mem)),B8+AR3+BB+'struct Cv : B0 { %s Cv(); virtual ~Cv(); };\nCv::Cv()%s { %s }\n'%(mem.replace(' @',''),a2,b2),'Cv')
D='struct Cv : B0 { int f24, f28, f2c, f30, f34, f38; Cv(); virtual ~Cv(); };\nCv::Cv()%s { %s }\n'
O=[['f24','f38','f28','f2c','f30','f34'],['f24','f28','f2c','f30','f34','f38'],['f38','f24','f28','f2c','f30','f34'],['f24','f34','f28','f2c','f30','f38'],['f28','f2c','f30','f34','f24','f38'],['f28','f2c','f30','f34','f38','f24']]
for i,o in enumerate(O):
  for j in range(6):
    p=o[j:]+o[:j]
    both('00b23d9c','00b23e40','%d%d'%(i,j),B8+AR3+BB+D%('',' '.join(x+' = 0;' for x in p)),'Cv')
E4='struct E4 { int a, b, c, d; E4() : a(0), b(0), c(0), d(0) {} };\nstruct E3 { int a; E4 e; int z; E3() : a(0), z(0) {} };\n'
both('00b23d9c','00b23e40','e4',B8+AR3+BB+E4+'struct Cv : B0 { int f24; E4 e; int f38; Cv(); virtual ~Cv(); };\nCv::Cv() { f24 = 0; f38 = 0; }\n','Cv')
both('00b23d9c','00b23e40','e4i',B8+AR3+BB+E4+'struct Cv : B0 { int f24; E4 e; int f38; Cv(); virtual ~Cv(); };\nCv::Cv() : f24(0), f38(0) {}\n','Cv')
CC={'a':'struct Am : stub_C { int f8; Am() {} };\n','b':'struct Am : stub_C { int f8; Ar<int> ac; Am() {} };\n'}
for a in ('Ar<int>','Ap<int>'):
 for i,y in enumerate(('f24 = 0; f28 = 1;','f28 = 1; f24 = 0;')):
  for ini in ('f8 = 0; ',''):
   for k,b in enumerate(('struct Am : stub_C { int f8; %s ac; %s a18; Am() {} virtual ~Am() {} };\nstruct Cv : Am { int f24; bool f28; P3 a2c; Cv(); virtual ~Cv(); };\n','struct Am : stub_C { int f8; %s ac; %s a18; int f24; bool f28; Am() {} virtual ~Am() {} };\nstruct Cv : Am { P3 a2c; Cv(); virtual ~Cv(); };\n','struct Am : stub_C { int f8; %s ac; %s a18; int f24; bool f28; P3 a2c; Am() {} virtual ~Am() {} };\nstruct Cv : Am { Cv(); virtual ~Cv(); };\n')):
     both('00b6b4b4','00b6b540',a+str(i)+str(k)+ini[:2],B8+AR3+b%(a,a)+'Cv::Cv() { %s%s }\n'%(ini,y),'Cv')
if __name__=='__main__': main()
