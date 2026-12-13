import json,glob,sys,re
import os
S=os.environ.get('YOUTOP_EXPORT', '/tmp/youtop-export')
L={}
for f in sorted(glob.glob(S+'/books/*/chapters/*.json')):
    for l in json.load(open(f))['lessons']: L[l['id']]=l
P={'jh':'jh-q%04d','shahzad':'shahzad-q%04d','medcos':'medcos-q%04d','sesat':'sesat-q%04d','sesats12':'sesats12-q%04d'}
for a in sys.argv[1:]:
    k,_,n=a.rpartition(':'); l=L[P[k or 'jh']%int(n)]; q=l['quiz'][0]
    print('=====',l['id'],'|',l.get('title'),'|',q.get('source'),'|',l.get('tags')[0])
    print('Q:',q['q'])
    for i,o in enumerate(q['options']): print('  ','ABCDEFG'[i]+('*' if i==q.get('answer') or i in (q.get('answers') or []) else ' '),o)
    e=q.get('explain') or ''
    e=re.sub(r'Memory hook:.*','',e)
    print('EXPL:',e)
    if l.get('figure') or q.get('figure') or q.get('image'): print('  FIG', l.get('figure'), q.get('figure'), q.get('image'))
