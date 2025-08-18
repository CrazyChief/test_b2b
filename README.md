# Test B2B API

## Requirements:
* docker
* docker-compose
* git

## Local Environment
To have the full setup, clone repository and run the setup first:

```
# This can be done in the separate folder, not inside the folder with backend code
$ git clone git@github.com:CrazyChief/test_b2b.git
$ cd test_b2b
```

### 1. Build
Run `make build`


### 2. Run the application
Run the backend:

```
make up
```

Navigate to `http://localhost:8080/swagger/`

### 3. Generate superuser admin

Run `make admin`

Navigate to `http://localhost:8080/admin/`

## Other development tools

`make test wallets` # Run wallets tests

`make validate` # Run validation and format tools

`make logs` or `make logs django` # Run logs for all or only for a specific docker container

`make bash` # Run bash inside docker django container

`make shell` # Run shell inside docker django container

## Extras

### Docker
For multi-stage builds see the next links:
* https://docs.docker.com/get-started/docker-concepts/building-images/multi-stage-builds/
* https://docs.docker.com/build/building/multi-stage/
* https://labs.iximiuz.com/tutorials/docker-multi-stage-builds
