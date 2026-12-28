from tr import *
import os
S=os.environ['S']; b=open(S+'/g_beb.cpp').read()
D='// Destructor of an object holding a small owning array.\n'
for a,off,sz,de in (('00beb4f0',36,160,0),('00beb6f8',4,140,0),('00beb3e4',36,160,1),('00beb5ec',4,140,1)):
    s=D+b.replace('fn_00beb4f0','fn_'+a).replace('char q[36]','char q[%d]'%off).replace('char p[160]','char p[%d]'%sz)
    if de: s=s.replace('o->Obj::~Obj(); }','o->Obj::~Obj(); operator delete(o); }')
    from bls import bls
    s=s.replace('fn_0018af00',"fn_"+bls(a)[0]).replace('fn_00085244','fn_'+bls(a)[1])
    if go(a,[s],fl=['-O2','-fno-strict-aliasing'],D=9)[0]==0: open(S+'/q3/sn_%s.cpp'%a,'w').write(s)
def cp(a,b,txt):
    s=open(S+'/g_%s.cpp'%a).read(); s=txt+s.replace(a,b); 
    if go(b,[s])[0]==0: open(S+'/q3/sg_%s.cpp'%b,'w').write(s)
for a,b,t in (('00bd74b8','00bd74b8','// Deleting destructor; the object comes from the small-block heap.\n'),('00bd74b8','00bdeff4','// Deleting destructor; the object comes from the small-block heap.\n'),('00bd7500','00bd7500','// Sets the second entry of a two-entry reference block.\n'),('00bd7500','00be17c4','// Sets the second entry of a two-entry reference block.\n')): cp(a,b,t)
# message functions
W='''#include "wkc2.h"
struct Base { virtual void v0(); };
struct Err : Base { void* w; u32 x; Err(char* b, int n) __asm__("fn_00bc3aa0"); virtual ~Err() __asm__("fn_00bc3ad0"); Err& operator<<(const char* s) __asm__("fn_00bc3ab0"); };
struct ErrStream : Err { ErrStream(char* b, int n) __asm__("fn_00bc3aa0"); virtual void e0(); };
struct Sink { virtual void d0(); virtual void d1(); virtual void d2(); virtual void d3(); virtual int message(int t, u32 id, const char* s, const char* f, int l); };
extern Sink* g_01558b94;
extern "C" void @(void*)
{
    char buf[512]; ErrStream os(buf, 512); os << "%s";
    if (g_01558b94->message(3, 0x%x, buf, "D", %d)) { __asm__ volatile("tw 31,1,1"); }
}
'''
for a,m,i,l in (('00bdd4ac','getDataChunks not implemented',(21731<<16)|8484,39),('00bdd59c','samplePartialPose not implemented',(21731<<16)|8483,27)):
    s='// Unimplemented animation call: reports it through the error sink.\n'+W%(m,i,l)
    if go(a,[s],D=50)[0]==0: open(S+'/q3/sg_%s.cpp'%a,'w').write(s)
