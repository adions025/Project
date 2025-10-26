# API BASE

Microservices.

## Docker (Development)

This API runs inside a Docker container. To ensure proper operation, follow the steps below.

Before building the container, it is necessary to request an encryption token for the configuration file.  
From the root of the project, run the following command:

```bash
python crp.py -gk
```
This command will return a token that must be provided as the **sekenv** build argument, as shown below.

1. Build the container. The build process uses the Dockerfile located in the project root.

```bash
docker build --build-arg sekenv=QLnuxb84dkUpQz-vLDmZxMqVxlZiBH_G9vLVhyuyW-k= --no-cache --progress=plain --tag api .
```

- The `--tag` parameter assigns the name `api` to the image.  
- The version number (e.g., `1.0`) should be increased each time a new image is built to avoid overwriting existing ones.

2. Run the container using the previously built image:

```bash
docker run --detach -p 8080:8000 api
```

- The `--detach` flag runs the container in detached mode.  
- The `-p` flag maps the external port (8080) to the container’s internal port (8000).  
- The image name (`api`) identifies which image to use to start the container.

3. Verify that the container is running correctly:

```bash
docker container ls -a
```

4. To access the container shell, use the following command:

```bash
docker exec -t -i <containerId> /bin/bash
```

- `<containerId>` refers to the unique identifier automatically assigned by Docker.

## Unit Test

To run the unit tests, navigate to the folder containing the test scripts and execute:

```bash
python -m unittest test/*
```

This will run all test scripts inside the `test` module.

To run a specific test script, use:

```bash
python -m unittest test/<file.py>
```

## Use it!

This is a FastAPI application.  
In development mode, you can access the documentation at:

```
http://localhost:8000/docs#/
```

Container port in use: **8080**

## Author

- Adonis González Godoy - [E-mail](mailto:adions025@gmail.com)
