import pandas as pd
import joblib
from sklearn.metrics.pairwise import cosine_similarity
from fastapi import HTTPException
import os

class RecommendEngine():
    def __init__(self):
        try:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            self.df = pd.read_csv(os.path.join(base_dir, "data", "books_data.csv"))
            self.vector = joblib.load(os.path.join(base_dir, "artifacts", "vector.pkl"))
            self.vectorizer = joblib.load(os.path.join(base_dir, "artifacts", "vectorizer.pkl"))
        except Exception as e:
            print(f"Falied to load{e}")

    def recommend(self, book: str):
        query = book.lower()
        matches = self.df[self.df['title'].str.lower() == query]

        if matches.empty:
            return None ,"Sorry but we can't find your Book please give another book for recomendation" 
        
         # get the index value
        idx = matches.index[0]
        # get the similarity vector
        scores = cosine_similarity(self.vector.getrow(idx), self.vector).flatten()
        # convert it list and enumerate the scores
        scores = list(enumerate(scores))
        # sort the scores in descending order
        scores = sorted(scores, reverse=True, key=lambda x:x[1])
        # Give the top 14 books
        scores = scores[1:15]
        
        if len(scores) == 0:
            # return the final_output
            return None, "Sorry we can't recommend the book"
        

    # give the index value for iteration
        idx_value = []
    # using loop i and append to the blank list
        for i in scores:
            idx_value.append(i[0])

        top_books = self.df.iloc[idx_value]

        # give the data by rating which highly rated by the user 
        final_output = top_books.sort_values(by='rating', ascending=False).head(5)
        
        # return the final_output as a dict, with None for the error
        return final_output[['title', 'rating']].to_dict(orient='records'), None
        

# Testing purposes
if __name__ == "__main__":
    # 1. Initialize the class
    engine = RecommendEngine()
    
    # 2. Provide manual input to check the flow
    test_input = "The 48 Laws of Power" 
    print(f"Testing Flow for: {test_input}")
    
    # 3. Print the result
    print(engine.recommend(test_input))
