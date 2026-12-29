# compact listings from LLall: drops the prologue/epilogue, keeps labels
import sys,re
D={};c=None
for l in open('/home/user/White-Knight-Chronicles-2-JP-Byte-Match/build/heron/LLall.txt'):
    if l.startswith('== '): c=l.split()[1]; D[c]=[]
    else:
        l=l.rstrip(); D[c].append(l)
for a in sys.argv[1:]:
    O=[]; seen=0
    for l in D[a]:
        m=re.match(r'\s*(>\s*\d+|\d+)\s*(.*)',l)
        if m: lab,x=m[1],m[2]
        else: lab,x='',l.strip()
        y=re.sub(r'^>?\s*\d+ ','',x)
        b=lab.replace('>','').replace(' ','') if '>' in lab else ''
        if re.match(r'(stdu r1|mflr|mtlr|std r(1[4-9]|2\d|3[01]),\d+\(r1\)|ld r(1[4-9]|2\d|3[01]),\d+\(r1\)|addi r1,r1|nop$|ld r2,40|\.long)',y):
            if b: O.append('\n%s:'%b)
            continue
        if b: O.append('\n%s:'%b)
        O.append(y)
    print('==',a,' | '.join(O).replace(' | \n','\n').replace(': |',':'))
