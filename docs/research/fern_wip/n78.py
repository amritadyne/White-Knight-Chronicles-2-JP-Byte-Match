import os,re,bat
S=os.environ['S']; M=set(open(S+'/m_new.txt').read().split())
import csv
F=[l.split() for l in open('config/functions.txt') if l.strip() and l[0]!='#'] if os.path.exists('config/functions.txt') else []
print(len(F),F[:2])
