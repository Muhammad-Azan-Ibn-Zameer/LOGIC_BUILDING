
#* 1. Implement basic string compression (e.g., "aabcccccaaa" becomes "a2b1c5a3").

# Problem: String Compression (Python #1)
# Pattern: Linear scan + group counting
# Trick: Keep the current char and a count. When the next char differs, save "char+count", then reset.
#        Don't forget to save the last group after the loop.
# Time: O(n) one pass
# Space: O(n) for the result

def compress_str(value):
    if not value:
        return ""
    parts = []    
    count = 1
    curr = value[0]
    for ch in value[1:]:
        if ch == curr:
            count += 1
        else:
            parts.append(f'{curr}{str(count)}')
            count = 1
            curr = ch
   
    parts.append(f'{curr}{str(count)}')
    return "".join(parts)
  
 
# print(compress_str("aabcccccaa"))
# print(compress_str("ttzzxxttzzxx"))
# print(compress_str(""))



#* 2. Write a function to transpose a 2D matrix without using NumPy or `zip`.

# Problem: Tranpose the 2D matrix (Python #2
# Pattern: Nested loops over a 2D grid, building a new matrix
# trick: find the no of rows and columns then covert rows into colums and columns into rows which means
#          loop through the column and create rows inside it (bcz we need the rows to be exact no of columns so we need to create rows with in columns so it iterates 3 times means create 3 rows)
#           lopp through the row and create columns inside it (bcz we need the columns to be exact no of rows so we need to create columns with in the rows it it iterates 2 times mens create 2 rows per time)

# Time: O(n), n = total number of items (rows x columns).
#       The two loops together visit each item exactly once.
#       10x more items -> about 10x more steps.
# Space: O(n), the new matrix holds every item again.
#        10x more items -> about 10x more memory.
matrix_2D = [
    [1,2,3],
    [4,5,6]
    ]

def transpose_2D_matrix(matrix):
    tranpose_matrix = []

    total_columns = len(matrix[0])
    total_rows = len(matrix)

    for i in range(total_columns): # why inside column we create row ? bcz we have 3 columns and in tranpose we need to convert 3 columns into 3 rows
        row = []
        for j in range(total_rows):
            item1 = matrix[j][i]
            row.append(item1)
        tranpose_matrix.append(row)
    print(tranpose_matrix)


# transpose_2D_matrix(matrix_2D)


#* 3 Rotate a list to the right by `k` steps.

# Problem : Rotate the list to right by k steps [1,2,3,4,5] if k = 2 then [4,5,1,2,3]
# pattren : Repeat a one-step rotation, with k reduced using modulo
# Trick :  k % len(list) removes useless full rotations (k = 7 on 5 items is the same as 2). Each step: pop the last item, insert it at the front.

# Time : : O(n * k), because insert at index 0 shifts every item, and you repeat it k times
#* Time O(n * k) -> Take n = 10 and k = 2:
#* One rotation touches all 10 items, because insert(0, ...) pushes every other item one step to the right.
#* You do that 2 times, so about 10 x 2 = 20 steps.

# Space: O(1), the list is changed in place and only a few variables are used
#* space means the extra memory your code creates does not grow with the input. 
#* Here you create only steps_to_move, i, and item (one value at a time). You never build a new list,
#* because the original list is changed in place. A list of 5 items or 5 million items uses the same three variables.

nums_list = [1,2,3,4,5]
def rotate_list(given_list , k):
    if len(given_list) == 0:
        return []
    
    steps_to_move = k % len(given_list)
    i = 0
    while i < steps_to_move:
        item = given_list.pop()
        given_list.insert(0,item)
        i+=1

    return given_list

# print(rotate_list(nums_list , 2))

#* 4. Find all duplicate elements in a list without using built-in sets.

# problem : find all duplicates items in a list
# Pattren : frequency map (hash map counting)
# Trick : count every item in a dict in one pass, then keep the keys whose count is above 1
# Time : O(n) time, since there’s one pass to count and one to filter
# Space : O(n) space for the dict

nums_list = [1, 2, 3, 2, 4, 5, 1] 

def find_duplicates(nums):
    duplicates = {}
    if len(nums) <= 1:
        return []
    for i in nums:
        duplicates[i] = duplicates.get(i , 0) + 1
    return [x for (x,y) in duplicates.items() if y > 1]
   
# print(find_duplicates(nums_list))
# print(find_duplicates([]))
# print(find_duplicates([7]))


