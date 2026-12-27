# 国服 2.6.0 metadata 精修（declType 交叉验证）

- types=33716 methods=225045 fields=267419  孤儿方法=56085  Σtrue_mc=168960
- 垃圾行=8379  连续段数=45  段样本=[(524, 710), (1269, 1454), (2014, 2199), (2759, 2944), (3503, 3688), (4248, 4433), (4993, 5178), (5737, 5923), (6482, 6667), (7227, 7412)]
- method_count 最佳偏移=0x40 匹配 19643/25337
- mc 偏移排行: [{'off': '0x40', 'match': 19643, 'of': 25337}, {'off': '0x52', 'match': 8323, 'of': 25337}, {'off': '0x46', 'match': 8308, 'of': 25337}, {'off': '0x12', 'match': 8123, 'of': 25337}, {'off': '0x48', 'match': 7925, 'of': 25337}, {'off': '0x4c', 'match': 7077, 'of': 25337}, {'off': '0x42', 'match': 6881, 'of': 25337}, {'off': '0x16', 'match': 6797, 'of': 25337}]
- Σmc(干净行@best)=1011241 + 垃圾类型真值=38351 = 1049592  匹配methods=False
- fc 候选: [{'off': '0x16', 'sum_clean': 322409}, {'off': '0x6', 'sum_clean': 407074}, {'off': '0xa', 'sum_clean': 113699}, {'off': '0x1e', 'sum_clean': 777410}, {'off': '0x2', 'sum_clean': 837321}, {'off': '0x42', 'sum_clean': 862449}, {'off': '0x46', 'sum_clean': 943877}, {'off': '0x48', 'sum_clean': 956166}]
- 干净行样本: [{"t": 0, "name": 42, "mc_read": 0, "mc_true": 0}, {"t": 1, "name": 51, "mc_read": 2, "mc_true": 0}, {"t": 2, "name": 79, "mc_read": 2, "mc_true": 0}, {"t": 3, "name": 110, "mc_read": 7, "mc_true": 0}, {"t": 4, "name": 303, "mc_read": 7, "mc_true": 0}, {"t": 5, "name": 414, "mc_read": 1, "mc_true": 0}, {"t": 6, "name": 465, "mc_read": 5, "mc_true": 0}, {"t": 7, "name": 584, "mc_read": 4, "mc_true": 0}]
