import numpy as np
import re

np.set_printoptions(formatter={'float': lambda x: "{0:0.1f}".format(x)})


def get_dist(file_name):
    str_sum = [[]]
    f = open(file_name)
    c = 0
    j = 0
    for line in f.readlines():
        c += 1
        if c == 4:
#            print(line.split(" ")[1][:-1])
            NB_TOWNS = int(line.split(" ")[1][:-1])
            dist = np.zeros((NB_TOWNS, NB_TOWNS))
        elif c > 7:
            s = line.replace('\n', '')
            s = line.replace(' ', '  ')
            regex = r"\s((\s)(\s+)?)?"
            subst = "\\2"
            s = re.sub(regex, subst, s)
#            print(s)
            s = s.split(' ')
            for i in range(1, len(s)):
                str_sum[j].append(int(s[i]))
                if len(str_sum[j]) == NB_TOWNS:
                    j += 1
                    if j < NB_TOWNS:
                        str_sum.append([])

    for i in range(NB_TOWNS):
        for j in range(NB_TOWNS):
            dist[i][j] = str_sum[i][j]

    return dist
    #        print("dist", dist)
#print(c)
#print(dist)
dd = get_dist('br17.atsp')
print(dd)