#* 5. Write a function to find the longest common prefix string amongst an list of strings.

# problem : find the longest prefix amongst the list of string
# pattren : vertical scanning with zip(*lst)
# Horizontal : scanning would compare whole words: take word 1 and word 2 and find their common prefix, then compare that result with word 3.
# Vertical : scanning reads column by column: check the first letters of all words, then the second letters, and so on, stopping at the first
# column that isn’t all the same.
# trick : zip groups the letters at the same position across all words of the list, then we check does that group have all elements same?
#.        if then this will be added to the prefix if not loops break and prefix returned

#* Time O(n*m)
#* where n is the number of words and m is the shortest word length in the list
#* (prefix ki length zyada se zyada m hoti hai kyunke zip sab se choti word pe ruk jata hai,
#*  aur aksar us se kam hoti hai kyunke break pehle mismatch pe loop rok deta hai)

# ["apple", "apple", "apple"].

# Time

# n = 3 words, m = 5 (shortest word ki length)
# Columns = 5, aur har column mein 3 letters check hote hain (count pura group dekhta hai)
# Total = 3 × 5 = 15 checks, yahi O(n·m) hai

# Ab ["flower", "flow", "flght"] dekho. Yahan m = 4, to worst case 3 × 4 = 12 checks banta hai. Lekin teesre column (o, o, i) pe break ho jata hai, to asal mein sirf 3 × 3 = 9 checks hue. O(n·m) worst case hai, aur break actual kaam ko kam kar sakta hai.

# Growth ka andaza

# 1000 words, shortest length 10 → 10,000 checks
# Words double karke 2000 kar do → 20,000 checks, yani kaam bhi double
# Length double karke 20 kar do → phir double


#* space O(n+m)
#* you hold one column at a time, which is n letters, plus the prefix you build, which is at most m letters.

# ["apple", "apple", "apple"] ke liye:

# Ek waqt mein ek column ka group = 3 letters (n)

# Banta hua prefix = 5 letters tak (m)

# Total = 3 + 5 = 8 items, yahi O(n + m) hai


def longest_common_prefix(lst):
    longest_prefix = ''
    if len(lst) == 0 :
        return ""
    if len(lst) == 1:
        return lst[0]
        
    for x in zip(*lst):
       print(x.count(x[0]),x[0])
       if len(x) > x.count(x[0]):
            break
       else:
        longest_prefix+=x[0]

       
    return(longest_prefix)

# print(longest_common_prefix(["flower", "flow", "flight"]))
# print(longest_common_prefix(["flower"]))
# print(longest_common_prefix([]))
# print(longest_common_prefix(["dog", "racecar", "car"]))
# print(longest_common_prefix(["interview", "internet", "interval"]))
# print(longest_common_prefix(["apple", "apple", "apple"] ))
# print(longest_common_prefix(["alone"]))
# print(longest_common_prefix(["flower", "flow"]))
# print(longest_common_prefix(["abxc", "abyc", "abzc"]))




#* 6. Check if an IP address string is a valid IPv4 address without using the `ipaddress` module.

# pattren : loop and if condition
# trick :  check each condition on which an IPV4 number does not satisfy and return false if that condition is true
# time O(n)
# space O(1)

def check_IPV4(ip_address):
   ip_list = ip_address.split(".")
   if len(ip_list) <  4 or  len(ip_list) > 4:
       return False

   if len(ip_list) == 4:
       for i in ip_list:
           
           if not i.isdigit():
               return False

           num = int(i)
           if not (0 <= num <= 255):
                return False

           if i.startswith('0') and i != '0':
               return False

       return True 
            
           

# print(check_IPV4("192.168.1.1"))
# print(check_IPV4("0.0.0.0"))
# print(check_IPV4("255.255.255.255"))
# print(check_IPV4("256.100.50.25"))

# print(check_IPV4("192.168.1"))
# print(check_IPV4("192.168.1.a"))
# print(check_IPV4("192.168..1"))
# (print(check_IPV4("192.168.1")))
# print(check_IPV4("192.168.01.1"))




#* 7. Write a script to format a list of messy phone number strings into a standard `(XXX) XXX-XXXX` format.

import re
def formate_messy_ph(num_str):
    if num_str.strip() == '':
        return False
    
    #clean_num_str = "".join(c for c in s if c.isdigit()) alternative
    clean_num_str = re.sub(r"\D" , "" , num_str)
    if (len(clean_num_str) == 11 and clean_num_str[0] == '1'):
        clean_num_str = clean_num_str[1:]
    elif (len(clean_num_str) != 10):
        return False

    return f'({clean_num_str[0:3]}) {clean_num_str[3:6]}-{clean_num_str[6:]} '


