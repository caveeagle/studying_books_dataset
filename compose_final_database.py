
import re
import json
import pandas as pd
import numpy as np

#######################################################
#######################################################

books_subset_file = r"E:\_BigData\books_subset.txt"
  
authors_subset_file = r"E:\_BigData\authors_subset.txt"

ratings_file = r"E:\_BigData\ratings.csv"

print('Begin to work...')

#######################################################
#######################################################
 
print('Grouped ratings by books...')
 
df = pd.read_csv(ratings_file)

ratings = (
    df.groupby("book_id")["rating"]
      .apply(list)
      .to_dict()
)

print('Rating finished!')

#######################################################
#######################################################

authors = {}

with open(authors_subset_file, 'r', encoding='utf-8', errors='replace') as f_in:
    
    for line in f_in:

            start = 22
                    
            end = line.find("A", start)
            
            author_id = line[start:end + 1]

            json_start = line.find("{", end)
            json_str = line[json_start:]          # берём всё от первой '{' до конца строки
            
            data = json.loads(json_str)           # парсим JSON в словарь            
            
            author_name = data.get("name")
            
            birth_date = data.get("birth_date")
            
            birth_year = None
            
            if birth_date:
                m = re.search(r'\b([12]\d{3})\b', birth_date)
                if m:
                    birth_year = int(m.group(1))            
            
            authors[author_id] = {
                "name": author_name,
                "birth_year": birth_year,
            }

print("Maked author's dictionary")

#######################################################
#######################################################

print("Books processing...")

BOOKS = []

##########

borrowers_df = pd.read_csv("borrowers.csv")

rng = np.random.default_rng()

p = 0.5

##########

valid_genres = set(pd.read_csv("valid_genres.csv", header=None)[0])

##########

with open(books_subset_file, "r", encoding="utf-8", errors="replace") as f_in:

    for line in f_in:
            
            new_data = {}
            
            start = 18
                    
            end = line.find("W", start)
            
            book_id = line[start:end + 1]
            
            new_data['book_id'] = book_id 

            json_start = line.find("{", end)
            json_str = line[json_start:]
            
            data = json.loads(json_str)
            
            book_title = data.get('title')
            
            new_data['book_title'] = book_title
                        
            ########################
            
            old_authors = data.get("authors", [])
            
            new_authors = []
            
            for item in old_authors:
                # /authors/OL2675734A -> OL2675734A
                author_key = item.get("author", {}).get("key")
                if not author_key:
                    continue
            
                author_id = author_key.split("/")[-1]
            
                info = authors.get(author_id)
                if not info:
                    continue
            
                new_authors.append({
                    "author_name": info.get("name"),
                    "birth_year": info.get("birth_year"),
                })
            
            new_data['authors'] = new_authors            

            ########################
            
            subjects = data.get("subjects", [])
            
            new_data['genres'] = [s for s in subjects if s in valid_genres]            
            
            ########################
            
            new_data['borrowers'] = []
            
            # сколько читателей у книги (>= 1)
            k = rng.geometric(p)
        
            # выбираем k читателей равновероятно, с повторами
            borrower_idx = rng.integers(0, len(borrowers_df), size=k)
            picked = borrowers_df.iloc[borrower_idx]
        
            for _, b in picked.iterrows():
                new_data["borrowers"].append({
                    "borrower_id": int(b["borrower_id"]),
                    "library_id": b["library_id"],
                    "borrower_name": b["full_name"],
                })
            
            ########################
            
            new_data['ratings'] = ratings[book_id]
            
            BOOKS.append(new_data)
            
#######################################################
#######################################################

print('Write json file...')

if(1):
    with open("library_data.json", "w", encoding="utf-8") as f:
        for record in BOOKS:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

print('Job finished!')    

#######################################################
#######################################################
    