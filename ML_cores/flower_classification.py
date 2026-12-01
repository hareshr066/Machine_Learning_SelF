# given measurements of a flower
#predict whether it is
# setosamversicolor ,virginica

# this scikit learn has some of the inbuild datasets , we
# can use that anywhere needed , and that is sklearn
from sklearn.datasets import load_iris
import pandas as pd

# Load the built-in Iris dataset
iris = load_iris()

# Separate input features and target labels
X = iris.data
y = iris.target

# Convert into a DataFrame for inspection
df = pd.DataFrame(X, columns=iris.feature_names)
df["target"] = y

print(df.head())
print("\nFlower classes:", iris.target_names)
print("Dataset shape:", X.shape)
#

#==============================================================================

#Split training and testing data
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
print(X_train.shape)
print(X_test.shape)

#=========================================================================

#Train the ML model
from sklearn.linear_model import LogisticRegression

# Create model
model = LogisticRegression(max_iter=200)

# Train using labelled data
model.fit(X_train, y_train)

print("Model trained successfully!")

#========================================================================================

#Make predictions
# Predict flower categories for unseen data
y_pred = model.predict(X_test)

print("Predicted:", y_pred)
print("Actual:   ", y_test)

# Evaluating the performance !

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)

# Detailed evaluation
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))


#===============================================================================
# this is the exp 2 that is using the KNN algorithm !

from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# Create KNN model
knn = KNeighborsClassifier(n_neighbors=3)

# Train KNN
knn.fit(X_train, y_train)

# Predict
knn_pred = knn.predict(X_test)

# Evaluate
knn_accuracy = accuracy_score(y_test, knn_pred)

print("Logistic Regression:", accuracy_score(y_test, y_pred))
print("KNN Accuracy:", knn_accuracy)

# Predict a new flower using KNN
new_flower = [[5.1, 3.5, 1.4, 0.2]]

prediction = knn.predict(new_flower)

print("Predicted flower:", iris.target_names[prediction[0]])

# ======================================================================================

# comparision of the KNN and logistic regression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# Train KNN model
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

# Predictions
knn_pred = knn.predict(X_test)

# Compare models
print("Logistic Regression:", accuracy_score(y_test, y_pred))
print("KNN:", accuracy_score(y_test, knn_pred))

# Predict a new flower
new_flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = knn.predict(new_flower)

print("Flower:", iris.target_names[prediction[0]])


