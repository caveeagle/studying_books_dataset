
import random
import pandas as pd

from mimesis import Person
from mimesis.locales import Locale

#######################################################

n = 250

person = Person(Locale.EN)

borrower_ids = list(range(1, n + 1))

full_names = [
    f"{person.first_name()} {person.last_name()}"
    for _ in range(n)
]

# уникальные userNNNN
numbers = random.sample(range(1000, 10000), n)
library_ids = [f"user{num}" for num in numbers]

df = pd.DataFrame({
    "borrower_id": borrower_ids,
    "full_name": full_names,
    "library_id": library_ids,
})

assert df["library_id"].is_unique

if(0):
    
    df.to_csv("borrowers.csv", index=False)

#######################################################

print('\nJob finished!')    
    