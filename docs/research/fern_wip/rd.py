import sys,re
for a in sys.argv[1:]:
    L=[l for l in open('%s/r_%s.d'%('/tmp/claude-0/s/551377546439/scratchpad',a)) if '|' in l]
    print('==',a,len(L)); n=0
    f=lambda s:re.sub(r'(b\w*[+-]? (?:cr\d,)?)[0-9a-f<x].*',r'\1',re.sub(r'\(r2\).*','(r2)',re.sub(r'-?\d+\(r2\)','X(r2)',re.sub(r'#.*','',s.strip()[9:])))).strip()
    for i,l in enumerate(L):
        x,y=l.split('|',1); x,y=f(x),f(y)
        if x[2:]!=y[2:] and x!=y and n<26: print('%3d %-34s | %s'%(i,x[:34],y[:40])); n+=1