phones = [
    "123-456-7890",
    "(123) 456-7890",
    "123.456.7890",
    "123 456 7890",
    "1234567890",
    "+1 123 456 7890",
    "1-123-456-7890",
    "  (123)456-7890  ",
    "123-45-67890",
    "123-45-67890",
    "123-45-678901",
    "123-45-6789",
]

for p in phones:
    pass
    # print(formate_messy_ph(p))


#* 8. Merge two sorted lists into a single sorted list without using the `.sort()` method.
# pattern : two pointers (the merge step of merge sort)
# trick : both lists are already sorted, so the smallest unused item is always at the front of one of them.
#         Compare the two front items, put the smaller one into the new list, and move only the pointer of the list it came from.
#         When one list runs out, the rest of the other is already sorted, so add it to the end as it is
# time O(n + m) : each pointer only moves forward and never goes back, so every item is looked at once. n and m are the lengths of the two lists,
                 # so this is one pass over all the items (yani jitne zada n or m inputs ka size huga otna zada time lagy ga
                 
# space O(n + m) : the new list holds every item from both lists (not counting the input lists, which already exist)
def merge_sort_list(lst1 , lst2):
    if (len(lst1) == 0) and (len(lst2) == 0):
        return []
    merged_sorted = []
    x = 0
    y = 0
    while (x < len(lst1) and y < len(lst2)):
        item_1 = lst1[x]
        item_2 = lst2[y]
         
        if item_1 < item_2:
            merged_sorted.append(item_1)
            x+=1
        else:
            merged_sorted.append(item_2)
            y+=1

    while x < len(lst1):
       merged_sorted.append(lst1[x])
       x+=1
    while y < len(lst2): 
        merged_sorted.append(lst2[y])
        y+=1

    return merged_sorted

# print(merge_sort_list([1, 4, 7], [2, 3, 9]))
# print(merge_sort_list([1, 2, 3], [4, 5, 6]))
# print(merge_sort_list([], [] ))
# print(merge_sort_list([-3, 0, 5], [-5, -1, 8]))
# print(merge_sort_list([], [1, 2] ))
# print(merge_sort_list([1, 2, 2, 3], [2, 4]))
# print(merge_sort_list([1, 3, 5], [1, 3, 5]))


#* 9. Find the length of the longest substring without repeating characters.

# pattern : brute force (nested loops, expanding substring from every start index)
# trick : from each start index, keep adding characters until one repeats inside the current substring, record that length, and the answer is the biggest length found
# time O(n²) : n start positions, each one scans and copies up to n characters
# space O(n·k) as written, because the dict stores substrings. Tracking only the best length would cut it to O(k)

def longest_subStr_len(str):
    if(str == ""):
        return ("" , 0)
    
    final_result = {}
    index = 0
    for x in str:
        curr_val = x
        curr_result = curr_val
        for y in str[index+1:]:
            if y not in curr_result :
                curr_result += y
            else:
                break
        final_result[curr_result] = len(curr_result)
        index +=1

    for k,v in final_result.items():
        if v == max(final_result.values()):
            return (k,v)
        
    

# print(longest_subStr_len("abcabcbb"))
# print(longest_subStr_len("bbbbb"))
# print(longest_subStr_len("pwwkew"))
# print(longest_subStr_len("dvdf"))
# print(longest_subStr_len("aab"))
# print(longest_subStr_len("   "))



#* 10. Generate all possible permutations of a given list of numbers.

# pattern : recursion (pick one item to go first, then permute the rest)
# trick : for each item, remove it, get all permutations of the remaining items from a smaller call, and put the item in front of each one. 
# The base case is an empty list, which returns [[]]
# time O(n² · n!) :  as written, usually quoted as O(n · n!) : there are n! permutations and each has n items, so just writing the output
# costs n · n!. Your version also rebuilds [curr] + j at every level of the recursion, which adds one more factor of n
# space O(n · n!) : the result holds n! lists of n items each. The recursion goes n levels deep, but that is small next to the result
def permutations(num_list):
    if len(num_list) == 0:
        return [[]]
    result = []
    count = 0
    for i in num_list:
        curr = i
        remaning = num_list[:count] + num_list[count+1:]
        for j in permutations(remaning):  
            new_list = [curr] + j
            result.append(new_list) 
        count+=1
    return result

