import json,glob,sys,re
import os
S=os.environ.get('YOUTOP_EXPORT', '/tmp/youtop-export')
L={}
for f in sorted(glob.glob(S+'/books/johns-hopkins-2016/chapters/*.json')):
    for l in json.load(open(f))['lessons']: L[l['id']]=l
for n in sys.argv[1:]:
    l=L['jh-q%04d'%int(n)]; q=l['quiz'][0]
    print('=====',l['id'],'|',l.get('title'),'|',q.get('source'),'|',l.get('tags')[0])
    print('Q:',q['q'])
    for i,o in enumerate(q['options']): print('  ','ABCDEFG'[i]+('*' if i==q.get('answer') or i in (q.get('answers') or []) else ' '),o)
    e=q.get('explain') or ''
    e=re.sub(r'Memory hook:.*','',e)
    print('EXPL:',e)
    if l.get('figure') or q.get('figure') or q.get('image'): print('  FIG', l.get('figure'), q.get('figure'), q.get('image'))
