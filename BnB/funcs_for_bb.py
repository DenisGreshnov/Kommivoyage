'''
NB_TOWNS = 7
starting_town = [1, 3, 0, 6, None, None, None]
ending_town = [5, 4, 1, 3, None, None, None]
'''

def get_index(el, arr):
    try:
        res = arr.index(el)
    except ValueError:
        return -1
    return res


def check_for_cycle(head_1, tail_1, starting_town, ending_town, NB_TOWNS):
    for_deleting = [tail_1, head_1] # Это если наше ребро, которое собираемся добавить,
    # ни с кем не связано
    #new_head_value - откуда пришли в начало ребра
    # new_tail_value - куда пойдём из конца ребра
    non_ind = get_index(None, starting_town)
    starting_town_cutted = starting_town[:non_ind]
    ending_town_cutted = ending_town[:non_ind]
    cou = 1
    tail = get_index(head_1, ending_town_cutted)
    head = get_index(tail_1, starting_town_cutted)

    if tail == -1 or head == -1:
        if tail == -1 and head == -1:
#            print("for_del", for_deleting)
            pass
        elif tail == -1: #проверяемое ребро соединяется только своим концом с добавленными, идём по
            # добавленным до разрыва
            y = ending_town_cutted[head]
            x = get_index(y, starting_town_cutted)
            while x != -1:
                y = ending_town_cutted[x]
                x = get_index(y, starting_town_cutted)
            for_deleting = [y, head_1]
#            print("for_del", for_deleting)
        else: #проверяемое ребро соединяется только своим ачалом с добавленным
            y = starting_town_cutted[tail]
            x = get_index(y, ending_town_cutted)
            while x != -1:
                y = starting_town_cutted[x]
                x = get_index(y, ending_town_cutted)
            for_deleting = [tail_1, y]
#            print("for_del", for_deleting)
        return [False, for_deleting]

    new_head_value = starting_town_cutted[tail]
    new_tail_value = ending_town_cutted[head]
#    print(f"checking {new_head_value}, {new_tail_value}")
    while new_head_value != new_tail_value:
        tail = get_index(new_head_value, ending_town_cutted)
        if tail == -1:
            for_deleting = [new_tail_value, new_head_value]
#            print("for_del", for_deleting)
            return [False, for_deleting]

        new_head_value = starting_town_cutted[tail]

#        print(f"checking {new_head_value}, {new_tail_value}")
        if new_head_value == new_tail_value:
            return [True, 0]

        head = get_index(new_tail_value, starting_town_cutted)
        if head == -1:
            for_deleting = [new_tail_value, new_head_value]
#            print("for_del", for_deleting)
            return [False, for_deleting]

        new_tail_value = ending_town_cutted[head]
#        print(f"checking {new_head_value}, {new_tail_value}")
        if cou == NB_TOWNS:
            print("Miracle")
            return [True, 0]
    return [True, 0]

#a, b = [int(x) for x in input().split()]

#print(check_for_cycle(a, b))
'''
При выдаче False в последнем checking лежит ребро, обратное к тому, которое замкнёт цикл
'''