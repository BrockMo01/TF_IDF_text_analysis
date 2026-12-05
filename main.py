import csv
from nltk import word_tokenize
import re
import math


FILE_NAME = "Tweets.csv"                                                        #const for dataset file
TEXT_COL = 10                                                                   #index for the tweet text column
corpus = []                                                                     #each tweet as a string 
corpusSet = set()                                                               #set of each word in the tweets
dataBase = []                                                                   #list of the imported data so it can be appended to and written back to the same file

def clean_text(text):                                                           #helper function to clean each tweet
    text = text.lower()
    text = re.sub(r'https?://\S+|www\.\S+', '', text) # Remove URLs
    text = re.sub(r'<.*?>', '', text)                  # Remove HTML tags
    text = re.sub(r'\d+', '', text)                   # Remove numbers
    text = re.sub(r'[^\w\s]', '', text)               # Remove punctuation
    text = re.sub(r'\s+', ' ', text).strip()          # Fix whitespace
    return text

def appendDB(index, bestWord):
    dataBase[index+1].append(bestWord)                                          #appends the given row starting after the header (hence the index+1) with the best TF-IDF score

def calc_idf():                                                                 #creates a dictionary of every term and their IDF for lookup later
    nDocs = len(corpus)
    nDict = {}
    idfDict = dict.fromkeys(corpusSet, 0)
    nDict = dict.fromkeys(corpusSet, 0)
    
    
    for tweet in corpus:
        for word in set(tweet):
            nDict[word] += 1
    
    for term in corpusSet:
        idf = math.log(nDocs/nDict[term], 10)
        idfDict[term] = idf
        
    return idfDict
            
    
    
        
def calc_tf_idf():                                                              
   for i, tweet in enumerate(corpus):                                           #calculates TF for each word in the tweet
       bestWord, bestScore = "", -1.0
       countDict = dict.fromkeys(tweet, 0)
       tfDict = dict.fromkeys(set(tweet), 0)
       for word in tweet:
           countDict[word] += 1
           
       for word in countDict:                                                   #calculates TF-IDF for each word in the tweet
           tfDict[word] = countDict[word]/len(tweet)
           tfidf = tfDict[word]*idfDict[word]
           if tfidf > bestScore:                                                #checks and holds the word with the highest TF-IDF then appends it the database for that tweet
               bestWord, bestScore = word, tfidf
       appendDB(i, bestWord)
    
   
       


    

with open(FILE_NAME, "r") as csv_file:                                          #opens the CSV file and saves it as a list to memory
    csv_reader = csv.reader(csv_file)
    dataBase = list(csv_reader)
    
    for row in dataBase:                                                        #clean each row but only accessing the column containg the tweet text, then tokenizing each word
        tweet = clean_text(row[TEXT_COL])
        tweet = word_tokenize(tweet)
        
        corpusSet = corpusSet.union(tweet)
        
        
        corpus.append(tweet)

corpus.pop(0)                                                                   #removes the header row from the corpus so we dont use it for our calculations

idfDict = calc_idf()
print("IDF calculated")
calc_tf_idf()
print("TF-IDF calculated")
dataBase[0].append("Popluar Theme (Calculates using TF-IDF)")                   #adding header for new column
print("Database appended")

with open(FILE_NAME, "w") as csv_file:                                          #opens CSV file and writes the appended database to it
    csv_writer = csv.writer(csv_file)
    csv_writer.writerows(dataBase)
    
print("file written")
