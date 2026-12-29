import sys; LIM=float(sys.argv[1])
exec(open('/tmp/claude-0/qh.py').read())
lim=LIM; o=[]
for l in open('/tmp/claude-0/op.txt'):
    w=l.split()
    if w[3]=='none' or not 0<float(w[3])<=lim: continue
    if os.path.exists('build/try/ti/done/%s.cpp'%w[1]): continue
    try: o.append(src(w[1])[1])
    except Exception as e: print(w[1],e,file=sys.stderr)
print('\n'.join(o))
