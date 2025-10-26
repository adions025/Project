# Project Overview

This project consists of two main services managed via **Docker Compose**:

- **API Service** (FastAPI application)
- **MongoDB Service** (database)

Both services can be run either independently or together using Docker Compose.

---

## Structure (summary)

```
project/
│
├── api/
│   ├── Dockerfile
│   └── src/
│       └── configuration/
│
├── mongo/
│   ├── Dockerfile
│   └── backups/
│
└── docker-compose.yml
```

---

## Running the Project

### Option 1: Run Both Services with Docker Compose

The easiest way to start both the API and MongoDB is to run the following command from the project root:

```bash
docker compose up --build -d
```

This will:

- Build and start both containers.
- Create a shared network (`backend-net`).
- Create a persistent volume for MongoDB (`project_mongo_data`).
- Link the API and MongoDB automatically.

Once running:

- The **API** will be available on: `http://localhost:8080`
- The **MongoDB** instance will be available on: `mongodb://localhost:27017`

---

### Option 2: Run Services Independently

You can also build and run each service separately. Just check Readme file (api and mongo)

#### API independently

If you run the API separately in **development mode**, update the configuration file in:

```
api/src/configuration/configuration.json
```

Set the variable to connect to your local MongoDB:

```
"ServerHost": "localhost"
```
Inside it, also you can modify security parameters such as token encryption and expiration. (Just check it)

---

## FastAPI Documentation

When the API container is running, you can access the FastAPI documentation through:

- **Swagger UI:** [http://localhost:8080/docs](http://localhost:8080/docs)
- **ReDoc:** [http://localhost:8080/redoc](http://localhost:8080/redoc)

The API runs internally on port **8000** (inside the container), which is mapped to port **8080** on your local machine.

---

## Author

- Adonis González Godoy - [E-mail](mailto:adions025@gmail.com)
