from flask import Flask, request, jsonify
from ml.categorizer import categorize_expense
from ml.predictor import predict_spending
from database import init_db, get_expenses, add_expense_record

app = Flask(__name__)
init_db()

@app.route("/api/expenses", methods=["GET"])
def list_expenses():
    return jsonify(get_expenses())

@app.route("/api/add_expense", methods=["POST"])
def add_expense():
    data = request.json
    if not data or "amount" not in data or "description" not in data:
        return jsonify({"error": "amount and description required"}), 400
    category = categorize_expense(data["description"])
    record = {"amount": float(data["amount"]), "description": data["description"], "category": category}
    add_expense_record(record)
    return jsonify({"message":"Expense added","category":category})

@app.route("/api/predict", methods=["GET"])
def predict():
    expenses = get_expenses()
    prediction = predict_spending(expenses)
    return jsonify({"next_month_prediction": prediction})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
