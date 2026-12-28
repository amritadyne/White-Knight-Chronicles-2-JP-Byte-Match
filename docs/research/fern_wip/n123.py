import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
src=open(S+'/n122.py').read()
b=src[src.index("a='00fdd984'"):src.index('# 5')]; b=b.replace("; i=s.index('struct Wc_%s {'%a); \n","\n").replace("J=[(s[:i]","i=s.index('struct Wc_%s {'%a); J=[(s[:i]")
exec(b)
a='00cdadfc'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
o='a.m_size--; a.m_data[i] = a.m_data[a.m_size];'; assert o in x
for n in ('a.m_size--; a[i] = a[a.m_size];','a.m_size--; a.m_data[i] = a[a.m_size];','a.m_size--; a[i] = a.m_data[a.m_size];','int k = --a.m_size; a.m_data[i] = a.m_data[k];','int k = a.m_size - 1; a.m_size = k; a[i] = a[k];','void** d = &a.m_data[i]; a.m_size--; *d = a.m_data[a.m_size];','void** d = a.m_data; a.m_size--; d[i] = d[a.m_size];','int j = i; a.m_size--; a.m_data[j] = a.m_data[a.m_size];','a.m_size--; void* q = a.m_data[a.m_size]; a.m_data[i] = q;'):
  for lp in (0,1,2):
    y=x.replace(o,n)
    if lp==1: y=y.replace('if (a[i] == p)','if (a.m_data[i] == p)')
    if lp==2: y=y.replace('void rm(hkArray_%s<void*>& a, int i) {'%a,'void rm(hkArray_%s<void*>& a, int i0) { int i = i0;'%a)
    J.append((y,(n,lp)))
sy='_ZN11DF_%s1rEPv'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00a5dabc'; J=[]
for z in range(1<<3):
 for rt in ('if (%s) return 0; return -21;','if (!(%s)) return -21; return 0;','return (%s) ? 0 : -21;','int r = -21; if (%s) r = 0; return r;'):
  T=['int','int','int']; T=['u32' if z>>k&1 else 'int' for k in range(3)]
  c='fn_00a4163c(h, o + 0) && fn_00a4176c(h, o + 4) && fn_00a4163c(h, o + 8) && fn_00a4189c(h, o + 12)'
  J.append(('#include "wkc2.h"\nextern "C" { %s fn_00a4163c(void*, char*); %s fn_00a4176c(void*, char*); %s fn_00a4189c(void*, char*); }\nint f_%s(void* h, char* o) { %s }\n'%(*T,a,rt%c),(T,rt)))
 for c in ('(int)fn_00a4176c(h, o + 4)','fn_00a4176c(h, o + 4) != 0'):
  T=['u32' if z>>k&1 else 'int' for k in range(3)]; T[1]='void*'
  cc='fn_00a4163c(h, o + 0) && %s && fn_00a4163c(h, o + 8) && fn_00a4189c(h, o + 12)'%c
  J.append(('#include "wkc2.h"\nextern "C" { %s fn_00a4163c(void*, char*); %s fn_00a4176c(void*, char*); %s fn_00a4189c(void*, char*); }\nint f_%s(void* h, char* o) { if (%s) return 0; return -21; }\n'%(*T,a,cc),(T,c)))
sy='_Z10f_%sPvPc'%a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
