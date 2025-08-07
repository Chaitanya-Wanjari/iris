🌸 Iris Flower Classifier API using FastAPI
This project demonstrates how to **train a machine learning model on the Iris dataset** and **deploy it as a REST API using FastAPI**. The API accepts flower measurements and returns the predicted species.

🚀 Features
- Trains a `RandomForestClassifier` on the Iris dataset
- Serves predictions via a FastAPI-based REST API
- Input validation using Pydantic
- Interactive API documentation with Swagger UI

📁 Project Structure
iris-api-project/
├── iris.csv # Dataset (move your iris.csv here)
├── train_model.ipynb # Jupyter notebook for training and saving the model
├── iris_model.pkl # Saved ML model (pickle)
├── main.py # FastAPI application
├── requirements.txt # Project dependencies
└── README.md # You're here!

 🧠 Model Used
Algorithm: Random Forest Classifier
Dataset: Iris dataset (150 samples, 3 classes)
Features: 
  - Sepal length
  - Sepal width
  - Petal length
  - Petal width

📦 Installation & Setup

1. Clone the repository
```bash
git clone https://github.com/your-username/iris-api-project.git
cd iris-api-project

Crete a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt

🛠️ Train the Model
Open train_model.ipynb in Jupyter Notebook and run the cells to:
1)Load the dataset
2)Train the RandomForest model
3)Save the model as iris_model.pkl

⚙️ Run the FastAPI App
uvicorn main:app --reload
Then open your browser and visit:
Swagger UI: http://127.0.0.1:8000/docs
ReDoc: http://127.0.0.1:8000/redoc

🧪 Example API Request
Endpoint: POST /predict
Input:
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
Response:
{
  "predicted_species": "setosa"
}

📚 Learnings
1)Training and saving ML models with scikit-learn
2)Creating APIs with FastAPI
3)Input validation with Pydantic
4)Testing endpoints using Swagger UI

🧩 Technologies Used
Python
FastAPI
scikit-learn
Pandas
Uvicorn
Jupyter Notebook
Pydantic





