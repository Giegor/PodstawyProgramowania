'''glosy = []
glos = 'xd'
while glos != '':
    glos = input('Vote: ')
    if glos != '':
        glosy.append(glos)

for i in set(glosy):
    print(f'{i}: {glosy.count(i)}')'''

'''#sposób 2
slownik = {}
glos = 'xd'
while glos != '':
    glos = input('Vote: ')
    if glos != '':
        if glos in slownik:
            slownik[glos] += 1
        else:
            slownik[glos] = 1
print(slownik)

for g in slownik:
    print(f'{g}: {slownik[g]}')'''

lista2d = [[14, 6, 3], [20, 4, 7], [11, 9, 5]]

'''for i in range(len(lista2d[0])):
    for j in range(len(lista2d)):'''
         