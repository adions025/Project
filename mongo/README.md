# MongoDB Container Setup

This project provides a simple setup to run a **MongoDB** instance inside a **Docker** container, using a custom image
and a persistent volume for data storage.

---

## Instructions

### Build the custom image

```bash
docker build -t custom-mongo -f Dockerfile .
```

### Create a data volume

```bash
docker volume create project_mongo_data
```

### Run the MongoDB container

```bash
docker run -d --name mongo -p 27017:27017 -v project_mongo_data:/data/db custom-mongo
```

> **Note:**
> - The `project_mongo_data` volume stores MongoDB data persistently.

---

## Accessing the database

You can connect to the MongoDB instance from any compatible client using:

```
mongodb://localhost:27017
```

# Author

- Adonis González Godoy - [E-mail](adions025@gmail.com)