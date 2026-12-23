from common import *; import struct
o=Original();F=load_functions(); M={int(l[:8],16) for l in open('/home/user/land/build/check_base25.log') if ' MATCH' in l}
hit={0:[],1:[]}
for a,n in F.items():
    if n>400: continue
    w=struct.unpack('>%dI'%(n//4),o.read(a,n//4*4))
    for i,x in enumerate(w):
        if x>>26==14 and x>>16&31==1 and 0<(x&0xffff)<0x8000:
            r=x>>21&31
            if r in(3,4,5,6,7,8,10): continue
            for y in w[i+1:i+4]:
                if y>>26 in (32,48,34,40) and y>>16&31==r and (y&0xffff)>0: hit[a in M].append((n,'%08x'%a)); break
                if y>>21&31==r or y>>26==18: break
for k in hit: h=sorted(set(hit[k])); print(k,len(h),h[:25])
