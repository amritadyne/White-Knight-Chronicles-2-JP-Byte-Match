# lab: lift + optional forms, score by opcode-multiset delta and seq distance. usage: lab.py LO HI OUT [formfile func]
import sys,struct,os,re,json,collections,multiprocessing,difflib
sys.path.insert(0,'tools')
import lift, permute as P
from lift import file_text, arity_finder
from common import *
from check import compare, reloc_masks
W={}
def mn(w):
    op=w>>26
    if op==31: x=(w>>1)&0x3ff; return {266:'add',40:'subf',444:'mr' if (w>>21&31)==(w>>11&31) else 'or',986:'extsw',922:'extsh',954:'extsb',23:'lwzx',87:'lbzx',151:'stwx',215:'stbx',339:'mfspr',467:'mtspr',535:'lfsx',235:'mullw',824:'srawi',104:'neg',0:'cmpw',32:'cmplw',279:'lhzx',407:'sthx',26:'cntlzw',28:'and',60:'andc',19:'mfcr'}.get(x,'x%d'%x)
    if op==30:
        t=(w>>2)&7; return 'clrldi' if t==0 and (w>>11&31)==0 and not w>>1&1 else 'rld%d'%t
    if op==21:
        sh,mb,me=w>>11&31,w>>6&31,w>>1&31
        return ('clrlwi%d'%mb if sh==0 and me==31 else 'slwi' if mb==0 and me==31-sh else 'srwi' if me==31 and mb==32-sh else 'rlwinm')+('.' if w&1 else '')
    if op==14: return 'li' if w>>16&31==0 else 'addi'
    if op==16: return 'bc%d'%(w>>21&31)
    if op==19: return 'xl%d.%d'%((w>>1)&0x3ff,w>>21&31)
    if op==18: return 'bl' if w&1 else 'b'
    if op==24 and w==0x60000000: return 'nop'
    if op in(59,63): return 'f%d.%d'%(op,(w>>1)&0x1f if op==59 or (w>>1&0x10) else (w>>1)&0x3ff)
    return {15:'lis',20:'rlwimi',7:'mulli',10:'cmplwi',11:'cmpwi',24:'ori',28:'andi.',32:'lwz',33:'lwzu',34:'lbz',35:'lbzu',36:'stw',37:'stwu',38:'stb',39:'stbu',40:'lhz',42:'lha',44:'sth',48:'lfs',50:'lfd',52:'stfs',54:'stfd',58:['ld','ldu','lwa','?'][w&3],62:['std','stdu','?','?'][w&3],8:'subfic',12:'addic',13:'addic.',26:'xori',27:'xoris',4:'v',47:'stmw'}.get(op,'op%d'%op)
def words(b): return struct.unpack(f'>{len(b)//4}I',b)
def init():
    W['o']=Original();W['F']=load_functions();W['ar']=arity_finder(W['o'],W['F'])
def lifted(a):
    F=W['F']
    try: return lift.lift(a,struct.unpack(f'>{F[a]//4}I',W['o'].read(a,F[a])),W['ar'])
    except Exception: return None
def score(ob_bytes,a,o,F):
    ob=Object(ob_bytes)
    for n,sec,st,sz in ob.functions():
        if n==f'.fn_{a:08x}':
            ours=ob.section_bytes(sec)[st:st+sz]; th=o.read(a,F[a])
            fz,ex=compare(ours,th,reloc_masks(ob,sec,st,sz))
            x=[mn(w) for w in words(ours)]; y=[mn(w) for w in words(th)]
            sim=difflib.SequenceMatcher(None,x,y,autojunk=False).ratio()*100
            c=collections.Counter(y);c.subtract(collections.Counter(x))
            d=' '.join(f'{k}{v:+d}' for k,v in sorted(c.items()) if v)
            return fz,sim,d
    return None
def undone(lo=0,hi=1<<30):
    F=load_functions(); rep=json.load(open('progress/report.json'))
    done={int(f['metadata']['virtualAddress']) for u in rep['units'] for f in u.get('functions',[]) if f.get('fuzzyMatchPercent',0)>=100}
    return [a for a in sorted(F) if a not in done and lo<F[a]<=hi and F[a]//4<=lift.MAX_WORDS],F
def base(a):
    r=lifted(a)
    return a,(file_text([],r[2],[(a,r[0],r[1])]) if r else None)
if __name__=='__main__':
    todo,F=undone(int(sys.argv[1]),int(sys.argv[2]))
    with multiprocessing.Pool(4,initializer=init) as p: T={f'{a:08x}':t for a,t in p.imap(base,todo,chunksize=16) if t}
    res=P.compile_texts(T,{k:P.flags_at(int(k,16)) for k in T})
    o=Original()
    with open(sys.argv[3],'w') as f:
        for k,r in res.items():
            if isinstance(r,str): continue
            s=score(r,int(k,16),o,F)
            if s: f.write(f'{k} {F[int(k,16)]} {s[0]:.1f} {s[1]:.1f} {s[2]}\n')
