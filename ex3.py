from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score
import numpy as np
import pandas as pd
from collections import Counter

def print_table(headers, rows):
    col_widths = []
    for i in range(len(headers)):
        max_len = len(str(headers[i]))
        for row in rows:
            max_len = max(max_len, len(str(row[i])))
        col_widths.append(max_len + 2)

    # Print header
    for i in range(len(headers)):
        print(str(headers[i]).ljust(col_widths[i]), end="")
    print()

    # Print separator
    for width in col_widths:
        print("-" * width, end="")
    print()

    # Print rows
    for row in rows:
        for i in range(len(row)):
            print(str(row[i]).ljust(col_widths[i]), end="")
        print()
def euclidean(a, b):
    return np.sqrt(np.sum((a - b) ** 2))

def manhattan(a, b):
    return np.sum(np.abs(a - b))

def chebyshev(a, b):
    return np.max(np.abs(a - b))

def select_distance(choice):
    if choice == 1:
        return euclidean
    elif choice == 2:
        return manhattan
    else:
        return chebyshev

def knn(train_X, train_y, test_point, k, dist_func, weighted):
    distances = []

    for i in range(len(train_X)):
        d = dist_func(train_X[i], test_point)
        distances.append((i, d, train_y[i]))

    all_distances = distances.copy()
    distances.sort(key=lambda x: x[1])
    neighbors = distances[:k]

    if not weighted:
        labels = [label for _, _, label in neighbors]
        result = Counter(labels).most_common(1)[0][0]
    else:
        votes = {}
        for _, dist, label in neighbors:
            weight = 1 / (dist**2) if dist != 0 else 1000
            votes[label] = votes.get(label, 0) + weight
        result = max(votes, key=votes.get)

    return result, all_distances, neighbors

def manual_mode():

    rows = int(input("no: of rows: "))
    cols = int(input("Number of attributes: "))

    f_names = [input(f"attribute{i+1} name: ").strip() for i in range(cols)]
    c_name = input("Class name: ").strip()

    data = []
    for i in range(rows):
        r = [float(input(f"Row {i+1} - {f_names[j]}: ")) for j in range(cols)]
        r.append(input(f"Row {i+1} - {c_name}: "))
        data.append(r)

    df = pd.DataFrame(data, columns=f_names + [c_name])

    print("\nEnter New Data Point to Classify ")
    new_point = np.array([float(input(f"Value for {name}: ")) for name in f_names])

    X_train = df[f_names].values
    y_train = df[c_name].values


    k = int(input("Enter k value: "))
    if k > len(X_train):
        k = len(X_train)

    while True:
        print("\n1. Euclidean  2. Manhattan  3. Chebyshev  -1 Exit")
        dist_choice = int(input("Enter distance choice: "))
        if dist_choice == -1:
            break
        dist_func = select_distance(dist_choice)

        for weighted in [False, True]:
            print(f"\n{'Weighted' if weighted else 'Unweighted'} Voting")
            pred, all_distances, neighbors = knn(
                X_train, y_train, new_point, k, dist_func, weighted
            )

            # Display all distances
            headers = ["S.No"] + f_names + ["Class", "Distance"]
            table = []
            for idx, dist, label in all_distances:
                row = [idx+1] + [f"{val:.4f}" for val in X_train[idx]] + [label, f"{dist:.4f}"]
                table.append(row)
            print("\nALL DISTANCES")
            print_table(headers, table)

            # Display neighbors
            n_headers = ["Rank", "S.No"] + f_names + ["Class", "Distance"]
            n_table = []
            pred_weights = []
            for rank, (idx, dist, label) in enumerate(neighbors, 1):
                row = [rank, idx+1] + [f"{val:.4f}" for val in X_train[idx]] + [label, f"{dist:.4f}"]
                # For weighted voting, calculate and show weight for predicted class neighbors
                if weighted and label == pred:
                    weight = 1 / (dist**2) if dist != 0 else 1000
                    row.append(f"{weight:.4f}")
                    pred_weights.append(weight)
                elif weighted:
                    row.append("")
                n_table.append(row)
            if weighted:
                n_headers.append("Weight (pred class)")
            print("\nKNN")
            print_table(n_headers, n_table)

            print("\nFINAL PREDICTED CLASS:", pred)
            if weighted:
                # Show sum and breakdown of weights for predicted class
                print("Weights for predicted class neighbors:")
                for w in pred_weights:
                    print(f"  {w:.4f}")
                print(f"Final weight for predicted class '{pred}': {sum(pred_weights):.4f}")

def csv_mode():
    path = input("CSV path: ").strip()
    try:
        df = pd.read_csv(path)
    except Exception as e:
        print("Error reading CSV:", e)
        return
    print("\nAvailable Columns:", list(df.columns))
    feature_cols = [c.strip() for c in input("Feature columns (comma separated): ").split(",")]
    class_col = input("Class column: ").strip()
    X = df[feature_cols].values
    y = df[class_col].values
    train_percent = float(input("Train percentage: "))
    test_size = 1 - (train_percent / 100)
    x_train, x_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42
    )
    k = int(0.1 * len(x_train))
    if k == 0:
        k = 1
    if k % 2 == 0:
        k += 1
    print("Total rows:", len(df))
    print("No:of records trained:", len(x_train))
    print("No:of records tested:", len(x_test))
    print("k value       :", k)

    while True:
        print("\n1. Euclidean  2. Manhattan  3. Chebyshev")
        dist_choice = int(input("Enter distance : "))
        if dist_choice == -1:
            break
        dist_func = select_distance(dist_choice)

        for weighted in [False, True]:
            print(f"\n{'Weighted' if weighted else 'Unweighted'} Voting ")
            y_pred = []
            for i in range(len(x_test)):
                pred, _, _ = knn(x_train, y_train, x_test[i], k, dist_func, weighted)
                y_pred.append(pred)
            print("\nEVALUATION METRICS")
            print(f"Accuracy : {accuracy_score(y_test, y_pred):.4f}")
            print(f"Precision: {precision_score(y_test, y_pred, average='weighted', zero_division=0):.4f}")
            print(f"Recall   : {recall_score(y_test, y_pred, average='weighted', zero_division=0):.4f}")
            print(f"F1 Score : {f1_score(y_test, y_pred, average='weighted', zero_division=0):.4f}")
            print("\nConfusion Matrix:")
            print(confusion_matrix(y_test, y_pred))

def main():
    print("\nKNN")
    print("1. Manual Input")
    print("2. CSV File Input")

    choice = int(input("Enter choice: "))

    if choice == 1:
        manual_mode()
    elif choice == 2:
        csv_mode()
    else:
        print("Invalid choice")
if __name__ == "__main__":
    main()