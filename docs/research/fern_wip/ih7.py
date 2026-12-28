from ih3 import *; import itertools
b=open(S+'/hp/ih6.cpp').read(); init('00d191a0',b)
fr_=re.search(r'void fr\(El& e\) \{.*?\n',b).group(0)
P={}
i1=fr_.index('Hd h1(c'); i2=fr_.index('Hd h2(c'); i3=fr_.index('Hd h3(c'); i4=fr_.index('Hd h4(c') ; 
if fr_[i4-2]=='{': i4-=2
pre=fr_[:i1]; s1,s2,s3=fr_[i1:i2],fr_[i2:i3],fr_[i3:i4]; e4=fr_.rindex('TM->fst(p); }'); s4=fr_[i4:e4]; post=fr_[e4:]
print(pre,'|',s4,'|',post)
def uw(s): return s[2:].rstrip()[:-1] if s.startswith('{') else s
s4=uw(s4) if s4.startswith('{') else s4
J=[]
for m in range(16):
  A=[('{ %s } '%s if m>>k&1 else s) for k,s in enumerate((s1,s2,s3,s4))]
  J.append((b.replace(fr_,pre+''.join(A)+post),('blk',m)))
# nested: each later inside the block of the previous
for m in range(16):
  s=''; c=0
  for k,x in enumerate((s1,s2,s3,s4)):
    if m>>k&1: s+='{ '; c+=1
    s+=x
  J.append((b.replace(fr_,pre+s+' }'*c+' '+post),('nest',m)))
AI='static inline __attribute__((always_inline)) '
# each section its own helper
hp=''.join(AI+'void s%d(const Ca& c, Pm& em) { %s }\n'%(k+1,x.replace('e.m.','em.')) for k,x in enumerate((s1,s2.replace('ms(h2, e.m)','ms(h2, em)'),s3,s4)))
for m in range(1,16):
  y=pre+''.join(('s%d(c, e.m); '%(k+1) if m>>k&1 else x) for k,x in enumerate((s1,s2,s3,s4)))+post
  J.append((b.replace(AI+'void fr(',hp+AI+'void fr(').replace(fr_,y),('hlp',m)))
# lazily: declared up front via pointers not possible; extra locals
R=ev(J,out='hp/ih7',top=8); s=open(S+'/hp/ih7.cpp').read(); show(s,w=150); raw(s,n=0,m=16)
