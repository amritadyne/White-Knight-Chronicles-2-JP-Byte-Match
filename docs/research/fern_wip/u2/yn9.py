from alt import *
import bat,itertools
s=open(S+'/keep/hz_00af875c.cpp').read(); V=[]
i=s.index('struct Vx'); j=s.index('struct It3'); 
rest=s[j:]; rest=rest[rest.index('\n')+1:]
LP=re.search(r'\{ It3\* q = .*?const It3\* r = [^;]*; .*? \}',rest)[0]
LD='(__vector signed int)__builtin_altivec_lvx(%s, (void*)%s)'; SX='__builtin_altivec_stvx(%s, 0, (void*)%s);'
F1='struct Vx { float f[4]; Vx& operator=(const Vx& o) { '+SX%(LD%('0','&o'),'this')+' return *this; } };'
F2='struct __attribute__((aligned(16))) Vx { __vector float v; Vx& operator=(const Vx& o) { v = o.v; return *this; } };'
M=[]
for A in (F1,F2):
  M+=[A+' struct M2 { Vx a, b; M2& operator=(const M2& o) { __vector signed int x = %s, y = %s; %s %s return *this; } };'%(LD%('0','&o'),LD%('16','&o'),SX%('x','&a'),SX%('y','&b')),
  A+' struct M2 { Vx a, b; M2& operator=(const M2& o) { %s %s return *this; } };'%(SX%(LD%('0','&o'),'&a'),SX%(LD%('16','&o'),'&b')),
  A+' struct M2 { Vx a, b; M2& operator=(const M2& o) { const __vector float* w = (const __vector float*)&o; *(__vector float*)&a = w[0]; *(__vector float*)&b = w[1]; return *this; } };']
for m in M:
 for hd,H in (('int h[2];','h[0] = o.h[0]; h[1] = o.h[1];'),('int a, b;','a = o.a; b = o.b;'),('u32 h[2];','for (int j = 0; j < 2; j++) h[j] = o.h[j];')):
  for op in ('H m = o.m; v = o.v;','m = o.m; H v = o.v;',None):
   if op is None: st=m+' struct It3 { %s int pad[2]; M2 m; Vx v; };\n'%hd
   else: st=m+' struct It3 { %s int pad[2]; M2 m; Vx v; It3& operator=(const It3& o) { %s return *this; } };\n'%(hd,op.replace('H',H))
   V.append(s[:i]+st+rest.replace(LP,'{ D[i] = R[i]; }'))
r,D=bat.score('00af875c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:12]); bat.show('00af875c',D[o[0][1]],1100); open(S+'/keep/hy_00af875c.cpp','w').write(V[o[0][1]])
