import os,re; S=os.environ['S']; from kp import *
s=open(S+'/w10.cpp').read(); i=s.index('struct Op_00bae268'); j=s.index('\n',s.index('#define OP')); a,b=s[:i],s[j:]
SD=['static Ib_00bae268* g_st[10]; static signed char g_op[8];\n#define OP g_op\n']
C=['g_st[sd] == 0 || g_st[sd] == this','g_st[t->sd] == 0 || g_st[t->sd] == t']
J=[]
for y in ('int','u32'):
 for m in range(2):
  T='t->' if m else ''; TH='t' if m else 'this'; c=f'g_st[{T}sd] == 0 || g_st[{T}sd] == {TH}'
  E=f' g_st[{T}sd] = {TH}; ++g_op[{T}sd];'
  for n,l in enumerate([f'for ({T}sd = 1; {T}sd < 8; ++{T}sd) if ({c}) break;',f'{T}sd = 1; do {{ if ({c}) break; }} while (++{T}sd < 8);',f'{T}sd = 0; while (++{T}sd < 8) if ({c}) break;',f'for ({T}sd = 0; ++{T}sd < 8; ) if ({c}) break;',f'{T}sd = 1; while ({T}sd < 8 && g_st[{T}sd] != 0 && g_st[{T}sd] != {TH}) ++{T}sd;',
   f'{T}sd = 1; while (g_st[{T}sd] != 0 && g_st[{T}sd] != {TH}) if (8 <= ++{T}sd) break;']):
   for lk in range(2):
    body=('Lk2 k(2); ' if lk else 'fn_00b97664(2); ')+l+E+('' if lk else ' fn_00b975e8(2);')
    f='struct Lk2 { int k; Lk2(int n) : k(n) { fn_00b97664(k); } ~Lk2() { fn_00b975e8(k); } };\n'+('extern "C" void ad(Ib_00bae268* t) { %s }\n'%body if m else 'void Ib_00bae268::ad() __asm__("ad");\nvoid Ib_00bae268::ad() { %s }\n'%body)
    aa=a.replace('int sd;','%s sd;'%y)
    if not m: aa=aa.replace('void tidy()','void ad() __asm__("ad"); void tidy()'); f=f.replace('void Ib_00bae268::ad() __asm__("ad");\n','')
    J.append((aa+SD[0]+f+b,(y,m,n,lk)))
R=run('00badcb0','ad',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:14])
open(S+'/w12.cpp','w').write(J[R[0][2]][0])
