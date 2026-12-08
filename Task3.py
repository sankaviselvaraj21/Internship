import re
import math
import random
from collections import Counter, defaultdict

# Amazon Product Review Dataset
reviews = [
    ("This product is amazing and excellent", "positive"),
    ("I love this product very much", "positive"),
    ("Very good quality and great performance", "positive"),
    ("Excellent value for money", "positive"),
    ("Fast delivery and wonderful product", "positive"),
    ("I am very happy with this purchase", "positive"),
    ("Works perfectly and looks beautiful", "positive"),
    ("Amazing quality, highly recommended", "positive"),
    ("Best product I have ever bought", "positive"),
    ("Good product and useful features", "positive"),
    ("Worst product ever", "negative"),
    ("Very bad quality and poor performance", "negative"),
    ("I hate this product", "negative"),
    ("Completely disappointed with this purchase", "negative"),
    ("Waste of money and time", "negative"),
    ("The product stopped working", "negative"),
    ("Terrible quality and slow delivery", "negative"),
    ("Not worth the price", "negative"),
    ("Very poor product, not recommended", "negative"),
    ("I am unhappy with this purchase", "negative")
]

# Clean review text
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    return text.split()

# Shuffle and split dataset
random.seed(42)
random.shuffle(reviews)

split = int(len(reviews) * 0.8)
train_data = reviews[:split]
test_data = reviews[split:]

# Train Naive Bayes model
word_counts = defaultdict(Counter)
class_counts = Counter()
vocabulary = set()

for text, label in train_data:
    words = clean_text(text)
    class_counts[label] += 1

    for word in words:
        word_counts[label][word] += 1
        vocabulary.add(word)

# Prediction function
def predict(text):
    words = clean_text(text)
    scores = {}

    for label in class_counts:
        total_words = sum(word_counts[label].values())
        total_classes = sum(class_counts.values())

        score = math.log(class_counts[label] / total_classes)

        for word in words:
            count = word_counts[label][word]
            probability = (count + 1) / (
                total_words + len(vocabulary)
            )
            score += math.log(probability)

        scores[label] = score

    return max(scores, key=scores.get)

# Evaluate model
correct = 0
results = []

for text, actual in test_data:
    predicted = predict(text)
    results.append((actual, predicted))

    if actual == predicted:
        correct += 1

accuracy = correct / len(test_data) * 100

# Calculate F1 score
tp = sum(1 for a, p in results if a == "positive" and p == "positive")
fp = sum(1 for a, p in results if a == "negative" and p == "positive")
fn = sum(1 for a, p in results if a == "positive" and p == "negative")

precision = tp / (tp + fp) if tp + fp else 0
recall = tp / (tp + fn) if tp + fn else 0

f1 = (
    2 * precision * recall / (precision + recall)
    if precision + recall else 0
)

# Display results
print("\n================================")
print(" AMAZON SENTIMENT ANALYSIS")
print("================================")

print("\nTraining samples:", len(train_data))
print("Testing samples:", len(test_data))

print("\nModel Evaluation")
print("-------------------------------")
print(f"Accuracy : {accuracy:.2f}%")
print(f"Precision: {precision:.2f}")
print(f"Recall   : {recall:.2f}")
print(f"F1 Score : {f1:.2f}")

# Test new reviews
print("\nNew Review Predictions")
print("-------------------------------")

new_reviews = [
    "This product is excellent and amazing",
    "Very bad quality and waste of money",
    "I love this product",
    "I am disappointed with this product"
]

for review in new_reviews:
    result = predict(review)
    print("\nReview:", review)
    print("Sentiment:", result.upper())

print("\n================================")
print(" PROJECT COMPLETED SUCCESSFULLY")
print("================================")