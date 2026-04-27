# Problem:
# Write a function swap_adjacent(pairs: list[tuple]) -> list[tuple] that takes a list of 2‑element tuples (e.g., coordinates, key‑value pairs) and returns a new list where the two elements inside each tuple are swapped. Do not modify the original list of tuples (honor tuple immutability).

olist= [(1, 'a'), (2, 'b'), (3, 'c')]
def swap_adjac(lst):
    nlist=[]
    for i in lst:
        temp= i[0]
        temp1= i[1]
        tup= (temp1, temp)
        nlist.append(tup)
    return nlist

result = swap_adjac(olist)
print(result)