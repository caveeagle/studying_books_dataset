import re

import pandas as pd

input_book_file = r"D:\BigData\books_subset.txt"
  
input_authors_file  = r"D:\BigData\library_authors_dump.txt"

output_file = r"D:\BigData\authors_subset.txt"

print('Begin to work...')

###################################################        

authors_list = []

pattern = re.compile(r'OL\d+A')

with open(input_book_file, 'r', encoding='utf-8', errors='replace') as f_in:
    
    for line in f_in:
        
        ids = [m.group(0) for m in pattern .finditer(line)]
        
        for id_ in ids:
        
            authors_list.append(id_)

print("Author's list have made!\n")                
        
###################################################        
###################################################        

str_count = 0
        
with open(input_authors_file, 'r', encoding='utf-8', errors='replace') as f_in:

    with open(output_file, 'w', encoding="utf-8") as f_out:
            
        for line in f_in:

            str_count += 1
            
            if(str_count%100_000==0):
                print('\n',str_count//100_000) # max = 140
    
            start = 22
                    
            end = line.find("A", start)
            
            author_id = line[start:end + 1]
                
            if(author_id in authors_list):        
                    
                f_out.write(line)
                    
                print('o',end='', flush=True)


##########################################
##########################################
##########################################

print('\nJob finished!')    
    