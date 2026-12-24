import json,collections,re,sys
q=json.load(open('pkg/package/dist/quran.json'))
IKH='تثجدذزسشصضطظفقك'; assert len(IKH)==15
VOW='\u064e\u064f\u0650\u0651\u064b\u064c\u064d\u0656\u0657\u065e'
OPEN='\u0656\u0657\u065e'; ALLT=OPEN+'\u064b\u064c\u064d'
LET=lambda c:'\u0621'<=c<='\u064a' and c!='\u0640' or c=='\u0671'
def nxt(t,i):
    """next pronounced letter after index i (within the verse): (letter, crossed_word)"""
    cross=False
    for j in range(i+1,len(t)):
        c=t[j]
        if c==' ': cross=True; continue
        if LET(c): return c,cross,j
    return None,cross,None
def count(strict):
    res=[];
    for s in q:
        for v in s['verses']:
            t=v['text'].replace('\u2009',' ')
            for i,c in enumerate(t):
                marks=''
                j=i+1
                while j<len(t) and t[j]!=' ' and not LET(t[j]): marks+=t[j]; j+=1
                if c=='ن' and not any(m in VOW for m in marks):
                    if strict and '\u06e1' in marks: continue
                    l,cr,k=nxt(t,i)
                    if l and l in IKH: res.append((s['id'],v['id'],'noon',l,cr))
                if c=='م' and not any(m in VOW for m in marks):
                    l,cr,k=nxt(t,i)
                    if l=='ب': res.append((s['id'],v['id'],'meem',l,cr))
                if c in (OPEN if strict else ALLT):
                    # skip tanween carrier alif / alif maqsura that belongs to the same word
                    k=i+1
                    while k<len(t) and t[k]!=' ':
                        if LET(t[k]) and t[k] not in 'اى': break
                        k+=1
                    l,cr,_=nxt(t,k-1)
                    if (k>=len(t) or t[k]==' ') and l and l in IKH: res.append((s['id'],v['id'],'tanween',l,True))
    return res
for strict in (True,False):
    r=count(strict); c=collections.Counter(x[2] for x in r)
    print('strict' if strict else 'loose',dict(c),'noon same word',sum(x[2]=='noon' and not x[4] for x in r),'noon across',sum(x[2]=='noon' and x[4] for x in r),'total noon+tanween',c['noon']+c['tanween'])
    if strict:
        S=r; print('by letter',collections.Counter(x[3] for x in r if x[2]!='meem').most_common())
        top=collections.Counter(x[0] for x in r); print('top surahs',[(a,q[a-1]['transliteration'],b) for a,b in top.most_common(5)]); print('surahs with none',[q[i]['transliteration'] for i in range(114) if (i+1) not in top]); print('fatiha',[x for x in r if x[0]==1],'baqarah',top[2])
    else:
        d=collections.Counter(r)-collections.Counter(S); print('loose only',list(d)[:12],sum(d.values())); d2=collections.Counter(S)-collections.Counter(r); print('strict only',sum(d2.values()))

print('--- detail')
c=collections.Counter(x[0] for x in S if x[2]!='meem'); m=collections.Counter(x[0] for x in S if x[2]=='meem')
for a in [2,3,18,36,55,56,67,78,97,99,100,103,105,106,107,109,111,113,114]: print(a,q[a-1]['transliteration'],c[a],m[a])
for x in S[:4]+[y for y in S if y[0] in (113,114,105)]: print(x[:4], q[x[0]-1]['verses'][x[1]-1]['text'][:90])
