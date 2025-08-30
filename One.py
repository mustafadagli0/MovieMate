import pandas as pd
import csv




genre_input=input("Which genre do you like?")
rating_input=input("What should be the minimum score?")

with open("movies.csv",newline="" ,encoding="utf-8") as f:
    csv_dosyasi = csv.DictReader(f)
    for x in csv_dosyasi:
        if x["genre"]==genre_input and x["rating"]>=rating_input:
            print("You can watch the movie:",x["movie_name"]) 

feedback=input("Did you like the recommendation? (yes/no)")
if feedback.lower()=="yes":
   print(f"I'am so happy for this feedback.I will sort the all {genre_input} movies for you ")
   with open("movies.csv",newline="" ,encoding="utf-8") as f:
    csv_dosyasi = csv.DictReader(f)
    for x in csv_dosyasi:
        if x["genre"]==genre_input:
            print(x["movie_name"]) 


if feedback.lower()=="no":
   print(f"I am sorry for this feedback. I will show the other genre type movies for you.")
   with open("movies.csv",newline="" ,encoding="utf-8") as f:
    csv_dosyasi = csv.DictReader(f)
    for x in csv_dosyasi:
        if x["genre"]!=genre_input:
            print(x["movie_name"]) 
        

