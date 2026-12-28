"""lcp.py ADDR FILE [MAX] [FLAGS...]: put a placeholder function with k string constants (k = 0..MAX) before the first function,
shifting the .LCn numbers that PRE's expression hash sees; prints score groups, best to $S/hp/lcp_ADDR.cpp"""
import sys,os,re; import gmk; from gmk import *; S=os.environ['S']
def pad(b,k,kind='s',at=None):
  if not k: return b
  if kind=='s': body=' '.join('p[%d] = "pad%d";'%(i,i) for i in range(k)); d='extern "C" void stub_lcp(const char** p) { %s }\n'%body
  else: d=''.join('extern int zq%d;'%i for i in range(k))+' extern "C" void stub_lcp(int** p) { %s }\n'%' '.join('p[%d] = &zq%d;'%(i,i) for i in range(k))
  if at is None:
    m=re.search(r'#include "wkc2.h"[^\n]*\n',b); at=m.end() if m else 0
  return b[:at]+d+b[at:]
if __name__=='__main__':
  a,f=sys.argv[1:3]; mx=int(sys.argv[3]) if len(sys.argv)>3 else 60
  if len(sys.argv)>4: gmk.FL[:]=sys.argv[4:]
  else: gmk.FL[:]=['-O3','-fno-strict-aliasing','-fno-exceptions']
  b=open(f).read(); init(a,b); ev([(pad(b,k,q),(q,k)) for q in 'sg' for k in range(mx)],out='hp/lcp_'+a,top=12)
