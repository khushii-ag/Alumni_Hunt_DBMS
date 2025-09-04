def create_trie():
    return ['*', [], [], []]  

def insert_trie(trie, word, word_id):
    node = trie
    for char in word:
        found = False
        for child in node[3]:
            if child[0] == char:
                node = child
                found = True
                break
        if not found:
            new_node = [char, [], [], []] 
            node[3].append(new_node)
            node = new_node
        node[2].append(word_id)
    node[1].append(word_id)


################################
# Non Editable Region Starting #
################################
def my_index( tuples ):
################################
#  Non Editable Region Ending  #
################################

     trie = create_trie()
     sorted_list = []
     ids = [t[0] for t in tuples]
     years = [(int(item[2]), i) for i, item in enumerate(tuples)]
     names = [t[1] for t in tuples]
     disk = ids
     for i in range(len(names)):
          insert_trie(trie, names[i], i)
     sorted_list = sorted(years)
     idx_stat = [trie, sorted_list] 
     return disk, idx_stat
	
