from k3 import *
import os
S=os.environ['S']
print('-----')
CM='// Pool with parallel arrays: frees every array through the engine\'s block handles.\n'
KK=['struct K { void* a; u32 b, c; K(int) __asm__("fn_0002b48c"); };','struct K { u32 a, b, c; K(int) __asm__("fn_0002b48c"); };']
KB='extern "C" void fn_0002b8ec(K, void*, u32);\nstatic inline void Fr(int t, void* p, u32 n) { fn_0002b8ec(K(t), p, n); }\nstatic inline void Fc(const K& k, void* p, u32 n) { fn_0002b8ec(k, p, n); }\nstruct Mt { u32 h; char p[12]; };\nstruct Rec { char c[112]; };\n'
fs=[]
def fr(w,p,n): return {0:'fn_0002b8ec(K(tag), %s, %s);',1:'Fr(tag, %s, %s);',2:'Fc(K(tag), %s, %s);'}[w]%(p,n)
if 1:
  for k,w,z,inb,o in itertools.product(KK,(0,1,2),('a = 0; b = 0; c = 0; d = 0; e = 0; g = 0;','g = 0; e = 0; d = 0; c = 0; b = 0; a = 0;','a = b = c = d = e = g = 0;'),(0,1),(0,1)):
    nm=['a','b','c','d','e','g']; nn=['cnt * 16']*4+['cnt * 4','cnt']
    if w and k==KK[1]: pass
    body=' '.join('if (%s) %s'%(p,fr(w,p,n)) for p,n in zip(nm,nn))+' '+z
    tail='if (r) { %s r = 0; }'%fr(w,'r','(cnt * 112) & ~15')
    s=k+'\n'+KB+'struct P { u32 v; u32 ff; u32 cnt; int tag; Rec* r; u32 w; A0* a; A1* b; A2* c; A3* d; A4* e; A5* g; void ar() { %s } void rc() { %s TT } void go() { %s } };\nextern "C" void @(P* p) { p->go(); }\n'%(body,tail,'ar(); rc();' if inb else body+' '+tail+' TT')
    s=s.replace('A0*','void*').replace('A1*','void*').replace('A2*','void*').replace('A3*','void*').replace('A4*','void*').replace('A5*','void*')
    fs.append(s.replace('TT',('w = 0; tag = -1; ff = 0; cnt = 0;','ff = 0; cnt = 0; tag = -1; w = 0;')[o]))
r=G('00bddfa8',fs,D=50,th=2); print(r[1])
