import csv
import json
import os
import random
import math

# =====================================
# HOUSE PRICE PREDICTION SYSTEM
# =====================================

FILE_NAME = "house_data.csv"
MODEL_FILE = "house_model.json"

# Step 1: Create sample housing dataset
def create_dataset():
    data = [
        [800, 2, 1, 5, 35],
        [1000, 2, 2, 3, 45],
        [1200, 3, 2, 4, 55],
        [1500, 3, 2, 2, 75],
        [1800, 4, 3, 5, 90],
        [2000, 4, 3, 3, 100],
        [900, 2, 1, 8, 30],
        [1100, 3, 2, 6, 43],
        [1300, 3, 2, 3, 60],
        [1600, 3, 3, 4, 78],
        [1900, 4, 3, 2, 95],
        [2200, 5, 3, 1, 115],
        [750, 1, 1, 10, 25],
        [950, 2, 1, 7, 34],
        [1250, 3, 2, 5, 52],
        [1450, 3, 2, 3, 68],
        [1700, 4, 3, 6, 82],
        [2100, 4, 3, 2, 108],
        [850, 2, 1, 4, 38],
        [1150, 3, 2, 2, 53],
        [1400, 3, 2, 8, 62],
        [1550, 4, 2, 5, 70],
        [1850, 4, 3, 4, 92],
        [2300, 5, 4, 2, 125],
        [1050, 2, 2, 9, 39]
    ]

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Area", "Bedrooms", "Bathrooms",
            "Age", "Price"
        ])
        writer.writerows(data)

    print("Housing dataset created successfully!")


# Step 2: Load dataset
def load_data():
    houses = []

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                values = [
                    float(row["Area"]),
                    float(row["Bedrooms"]),
                    float(row["Bathrooms"]),
                    float(row["Age"]),
                    float(row["Price"])
                ]
                houses.append(values)
            except (ValueError, KeyError):
                continue

    return houses


# Step 3: Standardize features
def standardize(values):
    means = []
    scales = []

    for column in zip(*values):
        mean = sum(column) / len(column)
        variance = sum((x - mean) ** 2 for x in column) / len(column)
        scale = math.sqrt(variance) or 1

        means.append(mean)
        scales.append(scale)

    return means, scales


def transform(values, means, scales):
    return [
        [(x - means[i]) / scales[i]
         for i, x in enumerate(row)]
        for row in values
    ]


# Step 4: Train Linear Regression model
def train_model(X, y):
    x_means, x_scales = standardize(X)

    y_mean = sum(y) / len(y)
    y_scale = math.sqrt(
        sum((v - y_mean) ** 2 for v in y) / len(y)
    ) or 1

    X_scaled = transform(X, x_means, x_scales)
    y_scaled = [(v - y_mean) / y_scale for v in y]

    weights = [0.0] * len(x_means)
    bias = 0.0

    learning_rate = 0.03
    epochs = 12000
    n = len(X_scaled)

    for epoch in range(epochs):
        gradients = [0.0] * len(weights)
        bias_gradient = 0.0

        for row, actual in zip(X_scaled, y_scaled):
            predicted = bias + sum(
                w * x for w, x in zip(weights, row)
            )

            error = predicted - actual
            bias_gradient += error

            for i in range(len(weights)):
                gradients[i] += error * row[i]

        bias -= learning_rate * bias_gradient / n

        for i in range(len(weights)):
            weights[i] -= learning_rate * gradients[i] / n

    return {
        "weights": weights,
        "bias": bias,
        "x_means": x_means,
        "x_scales": x_scales,
        "y_mean": y_mean,
        "y_scale": y_scale
    }


# Step 5: Predict house price
def predict(features, model):
    scaled = [
        (features[i] - model["x_means"][i])
        / model["x_scales"][i]
        for i in range(len(features))
    ]

    result = model["bias"] + sum(
        w * x for w, x in zip(model["weights"], scaled)
    )

    return result * model["y_scale"] + model["y_mean"]


# Step 6: Evaluate model
def evaluate(test_data, model):
    actual_values = []
    predicted_values = []

    for row in test_data:
        actual = row[4]
        predicted = predict(row[:4], model)

        actual_values.append(actual)
        predicted_values.append(predicted)

    mae = sum(
        abs(a - p)
        for a, p in zip(actual_values, predicted_values)
    ) / len(actual_values)

    mean_actual = sum(actual_values) / len(actual_values)

    total_error = sum(
        (a - p) ** 2
        for a, p in zip(actual_values, predicted_values)
    )

    total_variation = sum(
        (a - mean_actual) ** 2
        for a in actual_values
    )

    r2 = 1 - total_error / total_variation if total_variation else 0

    print("\nMODEL EVALUATION")
    print("-------------------------")
    print(f"Mean Absolute Error: {mae:.2f} Lakhs")
    print(f"R2 Score: {r2:.2f}")


# Step 7: Main program
def main():
    print("\n==============================")
    print(" HOUSE PRICE PREDICTION SYSTEM")
    print("==============================")

    if not os.path.exists(FILE_NAME):
        create_dataset()

    houses = load_data()

    if len(houses) < 5:
        print("Not enough valid housing records.")
        return

    print("\nTotal houses:", len(houses))

    # Shuffle and split training/testing data
    random.seed(42)
    random.shuffle(houses)

    split = int(len(houses) * 0.8)

    train_data = houses[:split]
    test_data = houses[split:]

    X = [row[:4] for row in train_data]
    y = [row[4] for row in train_data]

    print("Training records:", len(train_data))
    print("Testing records:", len(test_data))

    # Train model
    model = train_model(X, y)

    # Evaluate model
    evaluate(test_data, model)

    # Save trained model
    with open(MODEL_FILE, "w") as file:
        json.dump(model, file, indent=4)

    print("\nModel saved successfully!")

    # Load saved model
    with open(MODEL_FILE, "r") as file:
        loaded_model = json.load(file)

    # User prediction
    print("\nENTER HOUSE DETAILS")
    print("-------------------------")

    try:
        area = float(input("Enter area (sq.ft): "))
        bedrooms = float(input("Enter number of bedrooms: "))
        bathrooms = float(input("Enter number of bathrooms: "))
        age = float(input("Enter house age (years): "))

        if area <= 0 or bedrooms < 0 or bathrooms < 0 or age < 0:
            print("Please enter valid positive values.")
            return

        features = [area, bedrooms, bathrooms, age]

        price = predict(features, loaded_model)

        print("\n==============================")
        print(" PREDICTED HOUSE PRICE")
        print("==============================")
        print(f"Estimated Price: Rs. {price:.2f} Lakhs")
        print("==============================")

    except ValueError:
        print("Please enter valid numbers.")


if __name__ == "__main__":
    main()