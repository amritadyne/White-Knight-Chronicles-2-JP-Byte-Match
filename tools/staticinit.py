"""Static initializers of the game's files as real C++ (src/init/).

GCC makes `__static_initialization_and_destruction_0(int, int)` from a file's
global objects. The game's are all of one kind: two one-byte objects of a
header (constructed and destroyed), nine constants of another header (four
members `= kFloat`, three colours, a short, two more floats), then the file's
own `static int id = Find(table, "name", 0, -1, 0, 0);`, copies of those,
{string, a, b, c} records, 16-byte constants copied, and a table object over
an array of ids. The tool walks the function (constants, addresses and calls
followed symbolically), writes those globals and keeps what matches exactly.

The names are not written out: a literal holding the string's address stands
for each (a literal, not an extern: GCC allocates registers differently).

What decides the match:
- the globals share one .bss block, laid out in the order the compiler first
  sees each used: the initializer's own come in source order, those that
  earlier functions of the file used come first. stub_place() stands for
  those functions: it takes every address in the original's order;
- so the source order is the address order for what lies after the header
  objects, and the order of the calls for what lies before (FORMS).

Every file's function has the same symbol, so config/symbols.txt maps it as
`<address> <source path>:<symbol>`.

    python3 tools/staticinit.py [--dry] [-v] [hex addresses]
    python3 tools/staticinit.py build/try/init_<address>.cpp    # a file edited by hand: kept if exact
--dry only writes the closest version to build/try/init_<address>.cpp.
"""
import bisect
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import compare, compile_texts, reloc_masks
from common import OPD, ROOT, Object, Original, load_functions

SYMBOL = '._Z41__static_initialization_and_destruction_0ii'
OUT = ROOT / 'src' / 'init'

O=Original(); F=load_functions()
b=O.read(*OPD); tocs=dict(struct.unpack_from('>II',b,i) for i in range(0,len(b)-7,8)); starts=sorted(tocs)
s16=lambda x:(x&0xffff^0x8000)-0x8000
class Fail(Exception): pass
def toc_of(a):
    if a in tocs: return tocs[a]
    k=bisect.bisect(starts,a); return tocs[starts[min(k,len(starts)-1)]]
