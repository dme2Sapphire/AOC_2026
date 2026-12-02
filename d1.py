import heapq
from collections import Counter

with open("input1.txt", "r") as ipt:
    ingIDs = [int(i) for i in ipt]

    # if it were a interview I would manually track count with a dict
    # but we are in AOC so we just throw them in Counter
    # Shoutout to python XD

    count_ingIDs = Counter(ingIDs)

    # also in a interview you use a heap with capacity same as desired count
    # then iterate the item types
    # or for such a small number like 3 
    # you just manually keep track of the current most common 3

    # After checking someone else's solution
    # I found out it's better to not unpack here
    # Instead, use math.prod(most_common_list) to calculate
    # that makes the code work with different retreival count
    # also more elegent

    id1, id2, id3 = count_ingIDs.most_common(3)
    print(f"Day1_1:{id1[0] * id2[0] * id3[0]}")

    # Counter doesn't implement least_common, 
    # so I just copied source from Counter lib
    id1, id2, id3 = heapq.nsmallest(3, count_ingIDs.items(), key=lambda c: c[1])
    print(f"Day1_2:{id1[0] * id2[0] * id3[0]}")
