# Problem:
# Write a function reverse_words_strict(s: str) -> str. You are given a string s that may have leading spaces, trailing spaces, and multiple spaces between words. Your task is to reverse the order of the words and return a single string where words are separated by exactly one space, with no extra spaces anywhere.

str= ' the sky is blue '
def reverse_words(str):
    templist= str.split()
    n= len(templist)
    i=0
    j=n-1
    while i<=j:
        temp= templist[i]
        templist[i]=templist[j]
        templist[j]=temp
        i+=1
        j-=1
        
    strin= " ".join(templist)
    return strin



result = reverse_words(str)
print(result)