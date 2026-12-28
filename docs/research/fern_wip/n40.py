import os,re,swd,bat
S=os.environ['S']; fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
s=open(S+'/q3/hk3_00c9d710.cpp').read(); H=s[:s.index('extern "C"')]
s8=open(S+'/q3/hk3_00c9e8e0.cpp').read(); H8=s8[:s8.index('extern "C"')]
su=open(S+'/q3/hk3_00c9e500.cpp').read(); HU=su[:su.index('extern "C"')]
HV=H.replace('long long w;','Uint64 w;').replace('long long& out','Uint64& out').replace('long long v = 0; char neg','Uint64 v = 0; char neg')
HW=[h.replace(q,'') for h in (HU,HV) for q in ('','const char* p = b + i; ')]
HW+=[h.replace('v = v * base + d;','v = base * v + d;') for h in HW]
os.remove(S+'/q3/hk3_00c9d710.cpp')
for a,t,hs in (('00c9d710','int',[H,H8]),('00c9dd10','short',[H,H8]),('00c9e108','u16',[H,H8]),('00c9ecd8','u32',[H,H8]),('00c9e8e0','long long',[H8,H]),('00c9e500','Uint64',HW)):
    best=(999,)
    for n,h in enumerate(hs):
      for pad in ('','typedef int pad_t;\n','struct Istream;\n'):
        x=h.replace('typedef unsigned long long Uint64;\n','typedef unsigned long long Uint64;\n'+pad)+'extern "C" Istream* fn_%s(Istream* t, %s& out) { readNumber(t->s, out); return t; }\n'%(a,t)
        q=swd.compf('fn_'+a,5,x,fl); c=bat.sc(bat.target(a),q[1])
        if c<best[0]: best=(c,n,pad,x)
    print(a,best[:3])
    if best[0]==0: open(S+'/q3/hk3_%s.cpp'%a,'w').write(best[3])
