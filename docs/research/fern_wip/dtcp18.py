import glob,os,re
S=os.environ['S']
CL=['Bs','M1','M2','D','E','T','It','Bk','Arr','Z_','Rt','Em','Ptr','Own','Item','M','Q','V','W','Vc','S_','St','Z','P_','Bx','U','G1','G2','C_','E_']
LANDED=set(open(S+'/m_now.txt').read().split())
PF=lambda p:{'u2_':'sg_','x2_':'x2_','o3_':'o3_','hk3':'hk3_','sn_':'sn_'}[os.path.basename(p)[:3]]
n=0; done=set(); SY=[]
for p in sorted(glob.glob(S+'/hkok/*.cpp')+glob.glob(S+'/gm/*.cpp'),key=lambda p:(os.path.basename(p)[-12:],p)):
    s=open(p).read(); tags=re.findall(r'^// as (\S+) ([0-9a-f]{8}).*$',s,re.M)
    tags=[t for t in dict.fromkeys(tags) if t[1] not in done]
    tags=[t for t in tags if t[1] not in LANDED or (t[0].startswith('._GLOBAL__') and '/gm/' in p)]
    if not tags: continue
    a=tags[0][1]; body=s[:s.index('// as')]
    names=sorted(set(re.findall(r'\b(?:struct|class|union) (?:__attribute__\(\(aligned\(16\)\)\) )?(\w+)',body))-{'__attribute__','RefBase','Ref','Res','RefItem','RefArr','RefBlock'})
    m={}
    for x in names: m[x]=f'{x.rstrip("_")}_{a}'
    for x in names:
        if re.search(r'(?m)^(?:inline )?(?:__attribute__\(\(noinline\)\) )?'+x+'::~?'+x,body) and not re.search(r'// as \S*\d'+x+'[DC][012]E',s): m[x]='stub_'+m[x]
    def rn(t): return re.sub(r'(?<![\w"])('+'|'.join(map(re.escape,m))+r')(?!\w)',lambda k:m[k[1]],t) if m else t
    body=rn(body)
    if any(t[0].startswith('._Z1f') for t in tags): body=re.sub(r'(?m)^(?!struct|static|template|inline|extern)([^(\n]*\b)f\(',lambda k:k[1]+'f_'+a+'(',body)
    if a=='00ae4374': body=re.sub(r'(?<![\w.>])f\(t\)','f_'+a+'(t)',body)
    body=re.sub(r'(?m)^template struct (\w+<\w+>);',r'template \1& \1::operator=(const \1&);',body)
    def sym(t):
        return re.sub(r'(?<=[NK\dRPv])(\d+)([A-Za-z_]\w*)',lambda k:k[0],t) if False else ''.join(t)
    def fix(t):
        out='';i=0
        while i<len(t):
            k=re.match(r'\d+',t[i:])
            if k and not (i and t[i-1] in 'ST' and re.match(r'\d+_',t[i:])) and not (i and t[i-1] in 'CD' and re.match(r'[012]E',t[i:])) and (i==0 or not t[i-1].isdigit()) :
                L=int(k[0]); w=t[i+len(k[0]):i+len(k[0])+L]
                if w in m: out+=f'{len(m[w])}{m[w]}'; i+=len(k[0])+L; continue
                if len(w)==L and re.match(r'[A-Za-z_]',w): out+=k[0]+w; i+=len(k[0])+L; continue
            out+=t[i]; i+=1
        return out
    for z in set(re.findall(r'static __attribute__\(\(noinline\)\) [^(;{]*?\b(fn_[0-9a-f]{8})\(',body)):
        if not any(z in t[0] for t in tags): body=re.sub(r'\b'+z+r'\b','stub_'+z,body)
    if 'stub_any()' in body and not re.search(r'void stub_any\(',body): body=re.sub(r'(?m)^(extern "C" \{ static __attr)',r'extern "C" void stub_any();\n\1',body,count=1)
    # variables named like stubs of globals: per file unique
    t=body.rstrip()+'\n'
    nm={x[0] for x in tags}
    for sy,ad in tags:
        if ad not in ('00cca938',) and sy.endswith('D2Ev') and sy[:-4]+'D1Ev' not in nm: sy=sy[:-4]+'D1Ev'
        z=fix(sy).replace('._Z1f','._Z10f_'+a,1); t+=f'// as {z} {ad}\n'; done.add(ad)
        if not re.match(r'\.(fn_|stub_)',z): SY.append(f'{ad} '+('src/game/%s%s.cpp:'%(PF(p),a) if re.match(r'\._(Z41__static|GLOBAL__)',z) else '')+z)
        if 'C2E' in z and sy.replace('C2E','C1E',1) not in nm: SY.append(f'{ad} '+z.replace('C2E','C1E',1))
    open(f'{S}/hand/'+(PF(p) if '/gm/' in p else 'dtor_' if 'hkok' not in p or a<'00100000' else 'u1_' if '00ac7000'<=a<'00ae0000' else 'u2_' if '00ae0000'<=a<'00ae8300' else 'o3_' if a<'00b8b000' else 'o3_' if '00c5f000'<=a<'00c86000' else 'hk3_' if open(p).readline().startswith('// flags: -O3 -fno-strict') else 'hklock_')+f'{a}.cpp','w').write(t); n+=1
print(n,len(done))
open(S+'/hand_syms.txt','w').write('\n'.join(SY)+'\n')
