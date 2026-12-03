def min_index(arr):
    after = []
    min_idx = 0
    for j in range(len(arr)):
        if arr[min_idx] > arr[j]:
            min_idx = j
        # temp = arr[i]
        # arr[j]
        after.append(arr[min_idx])
        del arr[min_idx]
    return min_idx

test_arr = [5, 2, 9, 1, 15, 6]

# print("test arr:", test_arr)
# foo =min_index(test_arr)
# print(foo)

# insertion sort
def insertion_sort(arr, data):
    find_index  = -1
    for i in range(0, len(arr)):
        if arr[i] > data:
            find_index = i
            break
        if find_index == -1:
            return len(arr)
        return find_index

before = [3, 5, 19, 12, 15]
after = []

print("before:", before)
for i in range(len(before)):
    date = before[i]
    index = insertion_sort(after, date)
    after.insert(index, date)

print("after:", after)

#foo = []
#ins_pos = insertion_sort(foo, 7)
#print("빈 배열에 데이터를 삽입할 때:", ins_pos)

#foo = [3, 5, 9, 12, 15]
#int_pos = insertion_sort(foo, 7)
#print("배열에 이미 데이터가 있을때:", int_pos)

#foo = [3, 5, 9, 12, 15]
#int_pos = insertion_sort(foo, 700)
#print("끝까지 비교해도 나보다 큰 값이 없을때:", int_pos)