def target(a,i,x): return (a+4*i+(((x&0x3fffffc)^0x2000000)-0x2000000))&0xffffffff
CTL={0x2f830001:1,0x2f830000:0}
def walk(a):
    'events of the init block and the destroy block: (call,target,args,n) (store,addr,value,size)'
    s=F[a]; w=struct.unpack('>%dI'%(s//4),O.read(a,s)); toc=toc_of(a)
    # split by control flow: follow from entry with a0=1, then a0=0
    def run(a0):
        r={k:None for k in range(32)}; f={}; v={}; r[1]=('sp',0); r[2]=('toc',0); r[3]=('c',a0); r[4]=('c',0xffff)
        ev=[]; cr={}; i=0; n=0; steps=0; ctr=None; mem={}
        def add(v,k):
            if v is None: raise Fail('base ?')
            if v[0]=='c': return ('c',s32(v[1]+k))
            if v[0] in('g',): return ('g',v[1]+k)
            if v[0] in('sp','toc'): return (v[0],v[1]+k)
            raise Fail('add %s'%(v,))
        s32=lambda z:((z+0x80000000)&0xffffffff)-0x80000000
        while i<len(w):
            steps+=1
            if steps>60000: raise Fail('steps')
            x=w[i]; op,d,b,c=x>>26,x>>21&31,x>>16&31,x>>11&31
            j=i+1
            if op==11: 
                if r[b] is None or r[b][0]!='c': raise Fail('cmp %d'%i)
                cr[d>>2]=(r[b][1]>s16(x))-(r[b][1]<s16(x))
            elif op==31 and x>>1&0x3ff==0 and r[b] and r[c] and r[b][0]==r[c][0]: cr[d>>2]=(r[b][1]>r[c][1])-(r[b][1]<r[c][1])
            elif op==16:
                bo,bi=d,b; t=i+(s16(x&0xfffc)>>2)
                if bo&0x1c in(0x10,0x18) or bo in (16,24,25): 
                    ctr=('c',ctr[1]-1); taken=ctr[1]!=0
                else:
                    q=cr[bi>>2]; bit=[q<0,q>0,q==0,0][bi&3]; taken=bit if bo&8 else not bit
                if taken: j=t
            elif op==18 and not x&1: j=i+((((x&0x3fffffc)^0x2000000)-0x2000000)>>2)
            elif op==18:
                t=target(a,i,x); 
                ev.append(('call',t,{**{k:r[k] for k in range(3,11)},'f1':f.get(1)},n,i)); 
                for k in [0]+list(range(3,13)): r[k]=None
                f={1:('rf',n)}; r[3]=('r',n); n+=1
            elif x==0x4e800020: return ev
            elif op==14: 
                if d!=1: r[d]=add(r[b],s16(x)) if b else('c',s16(x))
            elif op==15: r[d]=add(r[b],s16(x)<<16) if b else('c',s32(s16(x)<<16))
            elif op in(24,25,26,27,28):
                y=x&0xffff
                if y==0: r[b]=r[d]
                elif r[d] and r[d][0]=='c':
                    z=r[d][1]&0xffffffff
                    r[b]=('c',s32({24:z|y,25:z|y<<16,26:z^y,27:z^y<<16,28:z&y}[op]))
                else: raise Fail('logic %d'%i)
            elif op in(32,48,58,50,40,34):
                y=s16(x&0xfffc) if op==58 else s16(x)
                m=add(r[b],y) if b else None
                if op==58 and d==2: pass
                elif m[0]=='toc' and op in(48,50): f[d]=('flit',struct.unpack('>f' if op==48 else '>d',O.read(toc+m[1],4 if op==48 else 8))[0])
                elif m[0]=='toc': r[d]=('g',struct.unpack('>I',O.read(toc+m[1],4))[0])
                elif m[0]=='sp': r[d]=mem.get(m[1])
                elif m[0]=='g': (f if op in(48,50) else r)[d]=('load',m[1],{32:'i',48:'f',50:'d',58:'l',40:'h',34:'b'}[op])
                else: raise Fail('load')
            elif op in(36,38,44,52,54,62):
                y=s16(x&0xfffc) if op==62 else s16(x); m=add(r[b],y)
                if m[0]=='sp': mem[m[1]]=r[d]
                elif m[0]=='g': ev.append(('store',m[1],(f.get(d) if op in(52,54) else r[d]),{36:4,38:1,44:2,52:4,54:8,62:8}[op],i))
                else: raise Fail('store %s'%(m,))
            elif op==30 and x&0xffff==0x20: r[b]=r[d]
            elif op==30 and x&0x7ff==0x20: r[b]=r[d]
            elif op==21 and x&0xffff==0x0036: r[b]=r[d]
            elif op==31 and x>>1&0x3ff==444 and d==c: r[b]=r[d]
            elif op==31 and x>>1&0x3ff==444: 
                r[b]=('c',r[d][1]|r[c][1]) if r[d] and r[c] and r[d][0]==r[c][0]=='c' else None
            elif op==31 and x>>1&0x3ff==467: 
                if x&0x1fffff==0x903a6 : ctr=r[d]
            elif op==31 and x>>1&0x3ff==339: r[d]=None
            elif op==31 and x>>1&0x3ff in(103,): 
                m=('g',(r[b][1] if b else 0)+r[c][1]) ; v[d]=('load',m[1],'v')
            elif op==31 and x>>1&0x3ff in(231,):
                ev.append(('store',(r[b][1] if b else 0)+r[c][1],v.get(d),16,i))
            elif op==59 and x>>1&31 in (18,25): f[d]=('bin','/*'[x>>1&31==25],f.get(b),f.get(c if x>>1&31==18 else x>>6&31))
            elif op==63 and x>>1&0x3ff==72: f[d]=f.get(c)
            elif op==4: v[d]=None
            elif x==0x60000000: pass
            else: raise Fail('op %08x at %d'%(x,i))
            i=j
        raise Fail('end')
    return run(1),run(0)
def bss_start():
    d=open('orig/EBOOT.elf','rb').read(4096); off=struct.unpack_from('>Q',d,32)[0]; n=struct.unpack_from('>H',d,56)[0]
    for i in range(n):
        t,fl,o,va,pa,fs_,ms,al=struct.unpack_from('>IIQQQQQQ',d,off+56*i)
        if t==1 and va<=0x1415580<va+ms: return va+fs_
BSS=bss_start()
def source(a, o):
    ini,fin=walk(a)
    calls=[e for e in ini if e[0]=='call']; ext={}; glob={}
    if len(fin)!=2 or len(calls)<2: raise Fail('shape')
    ca,cb=calls[0],calls[1]; A,B=ca[2][3][1],cb[2][3][1]
    dtor={e[2][3][1]:e[1] for e in fin}
    if set(dtor)!={A,B}: raise Fail('dtors')
    for t in (ca[1],cb[1],dtor[A],dtor[B]): ext['fn_%08x'%t]='void fn_%08x(void*);'%t
    stores={}
    for e in ini:
        if e[0]=='store':
            if e[1] in stores and stores[e[1]]!=e: raise Fail('stored twice %x'%e[1])
            stores[e[1]]=e
    byres={}; 
    for e in stores.values():
        if e[2] and e[2][0]=='r':
            byres.setdefault(e[2][1],[]).append(e[1])
    objs={A:('A',1),B:('B',1)}; ctorcalls=[]
    def val(v,t=None):
        if v is None: raise Fail('value ?')
        if v[0]=='c': return str(v[1])
        if v[0]=='g':
            if v[1] in stores or v[1] in objs: return '&v_%x'%v[1]
            glob['g_%08x'%v[1]]='extern char g_%08x[];'%v[1]; return 'g_%08x'%v[1]
        if v[0]=='flit': return repr(v[1])+'f'
        if v[0]=='rf':
            n='fn_%08x'%ci[v[1]][1]; g=ci[v[1]][2]; k=g.get('f1')
            if k and k[0]=='flit':
                two=g[4] is not None and g[4][0]=='c'
                ext[n]='float %s(float%s);'%(n,', int' if two else ''); return '%s(%s%s)'%(n,val(k),', '+val(g[4]) if two else '')
            ext[n]='float %s();'%n
            return n+'()'
        if v[0]=='bin': return '%s %s %s'%(val(v[2]),v[1],val(v[3]))
        if v[0]=='load':
            if v[1] in stores: return 'v_%x'%v[1]
            n='g_%08x'%v[1]; ty={'f':'float','i':'int','h':'short','b':'char','v':'__vector float'}[v[2]]
            glob[n]='extern %s%s %s;'%(o.get('const',''),ty,n); return n
        raise Fail('val %s'%(v,))
    def cal(e):
        t=e[1]; n='fn_%08x'%t; g=e[2]
        if t in (0x769b4,0xbc86f0):
            ext[n]='int %s(void*, const char*, int, int, int, int);'%n
            s=g[4]
            for k in (5,6,7,8):
                if g[k] is None or g[k][0]!='c': raise Fail('argument %d %s'%(k,g[k]))
            if s is not None and s[0]=='load':
                glob['g_%08x'%s[1]]='extern const char* g_%08x;'%s[1]
                return '%s(%s, g_%08x, %s)'%(n,val(g[3]),s[1],', '.join(val(g[k]) for k in (5,6,7,8)))
            if s is None or s[0]!='g': raise Fail('name')
            return '%s(%s, %s, %s)'%(n,val(g[3]),'"%08x"'%s[1],', '.join(val(g[k]) for k in (5,6,7,8)))
        raise Fail('call %x'%t)
    ci={e[3]:e for e in calls}
    var={}                              # address -> (size, text of the definition, instruction)
    ci={e[3]:e for e in calls}
    copies=[]
    for x,e in stores.items():
        v=e[2]; n=e[3]; ty={4:'int',2:'short',1:'char',16:'v'}.get(n)
        if v is None or ty is None: raise Fail('store %x size %d %s'%(x,n,v))
        if v[0]=='r':
            w=byres[v[1]]; main=min(w,key=lambda q:stores[q][4]) if o.get('first') else min(w)
            if x==main: var[x]=(n,'%sint v_%x = %s;'%(o.get('st',''),x,cal(ci[v[1]])),ci[v[1]][4],cal(ci[v[1]]))
            else: var[x]=(n,'%sint v_%x = v_%x;'%(o.get('st',''),x,main),e[4],'v_%x'%main)
        elif v[0]=='load' :
            t={'f':'float','i':'int','h':'short','b':'char','v':'__vector float'}[v[2]]
            var[x]=(n,'%s%s v_%x = %s;'%(o.get('st',''),t,x,val(v)),e[4],val(v))
        elif v[0]=='flit': var[x]=(n,'CF v_%x(%s);'%(x,val(v)),e[4],val(v))
        elif v[0]=='bin' or v[0]=='rf': var[x]=(n,'float v_%x = %s;'%(x,val(v)),e[4],val(v))
        elif v[0]=='c':
            var[x]=(n,'%sC%d v_%x(%d);'%(o.get('st',''),n,x,v[1]),e[4],str(v[1]))
        elif v[0]=='g':
            var[x]=(n,'%sP v_%x(%s);'%(o.get('st',''),x,val(v)),e[4],val(v))
    kinds=set()
    if not o.get('flat'):
        xs=sorted(var)
        i=0
        while i<len(xs):
            x=xs[i]; v=stores[x][2]; run=[x]
            if x>=BSS and v[0]=='load' and v[2]=='i':
                while len(run)<o.get('maxrun',64) and run[-1]+4 in stores and stores[run[-1]+4][2]==('load',v[1]+4*len(run),'i'): run.append(run[-1]+4)
            if len(run)>=3:
                k=len(run); kinds.add('S%d'%k); src='*(S%d*)&v_%x'%(k,v[1]) if v[1] in stores else 'g_%08x'%v[1]
                if v[1] not in stores: 
                    for q in range(k): glob.pop('g_%08x'%(v[1]+4*q),None)
                    glob['g_%08x'%v[1]]='struct S%d { int a[%d]; }; extern S%d g_%08x;'%(k,k,k,v[1]); kinds.discard('S%d'%k); 
                var[x]=(4*k,'%sS%d v_%x = %s;'%(o.get('st',''),k,x,src),min(stores[q][4] for q in run),src)
                for q in run[1:]: del var[q]
                i+=k; continue
            if x>=BSS and v[0]=='g' and all(x+4*q in stores and stores[x+4*q][2][0]=='c' and stores[x+4*q][3]==4 for q in (1,2,3)):
                w=[val(stores[x+4*q][2]) for q in range(4)]; kinds.add('Q')
                var[x]=(16,'%sQ v_%x(%s);'%(o.get('st',''),x,', '.join(w)),min(stores[x+4*q][4] for q in range(4)),'')
                for q in (1,2,3): del var[x+4*q]
                i+=4; continue
            i+=1
    tab=None
    for e in calls[2:]:
        if e[1]==0x779b0:
            g=e[2]; T,D=g[3][1],g[4][1]; ext['fn_000779b0']='void fn_000779b0(void*, void*, int, int);'
            objs[T]=('T',12); tab=(T,D,g[5][1],g[6][1],e[4])
    bases=set(o['bases'])
    defs=[]; order=[]; place=[]; dpad=[]
    # .data words
    data=sorted(x for x in var if x<BSS)
    used=set()
    if data:
        cl=[[data[0]]]
        for x in data[1:]:
            if x-cl[-1][-1]<=o.get('gap',64): cl[-1].append(x)
            else: cl.append([x])
        for c in cl:
            s=c[0]; bb=[q for q in bases if s-4096<q<=s]; s=max(bb) if bb else s
            if tab and s<=tab[1]<=c[-1]: s=tab[1]
            n=(c[-1]-s)//4+1
            if bb and max(bb)<s: dpad.append((max(bb),s-max(bb)))
            if tab and tab[1]==s: 
                per=(c[1]-c[0])//4 if len(c)>1 else 1; n=max(n,tab[3]*per)
            it=[var[s+4*i][3] if s+4*i in var else '1' for i in range(n)]
            defs.append((min(var[x][2] for x in c),s,'int v_%x[%d] = { %s };'%(s,n,', '.join(it)),'extern int v_%x[%d];'%(s,n)))
            used|=set(c)
            if tab and tab[1]==s: tab=(*tab,'v_%x'%s)
    bss=sorted((set(x for x in var if x>=BSS))|set(objs))
    ab='static A v_%x; static B v_%x;'%(A,B)
    pads=[]
    if bss:
        bb=[q for q in bases if q>=BSS and q<=bss[0]]; p=max(bb) if bb else bss[0]
        for x in bss:
            sz=var[x][0] if x in var else objs[x][1]
            if x>p and not (x-p<4 and x%4==0 and sz>=4 or x-p<2 and x%2==0 and sz==2): pads.append((p,x-p)); place.append('pad_%x'%p)
            elif x<p: raise Fail('overlap')
            place.append('v_%x'%x); p=x+sz
    seq=[x for x in bss if x in var]
    iscall=lambda x: stores[x][2][0]=='r' and 'fn_' in var[x][3]
    ordr=o.get('order')
    if ordr=='inst': seq=sorted(seq,key=lambda x:(var[x][2]))
    else:
        cs=[x for x in seq if iscall(x)]
        if ordr=='addr' or 0 and cs==sorted(cs,key=lambda x:var[x][2]): pass
        else:
            # what earlier functions of the file used lies below A; the rest is new, in source order
            lim=A if ordr!='tail' else min([A]+[q for q in seq if all(var[p1][2]<var[p2][2] for p1,p2 in zip([z for z in cs if z>=q],[z for z in cs if z>=q][1:]))])
            new=[x for x in seq if x>=lim]; old=[x for x in seq if x<lim]; key={}
            nxt=None
            for x in reversed(new):
                if iscall(x): nxt=var[x][2]; key[x]=(nxt,0,0)
                elif nxt is not None: key[x]=(nxt,-1,x)
                else: key[x]=(var[x][2],0,0)
            for x in old: key[x]=(var[x][2],0,0)
            last=max([var[x][2] for x in cs],default=-1)
            for x in seq:
                if not iscall(x) and (var[x][2]>last or o.get('rcopies') and stores[x][2][0]=='r'): key[x]=(1<<20 if var[x][2]>last else key[x][0],0,x)
            hd={('load',18544928):0,('load',18544932):1,('load',18544924):2,('c',-675073):3,('c',-252869633):4,('c',-1671681):5,('load',18544912):6,('load',18544852):7,('load',18544848):8}
            hs={}
            for x in sorted(seq,key=lambda q:var[q][2]):
                h=hd.get(stores[x][2][:2])
                if h is not None and h not in hs: hs[h]=x
            if len(hs)==9:
                for h,x in hs.items(): key[x]=(calls[1][4],h,0)
            seq=sorted(seq,key=lambda x:key[x])
    L=[(x,var[x][1]) for x in seq]
    body=[ab]
    # data tables go by their first call's position
    items=[(var[x][2],var[x][1]) for x in seq]
    out=[]; dl=sorted(defs)
    if dl:
        k=0
        for ins,t in items:
            while dl and dl[0][0]<ins and 'fn_' in t: out.append(dl.pop(0)[2])
            out.append(t)
        out+= [z[2] for z in dl]
    else: out=[t for _,t in items]
    if tab: out.append('T v_%x(%s, %d, %d);'%(tab[0],tab[5] if len(tab)>5 else 'g_tab',tab[2],tab[3]))
    head=['#include "wkc2.h"','','extern "C" {']+sorted(ext.values())+['}']+sorted(glob.values())
    head+=['struct A { char c; A() { fn_%08x(this); } ~A() { fn_%08x(this); } };'%(ca[1],dtor[A]),'struct B { char c; B() { fn_%08x(this); } ~B() { fn_%08x(this); } };'%(cb[1],dtor[B])]
    al='\n'.join(out)
    if ' C4 ' in ' '+al.replace('\n',' '): head.append('struct C4 { int v; C4(int x) : v(x) {} };')
    for q in sorted(kinds): head.append('struct Q { void* s; int a, b, c; Q(void* s_, int a_, int b_, int c_) : s(s_), a(a_), b(b_), c(c_) {} };' if q=='Q' else 'struct %s { int a[%s]; };'%(q,q[1:]))
    if 'CF v_' in al: head.append('struct CF { float v; CF(float x) : v(x) {} };')
    if ' C1 ' in ' '+al.replace('\n',' '): head.append('struct C1 { char v; C1(int x) : v(x) {} };')
    if ' C2 ' in ' '+al.replace('\n',' '): head.append('struct C2 { short v; C2(int x) : v(x) {} };')
    if re.search(r'(?m)^P |static P ',al): head.append('struct P { void* v; P(void* x) : v(x) {} };')
    if tab: head.append('struct T { char p[12]; T(void* e, int a, int b) { fn_000779b0(this, e, a, b); } };')
    st=[]; padv=[]
    for p,n in pads:
        q=p
        if n>1600 and p%16==0:
            m=(n-256)&~255; padv.append((p,'big%d'%m)); q=p+m
        while q<p+n:
            if q%4==0 and q+4<=p+n: padv.append((q,'int')); q+=4
            else: padv.append((q,'char')); q+=1
    pl=[]
    for q in place:
        if q.startswith('pad_'):
            p=int(q[4:],16); n=dict(pads)[p]; pl+=['pad_%x'%z for z,_ in padv if p<=z<p+n]
        else: pl.append(q)
    place=pl
    if len(padv)>400: raise Fail('pads')
    if o.get('stub'):
        dec=[]
        for p,n in padv: dec.append('extern char pad_%x[%s];'%(p,n[3:]) if n[:3]=='big' else 'extern %s pad_%x;'%(n,p))
        for x in seq: dec.append('extern '+re.sub(r'( = .*|\(.*\));$',';',var[x][1]).replace('static ',''))
        if tab: dec.append('extern T v_%x;'%tab[0])
        for p,n in dpad: dec.append('extern char dpad_%x[%d];'%(p,n)); place.append('dpad_%x'%p); place.append('v_%x'%(p+n))
        dec=[z[3] for z in defs]+dec
        st=dec+['extern "C" void stub_place(void** p) { %s }'%' '.join('p[%d] = (void*)&%s;'%(i,q) for i,q in enumerate(place))]
    txt='\n'.join(head+['']+body+st+out+['char pad_%x[%s];'%(p,n[3:]) if n[:3]=='big' else '%s pad_%x;'%(n,p) for p,n in padv if o.get('stub')]+['char dpad_%x[%d] = { 1 };'%(p,n) for p,n in dpad if o.get('stub')])+'\n'
    return txt, bool(pads)

def tocbases(a):
    w=struct.unpack('>%dI'%(F[a]//4),O.read(a,F[a])); t=toc_of(a)
    return {struct.unpack('>I',O.read(t+s16(x),4))[0] for x in w if x>>26==32 and x>>16&31==2}

FORMS = [dict(),
         dict(stub=1),
         dict(stub=1,order='inst'),
         dict(order='inst'),
         dict(stub=1,const='const '),
         dict(stub=1,first=1),
         dict(stub=1,first=1,order='inst'),
         dict(stub=1,order='tail'),
         dict(stub=1,order='addr'),
         dict(stub=1,order='tail',first=1),
         dict(stub=1,flat=1),
         dict(stub=1,maxrun=4),
         dict(stub=1,flat=1,order='addr'),
         dict(stub=1,flat=1,first=1),
         dict(stub=1,first=1,order='tail',rcopies=1)]


def initializers():
    for a, s in F.items():
        if s >= 24 and a < 0xa1ff20:
            w = struct.unpack('>%dI' % (s // 4), O.read(a, s))
            if 0x2f830001 in w[:14] and any(x >> 16 == 0x6c80 and x & 0xffff == 0xffff for x in w[:36]):
                yield a


def exact(a, data):
    ob = Object(data)
    for name, sec, st, size in ob.functions():
        if name == SYMBOL:
            f, ex = compare(ob.section_bytes(sec)[st:st + size], O.read(a, F[a]), reloc_masks(ob, sec, st, size))
            return ex, f
    return False, 0


def main():
    dry, verbose = '--dry' in sys.argv, '-v' in sys.argv
    keep = {int(re.search('[0-9a-f]{8}', Path(x).name)[0], 16): Path(x).read_text() for x in sys.argv[1:] if x.endswith('.cpp')}
    only = {int(x, 16) for x in sys.argv[1:] if re.fullmatch('[0-9a-f]{8}', x)} | set(keep)
    sp = ROOT / 'config' / 'symbols.txt'
    symbols = sp.read_text()
    mine = {int(m, 16) for m in re.findall(r'^([0-9a-f]{8}) src/init/', symbols, re.M)}
    log = (ROOT / 'build' / 'check.log').read_text(errors='replace')
    matched = {int(m, 16) for m in re.findall(r'^([0-9a-f]{8}) .*MATCH', log, re.M)}
    texts, why = {}, {}
    for a in sorted(set(initializers()) | set(keep)):
        if only and a not in only or not only and (a in matched or a in mine):
            continue
        if a in keep:
            texts[a, -1] = keep[a]
            continue
        for i, form in enumerate(FORMS):
            try:
                texts[a, i], _ = source(a, dict(form, bases=tocbases(a)))
            except Fail as e:
                why[a] = str(e)
            except (KeyError, TypeError, IndexError, ValueError) as e:
                why[a] = repr(e)
    best = {}
    for (a, i), r in compile_texts(texts, ['-O2']).items():
        if isinstance(r, str):
            why[a] = r[:300]
            continue
        ex, f = exact(a, r)
        if a not in best or (ex, f) > best[a][:2]:
            best[a] = (ex, f, i)
    hit = {a for a, b in best.items() if b[0]}
    print('%d initializers, %d written, %d match (%d bytes)' % (len(set(best) | set(why)), len(best), len(hit), sum(F[a] for a in hit)))
    if verbose:
        for a in sorted(set(best) | set(why)):
            print('%08x %5d %s' % (a, F[a], 'MATCH' if a in hit else '%.1f%%' % best[a][1] if a in best else why[a][:200]))
    tried = ROOT / 'build' / 'try'
    tried.mkdir(parents=True, exist_ok=True)
    for a, b in best.items():
        (tried / ('init_%08x.cpp' % a)).write_text(texts[a, b[2]])
    if dry:
        return
    OUT.mkdir(exist_ok=True)
    lines = [l for l in symbols.splitlines() if not re.match(r'[0-9a-f]{8} src/init/', l) or int(l[:8], 16) not in hit]
    for a in sorted(hit):
        (OUT / ('init_%08x.cpp' % a)).write_text('// Generated by tools/staticinit.py: the static initializer of a file.\n' + texts[a, best[a][2]], newline='\n')
        lines.append('%08x src/init/init_%08x.cpp:%s' % (a, a, SYMBOL))
    sp.write_text('\n'.join(lines) + '\n', newline='\n')


if __name__ == '__main__':
    main()