# print(permutations([1,2,3]))
# print(permutations([1, 2]))
# print(permutations([1, 2, 3, 4]))
# print(permutations([]))
# print(permutations([7]))
# print(permutations([-1, 0, 1]))
# print(permutations([1, 1, 2]))


#* 11. Reverse a list in place with a two-pointer approach (no `reverse()`, slicing or `reversed`). 
#* Then extend it to reverse only the segment between indices `i` and `j`

# pattern : two pointers from opposite ends (swap and move inward)
# trick : put one pointer at each end, swap the two items, move left forward and right back, and stop when left is no longer before right.
# Part 2 is the same loop, with the pointers starting at i and j instead of the two ends
# time O(n) : about n/2 swaps, and constants are dropped. For part 2 it is O(j - i + 1), which is at most n
# space O(1) : the swap needs no extra list, only the two pointers
def reverse_list(num_list , a=None , b=None):
    if len(num_list) <= 1:
        return num_list

    # reversing the whole list and reverse a specfic part of the list
    if i is None:
        i = 0
    if j is None:
        j = len(num_list) - 1

    # my rule: bad indices leave the list unchanged
    if i < 0 or j >= len(num_list):
        return
    
   
    while(i<j):
         # storing values
         num1 = num_list[i]
         num2 = num_list[j]
    
         # replacing vlaues
         num_list[i] = num2
         num_list[j] = num1

         # counter increment and decrement to get next values
         i+=1
         j-=1

    print(num_list)


# reverse_list([1, 2, 3, 4, 5] ,1,3)
# reverse_list([1, 2, 3, 4, 5, 6])
# reverse_list(['a', 'b', 'c', 'd'] ,1,3)
# reverse_list([1, 2] )
# reverse_list([1] )
# reverse_list([1] )
# reverse_list([1, 2, 1] )


# 12. Merge multiple dictionaries, summing the values for keys that appear in more than one dictionary.
# pattern : frequency map / accumulate into a dict
# trick : loop over every dict's items, and add each value into result using get with a default of 0, so the first sighting of a key needs no special case
# time O(N) : N is the total number of keys across all the dicts, one pass, each update constant
# space O(K) : the result holds one entry per distinct key
def merge_dict(*dicts):
    result = {}
    for d in dicts:
        for (k,v )in d.items():
            result[k] = result.get(k,0) + v 

    return result

# print(merge_dict({"a": 1, "b": 2}, {"b": 3, "c": 4}))
# print(merge_dict({"apple": 5, "banana": 2}, {"banana": 3, "cherry": 7}, {"apple": 1, "cherry": 3}))
# print(merge_dict({}, {}))
# print(merge_dict({"a": 5}))
# print(merge_dict({"a": 1.5, "b": 2}, {"a": 2.5, "b": -2}))

#* 13. Write a function that takes a text block and returns a dictionary of word frequencies, ignoring punctuation.
# pattern : frequency map (hash map counting)
# trick : delete punctuation with translate, lowercase, split on whitespace, then count each word with get and a default of 0
# time O(n) : n is the number of characters. translate, lower, and split each pass once, and counting is one pass over the words
# space O(n) : the cleaned copy of the text and the word list both scale with the text, plus O(k) for the dict of k distinct words
import string
def create_dict(text:str):
    result = {}
    #* to remove punctuations
    table = str.maketrans("" ,"" , string.punctuation)
    new_text = text.translate(table) # it removes what is in ( string.punctuation) from the text

    list_text = new_text.lower().split()


    for i in list_text:
        result[i] = result.get(i,0) + 1

    return result

# print(create_dict("Hello,    world! This is a test. Hello again."))
# print(create_dict("a()*$*$*#@BAZAN H A a Hi hi Hi"))
# print(create_dict("Hello, world! Hello, Python."))
# print(create_dict(" lots of spaces " "" "...!!!???"))
# print(create_dict("line one\nline two"))
# print(create_dict("...!!!???"))



#* 14 Group an list of strings into anagrams (e.g., `["eat", "tea", "tan", "ate", "nat", "bat"]`).

def group_anagrams(list):
    if len(list) == 0:
        return False
    
    store = {}
    for i in list:
        sorted_word = "".join(sorted(i))
        store[sorted_word] =  store.get(sorted_word , []) + [i]
    return [*store.values()]

# print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))


#* 15. Find the symmetric difference of two sets (elements in either set, but not both) using dictionary logic.

