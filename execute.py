def search_trie(trie, word, char):
    node = trie    
    for char in word:
        found = False
        for child in node[3]:
            if child[0] == char:
                node = child
                found = True
                break
        if not found:
            return []
    if(char == "="):
        return node[1]
    else: 
         return node[2]
    

def search_year(sorted_list, year, cmp):
   
    result = []
    low = 0
    high = len(sorted_list) - 1
    
    if cmp == '=':
        while low <= high:
            mid = (low + high) // 2
            mid_year = sorted_list[mid][0]
            
            if mid_year == year:
                return [sorted_list[mid][1]]  
            elif mid_year < year:
                low = mid + 1
            else:
                high = mid - 1
        return [] 
    
    elif cmp == '>=':
        while low <= high:
            mid = (low + high) // 2
            mid_year = sorted_list[mid][0]
            
            if mid_year < year:
                low = mid + 1
            else:
                high = mid - 1
        
        result = [sorted_list[i][1] for i in range(low, len(sorted_list))]
        return result
    
    elif cmp == '<=':
        while low <= high:
            mid = (low + high) // 2
            mid_year = sorted_list[mid][0]
            
            if mid_year <= year:
                low = mid + 1
            else:
                high = mid - 1
        
        result = [sorted_list[i][1] for i in range(0, high + 1)]
        return result
    
    return []
################################
# Non Editable Region Starting #
################################
def my_execute( clause, idx ):
################################
#  Non Editable Region Ending  #
################################


     if len(clause) == 2:
        prefix_query = ""
        i = 1
        s = clause[0][2]
        while(i < len(s) and s[i] != '%' and s[i] != "'"): 
                prefix_query += s[i] 
                i += 1
        if(clause[0][1] == "="):
            result1 = search_trie(idx[0], prefix_query, "=")
        else: 
                result1 = search_trie(idx[0], prefix_query, "LIKE")
        result2 = search_year(idx[1], int(clause[1][2]), clause[1][1])        
        result = list(set(result1) & set(result2))
        return result 
             
     else:
          if clause[0][0] == "name":
                prefix_query = ""
                i = 1
                s = clause[0][2]
                while(i < len(s) and s[i] != '%' and s[i] != "'"): 
                        prefix_query += s[i] 
                        i += 1
                if(clause[0][1] == "="):
                    result = search_trie(idx[0], prefix_query, "=")
                    return result
                else: 
                     result = search_trie(idx[0], prefix_query, "LIKE")
                     return result
          elif(clause[0][0] == "year"):
                   result = search_year(idx[1], int(clause[0][2]), clause[0][1])
                   return result
     
    
	