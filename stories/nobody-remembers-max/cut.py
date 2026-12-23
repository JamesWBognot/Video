"""Slices of takes we already have, so a line can be split or repeated without recording it again."""
import json,subprocess
V='/home/user/out/voice/'
def cut(src,new,a,b):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',V+src+'.mp3','-af',f'afade=t=in:d=0.01,afade=t=out:st={b-a-.04:.2f}:d=0.04',V+new+'.mp3'],check=True)
    json.dump([(w,round(x-a,2),round(y-a,2)) for w,x,y in json.load(open(V+src+'.words.json')) if a<=x<b],open(V+new+'.words.json','w'))
    al=json.load(open(V+src+'.json'))['alignment']; tag=0; c=[]; s=[]; e=[]
    for q,x,y in zip(al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds']):
        if q=='[': tag=1
        if tag: tag=q!=']'; continue
        if a<=x<b: c.append(q); s.append(x-a); e.append(y-a)
    json.dump({'alignment':{'characters':c,'character_start_times_seconds':s,'character_end_times_seconds':e}},open(V+new+'.json','w'))
if __name__=='__main__':
    cut('a1','hia',.08,.78); cut('b2','b2a',0,4.4); cut('b2','b2b',4.5,8.4)
    cut('b5n','b5a',0,6.0); cut('b5','b5b',5.42,8.6)
    cut('c7','c7a',0,2.06); cut('c7','c7b',2.06,3.8)
    cut('h1','h1b',2.72,4.02)
    cut('q3','q3b',1.42,2.75); cut('q1','q1b',.70,2.1); cut('n6','n6a',.18,2.35); cut('n6','n6b',2.93,4.68)
