import re,os,bat,itertools
S=os.environ['S']
for a in ('00a3f8d0','00a3fa6c'):
    s=open(S+'/keep/hj_%s.cpp'%a).read(); V=[]
    old='b.m_64 = o->m_24 + n + 4;'; assert old in s
    A1=['b.m_64 = b.m_0[0].b + b.m_0[1].b + b.m_0[2].b;','b.m_64 = o->m_24 + n; b.m_64 += 4;','u32 t = o->m_24 + n; b.m_64 = t + 4;','b.m_64 = o->m_24; b.m_64 += n; b.m_64 += 4;']
    B0='d.m_172 = r; d.m_164 = o->m_24; d.m_168 = r;'
    if B0 not in s: B0=re.search(r'd\.m_172 = [^;]*; d\.m_164 = [^;]*; d\.m_168 = [^;]*;',s)[0]
    A2=[B0,'d.m_172 = 0; d.m_164 = o->m_24; d.m_168 = 0;','d.m_168 = 0; d.m_164 = o->m_24; d.m_172 = 0;','d.m_164 = o->m_24; d.m_168 = 0; d.m_172 = 0;','d.m_164 = o->m_24; d.m_172 = 0; d.m_168 = 0;']
    m=re.search(r'(int|u32) r = ([^;]*); if \(r\) return r;',s); assert m
    A3=[m[0],m[0].replace('u32 r','int r'),'int r = %s; if (r) return r;'%m[2].replace('(u32)',''),'u32 r = %s; if (r) { u32 e = r; return e; }'%m[2]]
    last=s[s.rindex('return '):s.index('}',s.rindex('return '))]
    A4=[last,'u32 q2 = '+last[7:]+' return q2;']
    for x1,x2,x3,x4 in itertools.product(A1,A2,A3,A4): V.append(s.replace(old,x1).replace(B0,x2).replace(m[0],x3).replace(last,x4))
    r=[];D={}
    for i in range(0,len(V),40):
        rr,dd=bat.score(a,V[i:i+40],fl=['-O2']); r+=rr; D.update({i+k:v for k,v in (dd.items() if isinstance(dd,dict) else enumerate(dd))})
    b=r.index(min(r)); print(a,min(r),r[:16]); bat.show(a,D[b],900); open(S+('/gm/u2_%s.cpp' if min(r)==0 else '/keep/hj_%s.cpp')%a,'w').write(V[b])
