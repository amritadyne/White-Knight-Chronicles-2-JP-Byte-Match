# opd.py ADDR: compare mnemonic streams only (registers and labels dropped) between the original and the file's version
import sys,re,bat,dlt,difflib
F=dlt.run()
for a in sys.argv[1:]:
    T=bat.target(a); O=F[a]; k=lambda L:[re.sub(r'\br\d+\b','r',re.sub(r'>.*','>',x)) for x in L]
    A,B=k(T),k(O); s=difflib.SequenceMatcher(None,A,B,autojunk=False); n=0
    for t,i,j,p,q in s.get_opcodes():
        if t!='equal': n+=(j-i)+(q-p); print(i,'-',' ; '.join(T[i:j])[:420],'\n    +',' ; '.join(O[p:q])[:420])
    print(a,'shape distance',n)
