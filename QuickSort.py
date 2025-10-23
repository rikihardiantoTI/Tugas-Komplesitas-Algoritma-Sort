 
def quick_sort(arr):
   
    if len(arr) <= 1:
        return arr
    
    
    pivot_tuple = arr[len(arr) // 2]
    pivot_score = pivot_tuple[1]
    
    left = [x for x in arr if x[1] < pivot_score]
    middle = [x for x in arr if x[1] == pivot_score]
    right = [x for x in arr if x[1] > pivot_score]
    
    
    return quick_sort(left) + middle + quick_sort(right)

 
students = [
    ("Andi", 78),
    ("Budi", 65),
    ("Citra", 85),
    ("Dewi", 72),
    ("Eka", 90)
]

 

print("Data Asli:", students)
print("-" * 30)

 
quick_sort_result = quick_sort(students[:])
print("Hasil Quick Sort:")
print(quick_sort_result)