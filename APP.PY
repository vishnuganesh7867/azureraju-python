from flask import Flask, request, jsonify
from employees import employees

app = Flask(__name__)

@app.route("/")
def home():
    return "Employee API Running Successfully"

# Get all employees
@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees)

# Get employee by ID
@app.route("/employees/<int:id>", methods=["GET"])
def get_employee(id):
    for emp in employees:
        if emp["id"] == id:
            return jsonify(emp)
    return jsonify({"message": "Employee not found"}), 404

# Add employee
@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.json
    employees.append(data)
    return jsonify({
        "message": "Employee added successfully",
        "employee": data
    }), 201

# Delete employee
@app.route("/employees/<int:id>", methods=["DELETE"])
def delete_employee(id):
    for emp in employees:
        if emp["id"] == id:
            employees.remove(emp)
            return jsonify({"message": "Employee deleted"})
    return jsonify({"message": "Employee not found"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)