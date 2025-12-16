import pandas as pd
import re

### Unique books: 272784

input_book_file = r"D:\BigData\library_works_dump.txt"
  
input_top_file  = r"D:\BigData\top_1000_books.csv"

output_file = r"D:\BigData\books_subset.txt"

print('Begin to work...')

df = pd.read_csv(input_top_file, delimiter=",")

books_list = df['book_id'].astype(str).to_list()

str_count = 0

#MODE = 'a'  # append
MODE = 'w'  # rewrite

with open(input_book_file, "r", encoding="utf-8", errors="replace") as f_in:

    with open(output_file, MODE, encoding="utf-8") as f_out:
        
        for line in f_in:
            
            str_count += 1
            
            if(str_count%1000_000==0):
                print('\n',str_count//1000_000) # max = 40
            
            start = 18          # пример фиксированной позиции
            end = line.find("W", start)
    
            book = line[start:end + 1]
            
            if(book in books_list):
                
                f_out.write(line)
                
                print('o',end='', flush=True)
                



##########################################
##########################################
##########################################

print('\nJob finished!')    
    