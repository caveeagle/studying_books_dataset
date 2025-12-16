import pandas as pd
import re

### Unique books: 272784

input_file = r"D:\BigData\ratings.csv"  
output_file = r"D:\BigData\top_1000_books.csv"  

print('Begin to work...')

df = pd.read_csv(input_file, delimiter=",")
        
##########################################
##########################################
##########################################

unique_books = df["book_id"].nunique()

print('Unique books:',unique_books)

top_1000 = (
    df.groupby("book_id")
      .size()
      .reset_index(name="rating_count")
      .sort_values("rating_count", ascending=False)
      .head(1000)
)    

if(1):
    print(top_1000)
if(1):
    top_1000.to_csv(output_file, index=False)

##########################################
##########################################
##########################################

print('\nJob finished')    
    