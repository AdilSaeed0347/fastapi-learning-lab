from fastapi import FastAPI
import json
def load_data():
  with open('data.json', 'r') as f:
    data = json.load(f)
  return data

new_patient = {
  'id': 4,
  'email': 'jane@example.com',
  'username': 'jane_dev',
  'full_name': 'Jane Smith',
  'is_active': True,
  'roles': ['user'],
  'created_at': '2026-01-04T09:00:00Z',
  'profile': {
    'age': 26,
    'phone': '+1-202-555-0104',
    'address': {
      'line1': '321 Oak Ave',
      'city': 'Los Angeles',
      'country': 'USA',
      'zip': '90210'
    }
  }
}
app = FastAPI()
@app.get('/')
def hello():
  return {'message': 'Patient Management System API'}

@app.get('/about')
def about():
  return {'message': 'Fully functional API to manage your patient records'}

@app.get('/view')
def view():
  data = load_data()
  return data

@app.get('/add')
def add():
    data = load_data()
    data["users"].append(new_patient)

    with open('data.json', 'w') as f:
        json.dump(data, f, indent=4)

    return {'message': 'New patient added successfully'}