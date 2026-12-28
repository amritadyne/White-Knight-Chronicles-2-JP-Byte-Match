# compact listings from LLall: drops the prologue/epilogue
import sys,re
D={};c=None
for l in open('build/heron/LLall.txt'):
    if l.startswith('== '): c=l.split()[1]; D[c]=[]
    else: D[c].append(l.rstrip().split(' ',1)[1] if ' ' in l else '')
for a in sys.argv[1:]:
    O=[]
    for x in D[a]:
        if re.match(r'(stdu r1|mflr|mtlr|std r\d+,\d+\(r1\)|ld r\d+,\d+\(r1\)|addi r1,r1|nop$|std r0|ld r2,40)',x): continue
        O.append(x)
    print('==',a,' | '.join(O))
