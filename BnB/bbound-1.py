import numpy as np
import math
import copy
import time
from funcs_for_bb import *

start_time = time.time()
#np.set_printoptions(formatter={'float': lambda x: "{0:0.3f}".format(x)})    # установили в выводе 5 знаков после запятой

NB_TOWNS = int(input())

starting_town = [None] * NB_TOWNS
ending_town = [None] * NB_TOWNS

best_solution = [None] * NB_TOWNS
best_eval = -1


count = 0

dist = np.zeros((NB_TOWNS, NB_TOWNS))


def evaluation_solution(sol):
    eval = 0

    for i in range(NB_TOWNS - 1):   # - 1, т. к. между n городами n - 1 дорог при незамкнутом маршруте
        eval += dist[sol[i]][sol[i + 1]]    # sol[i] - i-й город в маршруте sol

    eval += dist[sol[NB_TOWNS - 1]][sol[0]]    # вернулись домой

    return eval

'''
def complete_chain():
    global best_eval
    sol = [None] * NB_TOWNS


    sol[0] = 0

    for i in range(1, NB_TOWNS):
        sol[i] = i

    eval = evaluation_solution(sol)
    print("Chain ", (sol, eval))


    if best_eval > eval:
        for i in range(NB_TOWNS):
            best_solution[i] = sol[i]
        best_eval = eval


    return eval
'''

def build_next_neighbor():
    global best_eval
    sol = [None] * NB_TOWNS
    print("build_next_neighbor")
    matr_for_eval = copy.deepcopy(dist)

    sol[0] = 0
    ind = 0
    next_ind = 0
    nbCity = 1
    matr_for_eval[:, 0] = math.inf
    while sol[NB_TOWNS - 2] is None:
        minim = matr_for_eval[ind][0]
        for i in range(1, NB_TOWNS):
            t = matr_for_eval[ind][i]
            if minim > t:
                minim = t
                next_ind = i
        matr_for_eval[ind, :] = math.inf
        matr_for_eval[:, next_ind] = math.inf
#        print(matr_for_eval)
#        print(ind, next_ind)
        sol[nbCity] = next_ind
        ind = next_ind
        nbCity += 1
    sol[NB_TOWNS - 1] = sum([i for i in range(1, NB_TOWNS)]) - sum(sol[:-1])

    del matr_for_eval
    eval = evaluation_solution(sol)
    print("Next neighbor ", (sol, eval))

    for i in range(NB_TOWNS):
        best_solution[i] = sol[i]

    best_eval = eval
    print("best_solution & best_val: ", best_solution, best_eval)
    return eval


# Вызывается, когда starting_town и ending_town заполнены (почти заполнены)!
# Будем считать, что заполнены адекватно (без внутренних циклов и дублей)
def build_solution(starting_town, ending_town, adding=False):
    print("build_solution called")
    global best_eval

    if adding:
        starting_town[NB_TOWNS - 1] = sum(i for i in range(1, NB_TOWNS)) - sum(starting_town[:NB_TOWNS - 1])
        ending_town[NB_TOWNS - 1] = sum(i for i in range(1, NB_TOWNS)) - sum(ending_town[:NB_TOWNS - 1])
 #       print("Вот такой состав рёбер получился", get_current_route(starting_town, ending_town))
    solution = [-1] * NB_TOWNS
    currentNode = 0

    #начиная с нулевого города, выстраиваем по starting_town и ending_town цепочку (маршрут)
    for i in range(NB_TOWNS):
        solution[i] = currentNode
        currentNode = ending_town[get_index(currentNode, starting_town)]

    eval = evaluation_solution(solution)

    if eval < best_eval:
        best_eval = eval
        for i in range(NB_TOWNS):
            best_solution[i] = solution[i]
        print("New best solution : ")
#        print(solution)
        print(best_eval)

    return

# Это просто для симпатичного вывода рёбер, которые уже набрали
def get_current_route(st_t, end_t):
    current_route = []
    for i in range(len(st_t)):
        if st_t[i] is None:
            return current_route
        else:
            current_route.append([st_t[i], end_t[i]])
    return current_route


