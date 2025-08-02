import requests
import json

BASE_URL = "http://localhost:8080/api/loan-applications"

def test_create_loan_application():
    print("\n--- Testing Create Loan Application ---")
    payload = {
        "applicantName": "John Doe",
        "loanAmount": 10000.0,
        "status": "PENDING"
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.post(BASE_URL, data=json.dumps(payload), headers=headers)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    assert response.status_code == 200
    assert response.json()['applicantName'] == "John Doe"
    assert response.json()['status'] == "PENDING"
    print("Create Loan Application Test: PASS")
    return response.json()['id']

def test_get_loan_application(loan_id):
    print("\n--- Testing Get Loan Application ---")
    response = requests.get(f"{BASE_URL}/{loan_id}")
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    assert response.status_code == 200
    assert response.json()['id'] == loan_id
    print("Get Loan Application Test: PASS")

def test_update_loan_application(loan_id):
    print("\n--- Testing Update Loan Application ---")
    payload = {
        "applicantName": "John Doe Updated",
        "loanAmount": 12000.0,
        "status": "APPROVED"
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.put(f"{BASE_URL}/{loan_id}", data=json.dumps(payload), headers=headers)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    assert response.status_code == 200
    assert response.json()['applicantName'] == "John Doe Updated"
    assert response.json()['status'] == "APPROVED"
    print("Update Loan Application Test: PASS")

def test_delete_loan_application(loan_id):
    print("\n--- Testing Delete Loan Application ---")
    response = requests.delete(f"{BASE_URL}/{loan_id}")
    
    print(f"Status Code: {response.status_code}")
    assert response.status_code == 204
    print("Delete Loan Application Test: PASS")

    response = requests.get(f"{BASE_URL}/{loan_id}")
    assert response.status_code == 404
    print("Verify Delete Loan Application Test: PASS")

if __name__ == "__main__":
    # Ensure the Spring Boot application is running before executing tests
    print("Starting API tests...")
    
    loan_id = test_create_loan_application()
    if loan_id:
        test_get_loan_application(loan_id)
        test_update_loan_application(loan_id)
        test_delete_loan_application(loan_id)
    
    print("All API tests completed.")