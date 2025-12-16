
## Introduction

In this project, I compose a NoSQL database of library books using external Big Data sources. The Open Library database is used as the data source.

## Aims

In this project, I create a small NoSQL database using external data sources with 
sizes of tens and hundreds of gigabytes.  
The data source is the Open Library dataset (https://openlibrary.org/developers/dumps).  
The data itself is not included in the repository due to its large size.

The final goal is to create a database of approximately 1,000 records in JSON format for MongoDB. 

For this database, records with the highest number of user ratings are selected (regardless of whether the ratings are positive or negative).

In addition, the database includes fake data about borrowers who have read these books.

## Workflow

1. Evaluation of the size and structure of the downloaded datasets.  
   (script used: `count_lines.py`)

2. The ratings file is relatively small (about half a million records).  
   Ratings are grouped by `book_id` and converted to CSV format.  
   (`rating_to_csv.py`)

3. A list of 1,000 books with the highest number of user ratings is created.  
   (`top_1000_books.py`)

4. Based on this list, a subset is created from the original books dataset that contains only the required books.  
   This makes further work manageable, since the original dataset is very large.  
   (`make_books_subset.py`)

5. A subset of authors is also created, containing only the authors related to the selected books.  
   (`make_authors_subset.py`)

6. During book processing, it was identified that the genre list contains many rare genres that appear only once in the original dataset.  
   In addition, a single book may contain dozens of genres.  
   The list is cleaned by keeping only the most common genres.  
   The script produces the file `valid_genres.csv`.  
   (`make_genres_list.py`)

7. To complete the task, a list of fake borrowers is required.  
   Using the Python library **mimesis**, a list of users is generated and distributed among books using a geometric distribution.  
   Output file: `borrowers.csv`  
   (`gen_fake_users.py`)

8. Finally, the complete database is created by merging all data produced in the previous steps.  
   This is done using the script `compose_final_database.py`.  
   The final database is stored in the file `library_data.json` and is suitable for import into MongoDB in the one-line-per-document JSON format.

### Example of DB record
`
{
  "book_id": "OL16817509W",
  "book_title": "Me Before You",
  "authors": [
    {
      "author_name": "Jojo Moyes",
      "birth_year": 1969
    },
    {
      "author_name": "Various",
      "birth_year": null
    }
  ],
  "genres": [
    "Young women",
    "FICTION / Contemporary Women",
    "Fiction",
    "Fiction, women",
    "Fiction, romance, contemporary",
    "Young women, fiction",
    "People with disabilities, fiction",
    "Contemporary Women",
    "Entrepreneurship",
    "Contemporary",
    "Emotions",
    "Romance",
    "People with disabilities",
    "Love stories",
    "Large type books",
    "New York Times bestseller",
    "New York Times reviewed",
    "Interpersonal relations",
    "Man-woman relationships",
    "Romance fiction",
    "Life change events",
    "Success",
    "Relaciones hombre-mujer",
    "Ficcion",
    "Specimens",
    "Exito",
    "English language",
    "Spanish language materials",
    "Translations",
    "Novela"
  ],
  "borrowers": [
    {
      "borrower_id": 170,
      "library_id": "user4881",
      "borrower_name": "Royal Boone"
    },
    {
      "borrower_id": 130,
      "library_id": "user5313",
      "borrower_name": "Irwin Huff"
    }
  ],
  "ratings": [
    5, 4, 4, 5, 5, 5, 5, 2, 3, 5,
    4, 1, 4, 5, 5, 1, 3, 3, 5, 5,
    4, 3, 5, 2, 4, 4, 5, 1, 5, 1,
    4, 4, 5, 5, 4, 5, 4, 5, 5, 5,
    5, 3, 5, 5, 5, 2, 5, 4, 4, 4,
    5, 5, 5, 2, 1, 4, 4, 4, 5, 5,
    5, 5
  ]
}
`
