# Django REST API – Full CRUD Backend (School Project)

This project turns your original Django models into a **professional REST API**.

You get full **Create, Read, Update, Delete** operations for:

| App       | Model     | API Endpoint              |
|-----------|-----------|---------------------------|
| app_name  | Country   | `/api/countries/`         |
| app_name  | City      | `/api/cities/`            |
| app_name  | Subject1  | `/api/subjects/`          |
| app_name  | Marks     | `/api/marks/`             |
| ACCOUNT   | Finance   | `/api/finances/`          |
| LIBRARY   | Book      | `/api/books/`             |

---

## 1. What is a REST API? (Simple explanation)

REST = Representational State Transfer.

It is a way for programs (frontend, mobile app, Postman, another server)
to talk to your Django backend using simple HTTP methods:

| HTTP Method | Meaning   | Example URL              |
|-------------|-----------|--------------------------|
| GET         | Read      | `/api/countries/`        |
| POST        | Create    | `/api/countries/`        |
| GET         | Read one  | `/api/countries/1/`      |
| PUT / PATCH | Update    | `/api/countries/1/`      |
| DELETE      | Delete    | `/api/countries/1/`      |

Data is sent and received in **JSON** format (the universal language of APIs).

---

## 2. How to run this project (ZERO changes needed)

### Step A – Open terminal and go into the project folder

```bash
cd django_rest_crud_api
```

### Step B – Create a virtual environment (recommended)

```bash
python3 -m venv venv

# Linux / Mac
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### Step C – Install the required packages

```bash
pip install -r requirements.txt
```

### Step D – Create the database tables

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step E – Create a superuser (optional but useful)

```bash
python manage.py createsuperuser
```

### Step F – Start the server

```bash
python manage.py runserver
```

Open your browser:

- API root (beautiful browsable API):  http://127.0.0.1:8000/api/
- Admin panel:                         http://127.0.0.1:8000/admin/

---

## 3. Testing the APIs

### Using the Browsable API (easiest for students)

1. Go to http://127.0.0.1:8000/api/countries/
2. You will see a form at the bottom → fill it and click POST
3. Click on any record to see Retrieve / Update / Delete buttons

### Using curl (command line)

```bash
# List all countries
curl http://127.0.0.1:8000/api/countries/

# Create a country
curl -X POST http://127.0.0.1:8000/api/countries/ \
     -H "Content-Type: application/json" \
     -d '{"name": "India"}'

# Create a city (country must already exist, use its id)
curl -X POST http://127.0.0.1:8000/api/cities/ \
     -H "Content-Type: application/json" \
     -d '{"name": "Mumbai", "country": 1, "population": 20000000}'

# Update
curl -X PUT http://127.0.0.1:8000/api/countries/1/ \
     -H "Content-Type: application/json" \
     -d '{"name": "Bharat"}'

# Delete
curl -X DELETE http://127.0.0.1:8000/api/countries/1/
```

### Using Postman or Thunder Client (VS Code)

- Method: POST
- URL: http://127.0.0.1:8000/api/countries/
- Body → raw → JSON → `{"name": "India"}`

---

## 4. Project Structure (what each file does)

```
django_rest_crud_api/
├── manage.py                 # The command-line tool for Django
├── requirements.txt          # List of packages
├── README.md                 # This file
│
├── project_name/             # Project configuration
│   ├── settings.py           # All settings (apps, database, DRF config)
│   ├── urls.py               # Root URL routing
│   └── ...
│
├── app_name/                 # Your main school app
│   ├── models.py             # Database tables (Country, City, Subject1, Marks)
│   ├── serializers.py        # JSON ↔ Python conversion
│   ├── views.py              # Business logic (ViewSets = CRUD)
│   ├── urls.py               # Registers the ViewSets with a Router
│   └── admin.py              # Admin panel configuration
│
├── ACCOUNT/                  # Finance app
│   └── (same structure)
│
└── LIBRARY/                  # Books app
    └── (same structure)
```

---

## 5. Key concepts you just learned

1. **Model** → Database table
2. **Serializer** → Converts Model ↔ JSON
3. **ViewSet** → Gives you list / create / retrieve / update / destroy for free
4. **Router** → Automatically creates the correct URLs
5. **Browsable API** → Free web interface that Django REST Framework gives you

This is exactly how professional Django backends are written in 2024–2026.

Happy learning!
