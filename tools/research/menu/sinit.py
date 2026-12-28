# static initializer listing -> C source (function form): python3 sinit.py ADDR...
import sys,re,subprocess
sys.path.insert(0,'/tmp/claude-0')
exec(open('build/heron/hd.py').read())
def conv(a):
    o=subprocess.run(['python3','tools/research/menu/ls.py',a],capture_output=True,text=True).stdout.replace(' | ','|')
    P=o.strip().split('|'); P[0]=P[0].split(' ',2)[2]
    P=[re.sub(r'^\d+ (?=[a-z])','',p) for p in P]
    k=[i for i,p in enumerate(P) if p.startswith('bne -> ')][1]
    e=[i for i,p in enumerate(P) if p.startswith('b -> ')][-1]
    body=P[k+1:e]; tail=P[e+1:]
    base=re.match(r'toc (r\d+) = (\w+)',next(p for p in body if p.startswith('toc'))); br,ba=base.groups()
    R={}; F={}; ext={}; st=[]; fn={}; since=set(); nv=0; reg=[]; out=[]; used=set()
    def V(r): return R.get(r)
    def flush():
        nonlocal reg
        out.append(('S',reg)); reg=[]
    for p in body:
        m=re.match(r'toc (r\d+) = (\w+)(?: "(.*)")?',p)
        if m:
            r,ad,s=m.groups(); since.add(r)
            if ad==ba: R[r]=('b',0)
            else: R[r]=('s','"%s"'%s if s is not None else None,ad)
            continue
        m=re.match(r'lit (f\d+) = (\S+)',p)
        if m: F[m[1]]=(m[2] if '.' in m[2] or 'e' in m[2] else m[2]+'.0')+'f'; since.add(m[1]); continue
        m=re.match(r'li(s?) (r\d+),(-?\d+)$',p)
        if m: R[m[2]]=('i',int(m[3])<<(16 if m[1] else 0)); since.add(m[2]); continue
        m=re.match(r'ori (r\d+),(r\d+),(\d+)',p)
        if m: R[m[1]]=('i',(R[m[2]][1]&0xffffffff)|int(m[3])); since.add(m[1]); continue
        m=re.match(r'(mr|ext|extsw|zxw|clrldi) (r\d+),(r\d+)',p)
        if m: R[m[2]]=R[m[3]]; since.add(m[2]); continue
        m=re.match(r'addi (r\d+),(r\d+),(-?\d+)',p)
        if m: R[m[1]]=('b',R[m[2]][1]+int(m[3])) if R[m[2]][0]=='b' else ('sa',R[m[2]][2],(R[m[2]][3] if len(R[m[2]])>3 else 0)+int(m[3])) if R[m[2]][0]=='s' else ('?',p); since.add(m[1]); continue
        m=re.match(r'(lwz|lhz|lbz|lha) (r\d+),(\d+)\((r\d+)\)',p)
        if m:
            s=R[m[4]]
            if s[0]=='b': R[m[2]]=('o',s[1]+int(m[3])); since.add(m[2]); continue
            ad=s[2]; ty={'lwz':'u32','lhz':'u16','lbz':'u8','lha':'s16'}[m[1]]
            ext.setdefault(ad,(ty,set()))[1].add(int(m[3])); R[m[2]]=('g',ad,int(m[3])); since.add(m[2]); continue
        m=re.match(r'lfs (f\d+),(\d+)\((r\d+)\)',p)
        if m and R[m[3]][0]=='b': F[m[1]]='t->f%d'%(R[m[3]][1]+int(m[2])); since.add(m[1]); continue
        if m: ad=R[m[3]][2]; ext.setdefault(ad,('float',set()))[1].add(int(m[2])); F[m[1]]='g_%s[%d]'%(ad,int(m[2])//4); since.add(m[1]); continue
        m=re.match(r'f(mul|div|add|sub)s (f\d+),(f\d+),(f\d+)',p)
        if m: F[m[2]]='%s %s %s'%(F[m[3]],{'mul':'*','div':'/','add':'+','sub':'-'}[m[1]],F[m[4]]); since.add(m[2]); continue
        m=re.match(r'st(w|h|b|fs) ([rf]\d+),(\d+)\((r\d+)\)',p)
        if m:
            D=R[m[4]]; v=F[m[2]] if m[1]=='fs' else R[m[2]]
            if D[0]=='s': reg.append(((D[2],int(m[3])),m[1],v)); continue
            if D[0]=='?': raise Exception(p)
            o_=D[1]+int(m[3]); v=F[m[2]] if m[1]=='fs' else R[m[2]]
            reg.append((o_,m[1],v)); continue
        m=re.match(r'bl (\w+)',p)
        if m:
            flush(); f=m[1]; args=[]; ty=[]
            for i in range(3,11):
                if 'r%d'%i in since:
                    v=R['r%d'%i]; args.append(v); 
                else: break
            fa=[F['f%d'%i] for i in range(1,5) if 'f%d'%i in since and all('f%d'%j in since for j in range(1,i+1))]
            K={'fn_000769b4':6,'fn_00bc86f0':6}; args=args[:K.get(f,1 if f[3:9] in('00bc2e','00bc80') else 9)]
            if f in K: fa=[]
            nv+=1; out.append(('C',f,args,fa,nv)); R={k_:v for k_,v in R.items() if int(k_[1:])>13}; F={k_:v for k_,v in F.items() if int(k_[1:])>13}
            R['r3']=('r',nv); F['f1']='@%d@'%nv; since=set(); continue
        raise Exception('? '+p)
    flush()
    return body,out,ext,ba,tail
def gen(a,mode):
    body,out,ext,ba,tail=conv(a)
    fld={}; pro={}; oth={}
    def ex(v,want='u32'):
        if isinstance(v,str): return v
        if v[0]=='i': return '%du'%(v[1]&0xffffffff) if v[1]>0x7fffffff or v[1]<-1000 else str(v[1])
        if v[0]=='s': return v[1] if v[1] is not None else 'g_%s'%v[2]
        if v[0]=='sa': return '(void*)((char*)g_%s + %d)'%(v[1],v[2])
        if v[0]=='g': return 'g_%s[%d]'%(v[1],v[2]//{'u32':4,'u16':2,'u8':1,'s16':2}[ext[v[1]][0]])
        if v[0]=='o': return 't->f%d'%v[1]
        if v[0]=='b': return '&t->f%d'%v[1]
        if v[0]=='r': return '@%d@'%v[1]
        raise Exception(v)
    tmp=set(); src=[]; calls={}; done=set(); T={'w':'u32','h':'u16','b':'u8','fs':'float'}; pend=[]
    n=len(out)
    for k,x in enumerate(out):
        if x[0]=='C':
            _,f,args,fa,nv=x; al=[ex(v) for v in args]; tl=['const char*' if v[0]=='s' and v[1] else 'void*' if v[0] in('b','sa') or v[0]=='s' else 'int' for v in args]
            pro[f]=[('void'),tl+['float']*len(fa)]
            s='%s(%s)'%(f,', '.join(al+fa)); 
            # value stored in next region?
            nx=out[k+1][1] if k+1<n and out[k+1][0]=='S' else []
            later=sum(ex(v).count('@%d@'%nv) for y in out[k+1:] if y[0]=='S' for o,t,v in y[1]) if 1 else sum('@%d@'%nv in (ex(v)) for y in out[k+1:] if y[0]=='S' for o,t,v in y[1])
            hit=[i for i,(o,t,v) in enumerate(nx) if '@%d@'%nv in ex(v)]
            if hit:
                i=hit[0]; o,t,v=nx[i]; pro[f][0]='float' if t=='fs' else 'u32'
                if isinstance(o,tuple) or later>1:
                    pro[f][0]='float' if t=='fs' else 'u32'; src.append('%s v%d = %s;'%(pro[f][0],nv,s)); tmp.add(nv)
                else: src.append('t->f%d = %s;'%(o,ex(v).replace('@%d@'%nv,s))); fld[o]=T[t]; nx.pop(i)
            elif later: pro[f][0]='u32'; src.append('u32 v%d = %s;'%(nv,s)); tmp.add(nv)
            else: src.append(s+';')
        else:
            L=x[1]; V4={o:v for o,t,v in L if t=='w' and not isinstance(o,tuple) and not isinstance(v,str) and v[0]=='g' and v[1]=='014a54cc'}; ob={o:v for o,t,v in L if t=='w'}
            blk=[]
            for o in sorted(V4):
                if V4[o][2]==0:
                    q=[o]; p=o-16
                    while p in ob and all(p+4*i in ob and p+4*i not in V4 for i in range(4)) and ob[p][0]=='s': q.insert(0,p); p-=16
                    blk.append((q[0],len(q)-1,o))
            dead={}
            for b,n_,e in blk:
                for i in range(b,e+16,4): dead[i]=b
            bt={}
            for b,n_,e in blk: fld[b]=('Bl<%d>'%n_,16*n_+16); bt[b]=' '.join('t->f%d.p[%d].set(%s);'%(b,i,', '.join(ex(ob[b+16*i+4*j]) for j in range(4))) for i in range(n_))+' t->f%d.v = g_014a54cc;'%b
            seen=set()
            HK={'011af920':0,'011af924':1,'011af91c':2,'011af910':6,'011af8d4':7,'011af8d0':8,0xfff5b2ff:3,0xf0ed83ff:4,0xffe67dff:5}
            def hk(v):
                if isinstance(v,str): m=re.match(r'g_(\w+)\[0\]',v); return HK.get(m[1]) if m else None
                return HK.get(v[1]) if v[0]=='g' else HK.get(v[1]&0xffffffff) if v[0]=='i' else None
            H=[x for x in L if hk(x[2]) is not None]
            H=sorted(H,key=lambda x:hk(x[2])) if len(H)>=8 else []
            L=[x for x in L if x not in H]
            if mode==1: L=sorted(L,key=lambda x:(isinstance(x[0],tuple),x[0]))
            if mode==2 and L: L=L[1:]+L[:1]
            if mode==3: L=L[::-1]
            L=H+L
            for o,t,v in L:
                if o in dead:
                    if dead[o] not in seen: seen.add(dead[o]); src.append(bt[dead[o]])
                    continue
                ty=T[t]
                if not isinstance(v,str) and v[0]=='s': ty='const char*'
                if not isinstance(v,str) and v[0]=='b': ty='void*'
                if isinstance(o,tuple):
                    k2=o[0]+{'w':'','fs':'f','h':'h','b':'b'}[t]; oth.setdefault(o[0],ty if ty!='const char*' else 'u32'); src.append('g_%s[%d] = %s;'%(o[0],o[1]//4,('(u32)' if ty=='const char*' else '')+ex(v))); continue
                fld[o]=ty; src.append('t->f%d = %s;'%(o,ex(v)))
    for x in out:
        if x[0]=='C':
            for v in x[2]:
                if v[0]=='b': fld.setdefault(v[1],'char')
    s='struct V4 { u32 a, b, c, d; }; extern "C" { extern V4 g_014a54cc; } struct Pp { const char* s; u32 n; u32 t; u32 v; void set(const char* q, u32 m, u32 k, u32 x) { s = q; n = m; t = k; v = x; } }; template<int N> struct Bl { Pp p[N]; V4 v; }; struct T { '; p=0; sz={'u32':4,'float':4,'const char*':4,'void*':4,'u16':2,'u8':1,'char':1}
    for o in sorted(fld):
        if isinstance(fld[o],tuple): sz[fld[o][0]]=fld[o][1]; fld[o]=fld[o][0]
        if o>p: s+='char z%d[%d]; '%(p,o-p)
        s+='%s f%d; '%(fld[o],o); p=o+sz[fld[o]]
    s+='}; extern "C" { extern T g_%s; '%ba
    for ad,ty in oth.items(): s+='extern %s g_%s[]; '%(ty,ad)
    for ad,(ty,_) in ext.items():
        if ad!='014a54cc': s+='extern const %s g_%s[]; '%(ty,ad)
    if 'g_011aff30' in ' '.join(src): s+='extern char g_011aff30[]; '
    post=''
    tr={}
    d=[]
    for q in tail:
        m=re.match(r'addi r3,(r\d+),(\d+)',q)
        if m: tr=int(m[2])
        m=re.match(r'mr r3,r\d+',q)
        if m: tr=0
        m=re.match(r'bl (\w+)',q)
        if m: d.append('%s(&g_%s.f%d);'%(m[1],ba,tr)); pro[m[1]]=['void',['void*']]
    for ad,ty in oth.items(): post+='%s g_%s[500] = {1}; '%(ty,ad)
    for f,(r,al) in pro.items(): s+='%s %s(%s); '%(r,f,', '.join(al))
    s+='} '+post+'T g_%s; static inline void ct(T* t) { %s } extern "C" void fn_@A(int a, int b) { if (a == 1 && b == 65535) ct(&g_%s); if (a == 0 && b == 65535) { %s } }'%(ba,re.sub(r'@(\d+)@',r'v\1',' '.join(src)),ba,' '.join(d))
    return s
def main():
    for a in sys.argv[1:]:
        try: v=[gen(a,m) for m in (0,1,2,3)]
        except Exception as e:
            import traceback; print(a,traceback.format_exc()[-300:]); continue
        import difflib
        # one alternative group holding whole texts
        add(a,'@{'+'@|'.join(v)+'@}')
    save('/tmp/claude-0/vsi.py')
if __name__=='__main__': main()
