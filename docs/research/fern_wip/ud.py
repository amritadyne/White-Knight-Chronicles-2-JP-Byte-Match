# ud.py ADDR...: compact unified diff of the best source in keep/ (Havok flags)
import sys,os,re,difflib; S=os.environ['S']; os.environ.setdefault('FL','-O3 -fno-strict-aliasing -fno-exceptions')
import bat
for a in sys.argv[1:]:
    s=open(S+'/keep/hj_%s.cpp'%a).read(); r,D=bat.score(a,[s],w=1)
    T=bat.target(a); print('==',a,r)
    if 0 not in D: print(getattr(bat.comp,'err','no symbol')); continue
    O=D[0]; sm=difflib.SequenceMatcher(None,T,O,autojunk=False)
    for t,i,j,k,l in sm.get_opcodes():
        if t=='equal': print('   =%d: %s .. %s'%(j-i,T[i],T[j-1])); continue
        print('%4d- %s'%(i,' ; '.join(T[i:j]))); print('    + %s'%' ; '.join(O[k:l]))
