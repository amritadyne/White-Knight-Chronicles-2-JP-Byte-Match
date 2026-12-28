import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n520 import *; from dual_c import comp; from ft import feat
def pad(t,n): return t.replace('int a = n.axis();','int a = n.axis(); '+''.join('((volatile int*)nd)[%d] = c_;'%(9+q) for q in range(n)))
if __name__=='__main__':
 for lp in 'da':
  for zz in '0ypD':
   print(lp,zz,[(n,feat(comp(SY3,pad(base(lp,'a',zz),n),HK))) for n in (0,2,4,6,8,12,16,20)])
