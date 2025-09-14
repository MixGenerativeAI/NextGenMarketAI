# 🧩NextGenMarketAI

## 🚀 Prerequisites

Make sure the following are installed on your system:

- Python **3.10.x**

---

## 🛠️ Installation Steps

Follow these steps to get the project running locally:

### Install Python 3.10

---

### Create & Activate Virtual Environment

Open your terminal or command prompt and run:

```aiignore
# Create virtual environment
python3.10 -m venv venv
````

```aiignore
# Activate virtual environment
# Windows:
venv\Scripts\activate
```

```aiignore
# macOS/Linux:
source venv/bin/activate
```

---

### Install Pre-requisites (Version 2.1.3)

Use the official installation method and then install the specific version:

```aiignore
pip install -r requirements.txt
```

### Navigate inside Directory and Install Dependencies


```aiignore
cd aibackend
poetry install
```

### Run Migrations

Before starting the development server, run the following command to apply database migrations:

```aiignore
cd NextGenMarketAI\aibackend\aibackend>
```
```aiignore
aerich upgrade
```
Populate the database.
```aiignore
poetry run populate_db
```

### Note

If you want to create new migrations after changing the models or created new models, run the following command:

```aiignore
cd NextGenMarketAI\aibackend\aibackend>
```
```aiignore
 aerich migrate --name <your_migration_message>
```
Apply migrations on database.
```aiignore
aerich upgrade
```

### To start a project run command
`Run project in aibackend/`
```aiignore
poetry run uvicorn aibackend.main:app --reload
```


## ✅ You're All Set!

You should now be able to access the application at `http://127.0.0.1:8000/` 🚀

---

### Run Test case
`Run test case in aibackend/`
```aiignore
poetry run pytest -s -vv
```

## 🤝 Contributing

Feel free to fork, clone, or contribute via pull requests!
