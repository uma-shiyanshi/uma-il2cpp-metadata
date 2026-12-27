#!/usr/bin/env python3
"""固定 declType@0x18（ΣH 最大），只在"真正拥有方法的类型"上匹配 type 行 mc 偏移，排除零值简并。"""
import struct, json, collections, os
d = open('metadata-20261227/global-metadata.dec2.dat','rb').read()
pairs = struct.unpack_from('<62i', d, 8)
secs = [(pairs[i*2],pairs[i*2+1]) for i in range(31)]
TS,MS,FS=88,32,12
toff,tsz=secs[19]; moff,msz=secs[5]; foff,fsz=secs[11]
tn,mn,fn=tsz//TS,msz//MS,fsz//FS
strsz=secs[2][1]
clean=[t for t in range(tn) if struct.unpack_from('<I',d,toff+t*TS)[0]<strsz]
R={'types':tn,'methods':mn,'fields':fn,'clean':len(clean)}
# 试多个 declType 候选，各自只在 owners 上匹配 mc
for OM in (0x18,0x1c,0x0,0x4):
    H=collections.Counter()
    for i in range(mn):
        v=struct.unpack_from('<I',d,moff+i*MS+OM)[0]
        if v<tn: H[v]+=1
    owners=[t for t in clean if H.get(t,0)>0]
    rank=[]
    for o in range(0,TS-1,2):
        m=sum(1 for t in owners if struct.unpack_from('<H',d,toff+t*TS+o)[0]==H[t])
        rank.append((o,m))
    rank.sort(key=lambda x:-x[1])
    R[f'declType_{hex(OM)}']={'sum_H':sum(H.values()),'owners':len(owners),
        'mc_rank':[{'off':hex(o),'match':m,'pct':round(m/max(1,len(owners)),3)} for o,m in rank[:5]]}
# 取 declType@0x18 最佳 mc，验证 Σ
OM=0x18
H=collections.Counter()
for i in range(mn):
    v=struct.unpack_from('<I',d,moff+i*MS+OM)[0]
    if v<tn: H[v]+=1
owners=[t for t in clean if H.get(t,0)>0]
best=max(range(0,TS-1,2),key=lambda o:sum(1 for t in owners if struct.unpack_from('<H',d,toff+t*TS+o)[0]==H[t]))
R['best_mc_off']=hex(best)
sm=sum(struct.unpack_from('<H',d,toff+t*TS+best)[0] for t in clean)
R['sum_mc_clean']=sm; R['sum_H_clean']=sum(H.get(t,0) for t in clean)
R['mc_eq_H_clean']= sm==sum(H.get(t,0) for t in clean)
R['samples']=[{'t':t,'mc':struct.unpack_from('<H',d,toff+t*TS+best)[0],'H':H[t]} for t in owners[:12]]
os.makedirs('outlayout',exist_ok=True)
json.dump(R,open('outlayout/mc.json','w'),ensure_ascii=False,indent=1)
L=['# 国服 2.6.0 mc 偏移（owners 匹配，排除零简并）','',
   f"- declType@0x18: ΣH={R['declType_0x18']['sum_H']} owners={R['declType_0x18']['owners']}",
   f"- 最佳 mc 偏移={R['best_mc_off']}  Σmc(干净)={sm}  ΣH(干净)={R['sum_H_clean']}  相等={R['mc_eq_H_clean']}",
   f"- 样本(mc vs H): {json.dumps(R['samples'],ensure_ascii=False)}",'']
for k in ('declType_0x18','declType_0x1c','declType_0x0','declType_0x4'):
    L.append(f"- {k}: owners={R[k]['owners']} mc_rank={R[k]['mc_rank']}")
open('outlayout/MC.md','w').write('\n'.join(L)+'\n')
print('\n'.join(L))
