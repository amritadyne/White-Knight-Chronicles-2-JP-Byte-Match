"""compact listing with absolute call targets and TOC values"""
import sys,os,re,subprocess
S=os.environ['S']
for a in sys.argv[1:]:
    d=subprocess.run(['python3',S+'/dasm.py',a],capture_output=True,text=True).stdout; o=[]
    pend=None
    L=[l for l in d.split('\n') if re.match(r'\s*[0-9a-f]+:',l)]
    for i,l in enumerate(L):
        off,_,*r=l.split('\t'); x=re.sub(r'#.*','',' '.join(r)); x=re.sub(r'\s+',' ',x).strip(); off=int(off.strip().rstrip(':'),16)
        if re.match(r'std r\d+,\d+\(r1\)|ld r\d+,\d+\(r1\)|nop|mflr|mtlr|stdu r1|addi r1,r1',x): continue
        m=re.match(r'bl 0x([0-9a-f]+)',x)
        if m:
            t=(int(m[1],16)+int(a,16))&0xffffffff; nx=L[i+1] if i+1<len(L) else ''
            x='bl %08x%s'%(t,'' if 'nop' in nx or 'ld ' in nx and '40(r1)' in nx else '!')
        m=re.match(r'(b\w*[+-]? (?:cr\d,)?)0x([0-9a-f]+)$',x)
        x=('%x:'%off if any(re.search(r'\t(b\w*[+-]?)\s+(cr\d,)?0x%x\b'%off,q) for q in L) else '')+x
        o.append(x)
    print('##',a,'; '.join(o))
