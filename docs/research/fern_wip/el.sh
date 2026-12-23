# el.sh ADDR...: listing with the inlined cache search left out
for a in "$@"; do echo "== $a"; bash $S/dis.sh $a | grep -v "^==" | sed 's/  # .*//;s/^ *//;s/0x//;s/  */ /g' | python3 -c "
import sys
L=[l.rstrip() for l in sys.stdin]; out=[]; skip=False
i=0
def blk(k):
    # tail block of the duplicate-key walk: from 'cmpwi cr7,rX,0; ble' + 'addi r0,rY,-1' ... 'li r0,1; mtctr; b'
    return k+2<len(L) and L[k].split(' ',1)[1].startswith('li r0,1') and 'mtctr' in L[k+1]
while i<len(L):
    if ',31,1,31' in L[i]:
        while i<len(L) and '65535' not in L[i]: i+=1
        out.append('[FIND]'); i+=1; continue
    if i+8<len(L) and 'addi' in L[i+2] and L[i+2].endswith(',-1') and 'ble' in L[i+1] and any('mtctr' in x for x in L[i+3:i+9]):
        while i<len(L) and not blk(i): i+=1
        i+=3; out.append('[WALK]'); continue
    out.append(L[i]); i+=1
print(' ; '.join(out))"; done
