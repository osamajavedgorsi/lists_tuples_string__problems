# Problem:
# Write a function remove_duplicates(lst: list) -> list that takes a list of numbers and returns a new list with all duplicate values removed, while preserving the original order of first appearances.


olist= [3, 1, 4, 1, 5, 9, 2, 4, 6]
def remove_duplicat(lst):
    nlist=[]
    for i in lst:
        correct= True
        for j in nlist:
            if i==j:
                correct= False
        if correct:
            nlist.append(i)
    return nlist

result = remove_duplicat(olist)
print(result)