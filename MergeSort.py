 
def merge_sort(arr):
     
    if len(arr) <= 1:
        return arr

 
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

     
    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

   
    merged = []
    i = 0   
    j = 0   

    while i < len(sorted_left) and j < len(sorted_right):
  
        if sorted_left[i][1] < sorted_right[j][1]:
            merged.append(sorted_left[i])
            i += 1
        else:
            merged.append(sorted_right[j])
            j += 1

 
    merged.extend(sorted_left[i:])
    merged.extend(sorted_right[j:])
    
    return merged

 
students = [
    ("Andi", 78),
    ("Budi", 65),
    ("Citra", 85),
    ("Dewi", 72),
    ("Eka", 90)
]

 

print("Data Asli:", students)
print("-" * 30)

 
merge_sort_result = merge_sort(students[:])
print("Hasil Merge Sort:")
print(merge_sort_result)