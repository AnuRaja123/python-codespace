def merge_and_sort(list1, list2):
    # Merge the two lists
    merged_list = list1 + list2
    # Sort the merged list
    merged_list.sort()
    return merged_list

# Test the function
list1 = [12, 45, 23, 67]
list2 = [34, 89, 5, 23]
sorted_merged_list = merge_and_sort(list1, list2)

print("Merged and sorted list:", sorted_merged_list)
