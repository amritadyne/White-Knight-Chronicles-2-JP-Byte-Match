import sys; sys.argv=['x','1']
from ini3 import *
import re
def direct(s,a,pv):
    # the member itself, defined out of class
    m=re.search(r'\n    (int|bool) init\((.*?)\) \{\n(.*?)\n    \}\n\};',s,re.S)
    sig=re.sub(r'(const resource_ref&|resource_ref) value',pv+' value',m[2])
    s=s.replace(m[0],'\n    %s init(%s);\n};\n%s cache::init(%s) {\n%s\n}\n'%(m[1],sig,m[1],sig,m[3])); return s[:s.index('extern "C" %s fn_%s('%(m[1],a))]
if __name__=='__main__':
    for a,f in (('00bedea8','pkb'),('00bee29c','pkc')):
        T=bat.target(a); s=open(S+'/%s.cpp'%f).read()
        for pv in ('resource_ref','const resource_ref','const resource_ref&'):
          for v,V in enumerate(VTI[a]):
            t=re.sub(r'(struct (u4|q4|p4)[^\n]*?; )?struct resource_ref \{.*',lambda m:V,s,1); t=direct(t,a,pv); r=compf('_ZN5cache4init',v,t,['-O2'])
            if isinstance(r,str): print('x',ERR[-1][-200:]); continue
            d=bat.sc(T,r[1]); print(a,pv,v,d,len(r[1]))
            if d<12: open(S+'/dir_%s_%03d.cpp'%(a,d),'w').write(t)
