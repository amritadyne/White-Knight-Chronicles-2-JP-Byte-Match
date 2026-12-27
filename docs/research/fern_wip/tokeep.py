import sys,re,os
S=os.environ['S']
for a in sys.argv[1:]:
    t=open(S+'/gm/best_%s.txt'%a).read(); t=re.sub(r'(?m)^#include "(wkc2_\w+\.h)"',lambda m:open('include/'+m[1]).read(),t); t=re.sub(r'(?m)^(//|#include|#pragma|#ifndef WKC2|#define WKC2|#endif).*\n','',t)
    open(S+'/keep/hj_%s.cpp'%a,'w').write(t.rstrip()+'\n// as .fn_%s %s\n'%(a,a))
