import pandas as pd
import re

### Unique books: 272784

input_file = r"D:\BigData\ratings.txt"  
output_file = r"D:\BigData\ratings.csv"  

print('Begin work...')

rows = []

with open(input_file, "r", encoding="utf-8", errors="replace") as fin:
    
    for line in fin:
        
        m = re.search(r"/works/(OL\d+W).*?\t(\d+)\t(\d{4}-\d{2}-\d{2})", line)
        
        book_id, rating, date = m.groups()
        rows.append({
            "book_id": book_id,
            "rating": int(rating),
            "rating_date": date
        })        
        
df = pd.DataFrame(rows)

if(1):
    df.to_csv(output_file, index=False)    
    
##########################################
##########################################
##########################################

print('\nJob finished')    
    