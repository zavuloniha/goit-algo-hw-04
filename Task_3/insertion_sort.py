def insertion_sort(lst):
    lst = lst[:]#создать копию для того чтоб результат был в новом списке а не замененный входной список
    #поверхностная копия то же самое что lst = lst.copy()
    for i in range(1, len(lst)):
        key = lst[i]
        j = i-1
        while j >=0 and key < lst[j] :
                lst[j+1] = lst[j]
                j -= 1
        lst[j+1] = key 
    return lst

numbers = [5, 3, 8, 4, 2]
r = insertion_sort(numbers)
print(r)
