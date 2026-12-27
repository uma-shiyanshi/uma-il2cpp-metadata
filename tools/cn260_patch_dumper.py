#!/usr/bin/env python3
"""第十补丁：泛型容器边界防护 + 结构生成每类型 try/catch，跳过 2.6.0 垃圾块。"""
import glob
ex = glob.glob('ild/**/Il2CppExecutor.cs', recursive=True)[0]
sg = glob.glob('ild/**/StructGenerator.cs', recursive=True)[0]
s = open(ex, encoding='utf-8').read()
o1 = "                var genericParameterIndex = genericContainer.genericParameterStart + i;\n                var genericParameter = metadata.genericParameters[genericParameterIndex];"
n1 = "                var genericParameterIndex = genericContainer.genericParameterStart + i;\n                if (genericParameterIndex < 0 || genericParameterIndex >= metadata.genericParameters.Length) continue;\n                var genericParameter = metadata.genericParameters[genericParameterIndex];"
assert o1 in s, 'patch1 anchor'
s = s.replace(o1, n1)
o1b = "for (int i = 0; i < genericContainer.type_argc; i++)"
n1b = "for (int i = 0; i < System.Math.Min(genericContainer.type_argc, 1024); i++)"
assert o1b in s, 'patch1b anchor'
s = s.replace(o1b, n1b)
o2 = "                    var genericContainer = metadata.genericContainers[typeDef.genericContainerIndex];\n                    typeName += GetGenericContainerParams(genericContainer);"
n2 = "                    if (typeDef.genericContainerIndex < 0 || typeDef.genericContainerIndex >= metadata.genericContainers.Length) return prefix + typeName;\n                    var genericContainer = metadata.genericContainers[typeDef.genericContainerIndex];\n                    typeName += GetGenericContainerParams(genericContainer);"
assert o2 in s, 'patch2 anchor'
s = s.replace(o2, n2)
open(ex, 'w', encoding='utf-8').write(s)
g = open(sg, encoding='utf-8').read()
o3 = "                    typeDefImageNames.Add(typeDef, imageName);\n                    CreateStructNameDic(typeDef);"
n3 = "                    typeDefImageNames.Add(typeDef, imageName);\n                    try { CreateStructNameDic(typeDef); } catch { }"
assert o3 in g, 'patch3 anchor'
g = g.replace(o3, n3)
open(sg, 'w', encoding='utf-8').write(g)
print('第十补丁应用成功（泛型边界防护 + 每类型 try/catch）')
