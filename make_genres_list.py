
import re
import json
import pandas as pd

#######################################################
#######################################################

books_subset_file = r"E:\_BigData\books_subset.txt"
  
print('Begin to work...')

#######################################################

total_subjects = []

with open(books_subset_file, "r", encoding="utf-8", errors="replace") as f_in:

    for line in f_in:

            start = 18
            end = line.find("W", start)

            json_start = line.find("{", end)
            json_str = line[json_start:]
            
            data = json.loads(json_str)
            
            subjects = data.get("subjects", [])
    
            total_subjects.extend(subjects)

df = pd.DataFrame({"subject": total_subjects})
df = df.value_counts().reset_index(name="count")

df = df[df["count"] > 3]  # delete rare genres

df = df.drop(columns=["count"])

df.to_csv("valid_genres.csv", index=False, header=False)

#######################################################

print('\nJob finished!')    
    