def find_symmetric_diff(set1 , set2):
    store = {}
    new_set = set()
    for i in set1:
            store[i] = store.get(i ,0) + 1
    for i in set2:
         store[i] = store.get(i ,0) - 1

    for i in store:
       if store[i] != 0:
           new_set.add(i)
    return new_set




# print(find_symmetric_diff({1, 2, 3, 4}, {3, 4, 5, 6} ))
# print(find_symmetric_diff({"a", "b", "c"}, {"b", "c", "d"} ))
# print(find_symmetric_diff(set(), {1, 2} ))
# print(find_symmetric_diff(set(), set()    ))
# print(find_symmetric_diff({1, "1"}, {1, 2}   ))
# print(find_symmetric_diff({-1, 0, 5}, {5, 8}    ))

#* 16. Invert a dictionary, but if multiple keys have the same value, group the original keys in a list under the new key.

# pattern : grouping with a dict (key = the original value, bucket = list of original keys)
# trick : first pass builds a list for every value, so the first key and later keys go through one line. Second pass replaces each one-item list with its bare key,
#  as the question asks. A list in the result always means several keys, because dict keys can't be lists
# time O(n) : one pass over the items and one pass over the result, each step is constant on average
# space O(n) : the result holds every original key once, plus a list for each distinct value
def invert_dict(dicts):
    result = {}
    for (k,v) in dicts.items():
        result.setdefault(v,[]).append(k)

    for k in result:
        if len(result[k]) == 1:
            result[k] = result[k][0]

    print(result)
# invert_dict({"a": 1, "b": 2, "c": 3})
# invert_dict({"x": "red", "y": "blue", "z": "red", "w": "red"})
# invert_dict({"a": 5, "b": 5, "c": 5})
# invert_dict({"ab": 1, "cd": 1 })

#* 17. Write a dictionary comprehension that maps characters in a string to their ASCII values.
# pattern : dict comprehension
# trick : {key: value for item in iterable}, with ord(char) as the value. Repeated characters rewrite the same pair, so the dict holds each distinct character once
# time O(n) : one pass over the string, ord and dict insertion are constant
# space O(k) : one entry per distinct character, at most n
def dict_comprehension(val):
    comprehension = {x : ord(x) for x in val}
    return comprehension

# print(dict_comprehension("Azan"))



#* 17. Check if dictionary A is a subset of dictionary B (all keys and values match).

# Pattern: iterate over the smaller dict (A) and look each item up in the bigger one (B)
#          because A must be fully contained, so every item of A needs a check.
# Trick:   sentinel object() as the .get() default, because it can never equal a real
#          value, so "missing key" and "value is None" stay distinguishable.
# Time:    O(len(a)), because we do one dict lookup (O(1) average) per item of A.
# Space:   O(1), because we only add one sentinel object and copy nothing.
def dict_sub_set(a ,b):
    if (len(a) > len(b)):
        return False
    unique = object()
    for (k,v) in a.items():
       if (b.get(k ,  unique) != v):
           return False
    return True
           

# print(dict_sub_set({"a": 1, "c": 3} , {"a": 1, "b": 2, "c": 3, "d": 4} ))
# print(dict_sub_set({"a": 1, "c": 99}, {"a": 1, "b": 2, "c": 3, "d": 4}))
# print(dict_sub_set({"a": 1, "b": 2, "c": 3, "d": 4} , {"a": 1, "b": 2, "c": 3, "d": 4} ))
# print(dict_sub_set({"a": 1, "b": 2, "c": 3, "d": 4, "e": 5}  , {"a": 1, "b": 2, "c": 3, "d": 4} ))
# print(dict_sub_set({"a": 1, "z": 5}, {"a": 1, "b": 2, "c": 3, "d": 4}))
# print(dict_sub_set({}, {"a": 1, "b": 2, "c": 3, "d": 4}))

#* 18. Implement a cache function that uses a dictionary to store the results of a recursive Fibonacci sequence.
# Pattern: memoization (top-down dynamic programming), recursion plus a dict of saved answers.
# Trick:   check the cache first, and on a hit return cache[n] (the saved answer, not the key n).
# Time:    O(n), because each value from 0 to n is computed once and every repeat is an O(1) lookup.
# Space:   O(n), because the cache holds n+1 entries and the recursion stack goes n levels deep.
cache = {}
def fibonacci_seq(n):
    if  n in cache:
        return cache[n]
    
    if (n == 1):
        cache[n] = n
        return 1
    
    elif(n == 0):
        cache[n] = n
        return 0

    left =  fibonacci_seq(n-1) 
    right = fibonacci_seq(n-2)
    print(left , right , "A")
    result = left + right
    cache[n] = result
    return result

