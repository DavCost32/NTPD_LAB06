import numpy as np
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


iris = load_iris()

# Podział danych: 80% trening, 20% test
X_train, X_test, y_train, y_test = train_test_split(
    iris.data,
    iris.target,
    test_size=0.2,
    random_state=42,
    stratify=iris.target
)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)


def train_and_predict():
    """
    Funkcja trenuje model i zwraca predykcje oraz prawdziwe wartości testowe.
    Jest używana w testach jednostkowych.
    """
    predictions = model.predict(X_test)
    return predictions, y_test


def get_accuracy():
    """
    Funkcja zwraca dokładność modelu.
    """
    predictions, true_values = train_and_predict()
    return accuracy_score(true_values, predictions)


def predict_single(features):
    """
    Funkcja zwraca predykcję dla pojedynczych danych wejściowych.
    """
    if not isinstance(features, list) or len(features) != 4:
        raise ValueError("features musi być listą 4 liczb")

    data = np.array(features).reshape(1, -1)
    prediction = int(model.predict(data)[0])
    predicted_class = iris.target_names[prediction]

    return prediction, str(predicted_class)