def check_for_zeros(m1): # if in return [0] == -1 -- there are not zeros in matrix
    maxZero = [-1, 0, 0]
    nbZerosC = NB_TOWNS - np.count_nonzero(m1, 0)
    nbZerosR = NB_TOWNS - np.count_nonzero(m1, 1)
#    print("Здесь должна быть матрица, в которой считаем нули", m1)
#    print("здесь должны быть количества нулей", nbZerosR, nbZerosC)
    for i in range(NB_TOWNS):
        for j in range(NB_TOWNS):
            if m1[i][j] == 0:
                minR = 0 if nbZerosR[i] > 1 else min([value for value in m1[i] if value != 0])
                minC = 0 if nbZerosC[j] > 1 else min([value for value in m1[:, j] if value != 0])
                if minR == math.inf:
                    minR = 0
                if minC == math.inf:
                    minC = 0
                penalty = minR + minC
                if penalty > maxZero[0]:
                    maxZero = [penalty, i, j]

    return maxZero

def branch_and_bound(dist, iteration, evalParentNode, starting_town, ending_town):
    # 1. Приводим матрицу затрат к виду, где в каждой строке есть нолик и в каждом столбце тоже
    global count
    count += 1

#    print("iteration", iteration)
#    print("dist", dist)
#    print("starting_t:", starting_town)
#    print("ending_t", ending_town)


    # Creation of a copy of the distance matrix
    m = copy.deepcopy(dist)
    evalChildNode = evalParentNode

    # Subtracting min value of rows
    minValueRow = np.amin(m, 1)

    for i in range(NB_TOWNS):
        if 0 not in m[i, :] and minValueRow[i] != math.inf:
            m[i] -= minValueRow[i]

            evalChildNode += minValueRow[i]  # Updating the current lower bound

    # Subtracting min value of columns
    minValueColumn = np.amin(m, 0)

    for i in range(NB_TOWNS):
        if 0 not in m[:, i] and minValueColumn[i] != math.inf:
            m[:, i] -= minValueColumn[i]
            evalChildNode += minValueColumn[i]  # Updating the current lower bound

#    print("evaluation:", evalChildNode)
#    print("redused matrix", m)
    if evalChildNode >= best_eval:
#        print("go up")
        return

    nbZerosC = NB_TOWNS - np.count_nonzero(m, 0)
    nbZerosR = NB_TOWNS - np.count_nonzero(m, 1)

    maxZero = (-1, 0, 0)

    for i in range(NB_TOWNS):
        for j in range(NB_TOWNS):
            if m[i, j] == 0:

                minR = 0 if nbZerosR[i] > 1 else min([value for value in m[i] if value != 0])
                minC = 0 if nbZerosC[j] > 1 else min([value for value in m[:, j] if value != 0])

                if minR == math.inf:
                    minR = 0

                if minC == math.inf:
                    minC = 0

                v = minR + minC

                if (maxZero[0] < v):
                    maxZero = (v, i, j)

    if maxZero[0] == -1: # Больше нет выбора (если в матрице нет нулей, значит, она вся заполнена бесконечностями)
#        print("\n\nУпёрся в отсутствие нулей", np.amin(m))
        return

#    print(f"for_chose [{maxZero[1]}, {maxZero[2]}]")
    isCycle, reversedEdge = check_for_cycle(maxZero[1], maxZero[2], starting_town, ending_town, NB_TOWNS)

    if isCycle:
        if iteration == NB_TOWNS - 1:
            # Всё ок, замкнули полный цикл
            starting_town[iteration] = maxZero[1]
            ending_town[iteration] = maxZero[2]
            print("Number of iterations:", count)
            build_solution(starting_town, ending_town, True)
            return
        else:
            # Всё плохо, если это ребро добавить, будет цикл, причём не тот, который хочется.
            # Можем вызвать бб только от варианта "не выбрать ребро"
            # Но если осталось два ребра до маршрута и замыкающее ещё не отброшено, собираем маршрут
            m3 = copy.deepcopy(m)
            m3[maxZero[1], maxZero[2]] = math.inf
            branch_and_bound(m3, iteration, evalChildNode, starting_town, ending_town)
            return

    if iteration == NB_TOWNS - 2 and m[reversedEdge[0], reversedEdge[1]] != math.inf:
