# vt.py ADDR...: score of the lift with every vector op in a variable
import sys,struct,re; S='/tmp/claude-0/s/551377546439/scratchpad'; sys.argv=['x','reorders','/dev/null','/dev/null']+sys.argv[1:]; sys.path.insert(0,S); sys.path.insert(0,'tools')
import formrun as R, lift
R.init(); W=R._W if hasattr(R,'_W') else R.beam._W
for s in sys.argv[4:]:
    a=int(s,16); w=struct.unpack(f'>{W["functions"][a]//4}I',W['orig'].read(a,W['functions'][a])); o=[]
    for n in (240,0):
        lift.VEC_LONG=n; r=lift.lift(a,w,W['arity'])
        if not r: o.append('-'); continue
        t=R.file_text([],r[2],[(a,r[0],r[1])]); res=R.compile_texts({'x':t},{'x':R.P.flags_at(a)})['x']
        o.append(res if isinstance(res,str) and len(res)<80 else re.findall('error: .*',res)[:1] if isinstance(res,str) else R.beam._score(('x',res,a))[1])
        if n==0: open('/tmp/vt.cpp','w').write(t)
    print(s,o)