# print(fibonacci_seq(10) , cache)




#* 19. Convert a list of edges `[(1, 2), (2, 3), (1, 3)]` into an adjacency list (dictionary) for graph traversal.

# pattern : adjacency list with a dict (grouping)
# trick : for each edge (a, b), skip it if already stored, add b to a's list, and for an undirected graph also add a to b's list (once if a == b). Make sure every node ends up as a key, so a lookup never raises a KeyError
# time O(E · d) : one pass over the E edges, and each duplicate check scans a neighbor list of up to d items (O(E) if neighbors are kept in a set)
# space O(V + E) : one key per node, plus one list item per stored edge (twice as many for undirected)
def grap_tarversal(edges_list):
    result = {}

    #* uni-directional
    # for (k,v) in edges_list:
    #     if (k in result) and (v in result[k]): #* to avoid duplicates
    #         continue
    #     result.setdefault(k,[]).append(v)
    #     if(v not in result): #* if the values does not exists before then add it as empty bcz it has. not group
    #         result[v] = []


    #* bie-directionally converting a list of edges into an adjacency list dictionary means (each item of node connect with its neghbour undera key which both nodes share)
    # for (k,v) in edges_list:
    #     if (k in result) and (v in result[k]):
    #         continue
    #     result.setdefault(k,[]).append(v)
    #     if k == v:
    #         continue
        # result.setdefault(v,[]).append(k)
    print(result)
    return result

# grap_tarversal([(1, 2), (2, 3), (1, 3)]). 
# grap_tarversal([(1, 2), (2, 3), (1, 3) , (1,2)])
# grap_tarversal([(1, 2), (2, 3), (1, 3) , (1,2) ,(1,1)])


#* 20. Write a function to sort a dictionary by its values rather than its keys.
# pattern : sort with a key function
# trick : sort the dict's items (key-value pairs), not the dict itself, with key=value of each pair, 
# then rebuild a dict from the sorted pairs. Dicts keep insertion order, so the new dict stays sorted. 
# Sort is stable, so ties keep their original order
# time O(n log n) : sorting n pairs dominates, building the dict is O(n)
# space O(n) : the list of pairs and the new dict each hold n entries
def sort_dict_by_val(dicts, descending=False):
    return dict(sorted(dicts.items() , key = lambda x : x[0] , reverse=descending))

# print(sort_dict_by_val({"a": 3, "b": 1, "c": 2}))
# print(sort_dict_by_val({"apple": 50, "banana": 20, "cherry": 35}))



#* 21. Write a `@timer` decorator that prints the execution time of the function it decorates.


import time
def timer(fn):
    def wrapper(*args , **kwargs):
        start_time = time.perf_counter()
        result = fn(*args ,**kwargs)
        end_time = time.perf_counter() - start_time
        print(f"{fn.__name__} took {end_time}s to execute")
        return result
    return wrapper

@timer
def heavy_cal():
    for i in range(1000):
       print("i = "  , i)
    print("loop ended")

# heavy_cal()


@timer
def add(a,b):
    return a + b

# print(add(10,12)) 



#* 22. Create a `@retry(n)` decorator that will retry the function `n` times if it raises an Exception.

# @retry(n=2) first calls retry(2), which returns decorator.
# Python then applies decorator to your function: cal = decorator(cal).
# decorator returns wrapper, so cal is now wrapper.
# When you call cal(1, 2), you are really calling wrapper(1, 2), which calls the original fn.
def retry(n):
    if n < 0:
        raise ValueError("n must be a positive number")
    def decorator(fn):
        def wrapper(*args , **kwargs):
            last_error = None
            for i in range(n+1):
                try:
                    print(f"trying loop {i} times" )
                    result = fn(*args , **kwargs)
                    return result
                except Exception as e:
                    last_error = e
                   
            raise last_error

        return wrapper
    return decorator


@retry(n=2) #* this get called return the function which behaves as a decorator function
def cal(a,b):
    return a + b

# print(cal(1,2))


# @retry(n=-1)
# @retry(n=0)
@retry(n=2)
def divide(a,b):
   return  a / b

# print("result1" ,  divide(0,2))
# print("result2" , divide(2,0))