#        print("Зашёл в чудную проверку")
        starting_town[iteration] = maxZero[1]
        ending_town[iteration] = maxZero[2]
        starting_town[iteration + 1] = reversedEdge[0]
        ending_town[iteration + 1] = reversedEdge[1]
        print("Number of iterations:", count)
        build_solution(starting_town, ending_town)

    # Updates paths
    starting_town_new = copy.deepcopy(starting_town)
    ending_town_new = copy.deepcopy(ending_town)

    starting_town_new[iteration] = maxZero[1]
    ending_town_new[iteration] = maxZero[2]

    m2 = copy.deepcopy(m)
    m2[maxZero[1], :] = math.inf
    m2[:, maxZero[2]] = math.inf
    m2[reversedEdge[0], reversedEdge[1]] = math.inf
    branch_and_bound(m2, iteration + 1, evalChildNode, starting_town_new, ending_town_new)

    m3 = copy.deepcopy(m)
    m3[maxZero[1], maxZero[2]] = math.inf
    branch_and_bound(m3, iteration, evalChildNode, starting_town, ending_town)
    # Последний return означает, что мы обошли всё
    return





#dist_in = get_dist('files/ftv44.atsp')
# Обрезаю массив по желаемому количеству городов
#dist = copy.deepcopy(dist_in[:NB_TOWNS, :NB_TOWNS])
#del dist_in
for i in range(NB_TOWNS):
    for j in range(NB_TOWNS):
        dist[i][j] = abs(i - j)

'''

dist = np.array([[0.0, 4, 8, 9],
                 [1, 0, 7, 1],
                 [5, 3, 0, 4],
                 [6, 2, 5, 0]])

dist = np.array([[0.0, 20, 18, 12, 8],
                 [5, 0, 14, 7, 11],
                 [12, 18, 0, 6, 11],
                 [11, 17, 11, 0, 12],
                 [5, 5, 5, 5, 0]])
'''
# Branch-and-bound Algorithm
iteration = 0
lowerbound = 0

np.fill_diagonal(dist, math.inf)
print(dist)
next_neighbor = build_next_neighbor()
'''
for i in range(NB_TOWNS):
    for j in range(NB_TOWNS):
        if dist[i][j] == 0:
            dist[i][j] = math.inf
'''
branch_and_bound(dist, iteration, lowerbound, starting_town, ending_town)

print("Total number of iterations :", count)
print("Best solution:", best_solution)
print("Best evaluation :", best_eval)
print("Next neighbor heuristic :", next_neighbor)
print("Runtime : %s seconds " % (time.time() - start_time))

'''
Время расчёта:
17 - Runtime : 6.729508638381958 seconds Best evaluation : 87.0 | Runtime : 3.71524977684021 seconds 
33 - Runtime : 43.31771516799927 seconds Best evaluation : 1286.0 | Runtime : 16.20943784713745 seconds 
35 - Runtime : 41.35138177871704 seconds Best evaluation : 1473.0 | Runtime : 7.388563632965088 seconds 
38 - Runtime : 73.82156896591187 seconds Best evaluation : 1530.0 | Runtime : 25.22965693473816 seconds 
44 - Runtime : 150.27879667282104 seconds Best evaluation : 1613.0 | Runtime : 125.98599290847778 seconds 
47 - Runtime : 2710.4902646541595 seconds  Best evaluation : 1776.0 (3225488) | Runtime : 2279.4400498867035 seconds

'''
'''
Dimension: 17
Runtime : 4.08454704284668 seconds
Number of iterations: 49
Total number of iterations : 8547

Dimension: 33
Runtime : 20.084980249404907 seconds 
Number of iterations: 21501
Total number of iterations : 30709

Dimension: 35
Runtime : 8.665074348449707 seconds 
Number of iterations: 2483
Total number of iterations : 10743

Dimension: 38
Runtime : 27.121103525161743 seconds 
Number of iterations: 33975
Total number of iterations : 40728

Dimension: 44
Runtime : 128.31369972229004 seconds 
Number of iterations: 77631
Total number of iterations : 180614

Dimension: 47
Runtime : 2430.343325853348 seconds 
Number of iterations: 2769154
Total number of iterations : 3225488
'''