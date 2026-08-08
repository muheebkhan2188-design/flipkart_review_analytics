import pandas as pd
from textblob import TextBlob

print("Loading data...")
df = pd.read_csv('flipkart_reviews.csv', encoding='latin-1')
print("Data loaded successfully!")

keywords = ['Perfume', 'Face Wash', 'Cream', 'Beardo', 'Grooming', 'Tan']
pattern = '|'.join(keywords)
df_filtered = df[df['Product_name'].str.contains(pattern, case=False, na=False)].copy()
print(f"Filtered down to {len(df_filtered)} relevant products.")

df_filtered['Price'] = df_filtered['Price'].astype(str)
df_filtered['Price'] = df_filtered['Price'].str.replace(r'[^\d]', '', regex=True)
df_filtered['Price'] = pd.to_numeric(df_filtered['Price'], errors='coerce')

df_filtered = df_filtered.dropna(subset=['Price'])
print(f"Rows remaining after robust price cleaning: {len(df_filtered)}")

def analyze_sentiment(review_text):
    if pd.isna(review_text):
        return 'Neutral'
    score = TextBlob(str(review_text)).sentiment.polarity
    if score > 0.1:
        return 'Positive'
    elif score < -0.1:
        return 'Negative'
    else:
        return 'Neutral'

print("Running NLP Sentiment Analysis on reviews...")
df_filtered['Sentiment'] = df_filtered['Review'].apply(analyze_sentiment)

df_filtered.to_csv('clean_grooming_market_data.csv', index=False)
print("Data cleaning and ML complete. File successfully saved with data!")