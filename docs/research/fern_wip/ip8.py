from hv1 import *
import gmk
b=open(S+'/hp/ip6.cpp').read(); init('00f38c28',b)
k0=b.index('struct Fe {'); k1=b.index('extern __thread TN*'); tn=b[k0:k1]; e=b.index('#define TM TT')
rest=b[e:].replace('#define TM TT','')
hd=b[:b.index('struct TM_ {')]; mid=b[b.index('#define TM hk'):b.index('#undef TM')]; mid=mid[mid.index('\n')+1:]
s=hd+tn.replace('u32 p[9];','void* al(int n, int cls) __asm__("fn_00c8f588"); u32 p[9];')+'extern __thread TN* hkThreadMemory__s_threadMemoryInstance;\n#define TM hkThreadMemory__s_threadMemoryInstance\n#define TT TM\n'+mid+rest
open(S+'/hp/ip8.cpp','w').write(s)
O=O_(s); 
if not O:
  import subprocess,glob; print(subprocess.run([glob.glob('tools/ppu-gcc/bin/*g++')[0],'-maltivec','-mabi=altivec','-Iinclude','-S','-o','/dev/null',S+'/hp/ip8.cpp','-O3'],capture_output=True,text=True).stderr[:800])
else: print(cnt(gmk.NT,nz(O)),cnt(gmk.TG,O)); raw(s,n=1,m=30)
