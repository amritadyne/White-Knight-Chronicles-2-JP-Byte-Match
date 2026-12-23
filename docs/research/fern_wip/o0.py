import sys,struct,re,collections; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab,lift; import permute as P; lab.init(); W=lab.W
m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
why={int(l.split()[0],16):l.split(None,2)[2].strip()[:40] for l in open('/tmp/claude-0/s/551377546439/scratchpad/why5.txt')}
A=[];O=[]
for a,z in W['F'].items():
    w=struct.unpack(f'>{z//4}I',W['o'].read(a,z))
    al=any(x>>26==31 and (x>>1)&0x3ff==181 and (x>>16)&31==1 for x in w)
    fr=0x7C3F0B78 in w[:16]   # mr r31,r1
    if al: A.append((a,z))
    elif fr: O.append((a,z))
for n,L in (('alloca',A),('r31 frame',O)):
    U=[(a,z) for a,z in L if a not in m]; print(n,len(L),'unmatched',len(U),sum(z for a,z in U),collections.Counter(why.get(a,'lifts') for a,z in U).most_common(5)); C=collections.Counter(a>>16 for a,z in U); print({hex(k):v for k,v in C.most_common(14)}); print([('%08x'%a,z) for a,z in sorted(U,key=lambda t:t[1])[:12]])
print([P.flags_at(a) for a,z in O[:3]],[P.flags_at(a) for a,z in O if a in m][:3])
