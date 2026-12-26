# sd.sh ADDR FILE FLAGS: unified diff as par.py shows it
python3 - "$@" <<'P'
import sys,re,subprocess,difflib
a,f=sys.argv[1:3]; t=subprocess.run(['python3','tools/try.py',f,'-d']+(sys.argv[3:] or ['-O3']),capture_output=True,text=True).stdout
L=[];R=[]
g=lambda s:re.sub(r'\s*(#|<).*','',s.strip()[9:]) if len(s.strip())>9 else ''
h=lambda s:re.sub(r'\b(b\w*[+-]?( cr\d,)?|bl) .*',r'\1',s)
k=lambda s:re.sub(r'-?\w+\(r2\)','X(r2)',s)
t=t[t.index('\n'+a) if '\n'+a in t else 0:]
for l in t.splitlines():
    if ' | ' in l:
        x,y=l[2:].split(' | ',1)
        for q,z in ((L,x),(R,y)):
            z=k(h(g(z)))
            if z and z not in('nop','ld X(r2)'): q.append(z)
print(';'.join(difflib.unified_diff(L,R,n=2,lineterm=''))[:int(__import__('os').environ.get('N','3500'))])
P
