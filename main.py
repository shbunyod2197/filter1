# 1
roy = [1, 2, 3, 4, 5, 6 ,7 ,8]

juft = list(filter(lambda a: a % 2 == 0, roy))
print(juft)

# 2
roy = [1, 2, 3, 4, 5, 6 ,7 ,8]

toq = list(filter(lambda a: a % 2 != 0, roy))
print(toq)

# 3
roy = [-5, 3, -2, 7, -1, 0, 9]
print(roy)

manfiy = list(filter(lambda ca: a < 0, roy))
print(manfiy)

# 4
roy = [4, -3, 0, -7, 8, -1]
print(roy)

manfiy = list(filter(lambda a: a > 0, roy))
print(manfiy)

# 5
roy = [0, 1, 2, 0, 3, 0, 4]
print(roy)

a = list(filter(lambda s: s > 0, roy))
print(a)

# 6
c = [1, 6, 3, 8, 2, 10]
print(c)

a = list(filter(lambda s: s > 5, c))
print(a)

# 7
rpy = [12, 5, 7, 20, 3, 15]
print(rpy)

a = list(filter(lambda s: s < 10, rpy))
print(a)

# 8
rpy = [3, 5, 9, 10, 12, 14]
print(rpy)

a = list(filter(lambda s: s % 3 == 0, rpy))
print(a)

# 9
roy = [6, 8, 12, 15, 18, 20]
print(roy)

a = list(filter(lambda s: s % 2 == 0 and s % 3 == 0, roy))
print(a)

# 10
roy = [0, 1, 2, 0, 3, 0, 4]
print(roy)

a = list(filter(lambda s: s > 0, roy))
print(a)
