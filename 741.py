import operator
buildings = {
    'Burj Khalifa': 828,
    'Shanghai Tower': 632,
    'Abraj Al Bait': 601
}
res1 = sorted(buildings.items(), key=operator.itemgetter(1), reverse=True)
print(res1)
res2 = sorted(buildings.items(), key=operator.itemgetter(1))
print(res2)
res3 = sorted(buildings.items(), key=operator.itemgetter(0))
print(res3)
res4 = sorted(buildings.items(), key=operator.itemgetter(0), reverse=True)
print(res4)


