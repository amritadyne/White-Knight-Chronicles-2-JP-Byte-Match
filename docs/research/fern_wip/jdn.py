from jd6 import *
t=open(S+'/hp/jdL1.cpp').read(); init('00df32f0',t)
x="m_208 = (u8)(u32)s"; assert x in t
u=t; J=[]
T='(u32)this'
for f in ('m_208','m_156','m_205','m_160','m_164'):
  for v in ('(u8)#','(u16)#','(s8)#','# & 1','# + 1','# >> 1','# << 1','-#','~#','# | 1','(u32)(u64)#','(u32)((u64)# >> 1)','(u32)((u64)# >> 4)','(u32)((u64)# >> 32)','(u32)((u64)# & 15)','# & 15','# >> 4','# & ~15','# + 224','# + 136','# + 160','# - 16','# * 3','# + (u32)s','# - (u32)s','# ^ (u32)s','# & 0xffff0000'):
    J.append((u.replace(x,'%s = (__typeof__(%s))(%s)'%(f,f,v.replace('#',T))),(f,v)))
R=ev(J,out='hp/jdn',top=5); raw(open(S+'/hp/jdn.cpp').read(),n=0,m=40)
print(sorted([(r[1],r[0],r[2]) for r in R])[:12])
