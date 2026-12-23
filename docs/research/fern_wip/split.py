import os,re,subprocess,random
S=os.environ['S']
t=open('build/try/tables_all.cpp').read(); i=t.index('\nstruct Record_'); head=t[:i]
bl={re.search(r'fn_([0-9a-f]{8})\(Table',b)[1]:b for b in re.split(r'\n(?=struct Record_)',t[i+1:])}
def bad(order,pads=0):
    open('build/try/sp.cpp','w').write(head+''.join(f'extern int pad_{k};\n' for k in range(pads))+'\n'+'\n'.join(bl[a] for a in order))
    r=subprocess.run(['python3','tools/try.py','build/try/sp.cpp'],capture_output=True,text=True).stdout
    return [l[:8] for l in r.splitlines() if re.match(r'[0-9a-f]{8} ',l) and 'MATCH' not in l]
left=sorted(bl); files=[]; random.seed(1)
while left:
    order=list(left); 
    while True:
        b=bad(order)
        if not b: break
        order=order[:order.index(b[0])]+order[order.index(b[0])+1:]   # drop the first that fails; the rest shift
    if not order: print('stuck',left); break
    files.append(order); left=[a for a in left if a not in order]; print(len(order),len(left))
os.system(f'rm -f {S}/hand/tables_*.cpp')
for o in files: open(f'{S}/hand/tables_{o[0]}.cpp','w').write(head+'\n'+'\n'.join(bl[a] for a in o))
