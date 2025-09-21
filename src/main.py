import sorting
import random
import timeit
import test_sorting
import script8
import script9

print("-= ЗАДАНИЕ №3 =-")
ARR = [[random.randint(1, 100) for i in range(100)],
       [random.randint(1, 100) for i in range(1000)],
       [random.randint(1, 100) for i in range(10000)]]
def get_trio(arr, type, table):
    results = test_sorting.test(arr.copy())
    to_round = 5
    row = [len(arr), type, round(results[0], to_round), round(results[1], to_round), round(results[2], to_round)]
    print("|{:<8} {:<15} {:<11} {:<11} {:<11}|".format(*row))
table = []
print("o" + "-"*60 + "o")
print("|{:<8} {:<15} {:<11} {:<11} {:<11}|".format("Длина", "Тип массива", "Гибрид", "Heapsort", "Quicksort"))
for arr in ARR:
    print("|" + "-" * 60 + "|")
    results = test_sorting.test(arr)
    arr_sorted = results[3]
    arr_reversed = arr_sorted[::-1]
    get_trio(arr, "случайный", table)
    get_trio(arr_sorted, "отсорт.", table)
    get_trio(arr_reversed, "отсорт. обрат", table)
print("o" + "-"*60 + "o")


print("-= ЗАДАНИЕ №8 =-")
res = script8.get_count("prestuplenie-i-nakazanie.txt")
print("o" + "-"*25 + "o")
for row in res:
    print("|{:<20}{:<5}|".format(*row))
print("o" + "-"*25 + "o")



g = script9.Graph(4)

g.set_edge(0, 1, 2, 4)
g.set_edge(2, 2, 4, 4)
g.set_edge(3, 2, 2, 2)
g.set_edge(1, 2, 1, 1)
g.set_edge(1, 3, 2, 2)



print("-= ЗАДАНИЕ №9 =-")
distances, predecessors = g.deikstra('А')
data = []
print("o" + "-" * 35 + "o")
print("|Рассматриваемая вершина: А" + " "*9 + "|")
print("|" + "-" * 35 + "|")
for i in range(len(distances)):
    path = ">".join(g.get_path(predecessors, 'А', g.vershins[i]))
    print(f"|{path[-1]}: {path:<14} Расстояние: {distances[i]:<{5}}|")
print("o" + "-" * 35 + "o")




