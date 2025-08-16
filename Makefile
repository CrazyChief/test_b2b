build:
	@docker compose -f local.yml build

up:
	@docker compose -f local.yml up -d
	@docker images -q -f dangling=true | xargs docker rmi -f

up-build:
	@docker compose -f local.yml up -d --build
	@docker images -q -f dangling=true | xargs docker rmi -f

up-db:
	@docker compose -f local.yml up -d postgres redis
	@docker images -q -f dangling=true | xargs docker rmi -f

down:
	@docker compose -f local.yml down

restart: down up

shell:
	@docker compose -f local.yml exec django python manage.py shell

# If the first argument is "test"...
ifeq (test,$(firstword $(MAKECMDGOALS)))
  # use the rest as arguments for "test"
  RUN_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
  # ...and turn them into do-nothing targets
  $(eval $(RUN_ARGS):;@:)
endif
test:
	@docker compose -f local.yml run -e PYTHONDONTWRITEBYTECODE=1 --rm django python3 manage.py test $(RUN_ARGS) --settings=config.settings.test

ifeq (test-without-docker,$(firstword $(MAKECMDGOALS)))
  RUN_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
  $(eval $(RUN_ARGS):;@:)
endif
test-without-docker:
	@DJANGO_READ_DOT_ENV_FILE=1 python3 manage.py test $(RUN_ARGS) --settings=config.settings.test

ps:
	@docker compose -f local.yml ps

sh:
	@docker compose -f local.yml exec django sh

bash:
	@docker compose -f local.yml exec django bash

validate:
	@docker compose -f local.yml run -e PRE_COMMIT_HOME=/tmp --rm django pre-commit run --all-files -c .pre-commit-config.yaml

validate-without-docker:
	@DJANGO_READ_DOT_ENV_FILE=1 pre-commit run --all-files -c .pre-commit-config.yaml

# If the first argument is "logs"...
ifeq (logs,$(firstword $(MAKECMDGOALS)))
  # use the rest as arguments for "logs"
  RUN_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
  # ...and turn them into do-nothing targets
  $(eval $(RUN_ARGS):;@:)
endif
logs:
	@docker compose -f local.yml logs -f $(RUN_ARGS)

requirements:
	@docker compose -f local.yml exec django pip3 install -r requirements/base.txt

ifeq (migrate,$(firstword $(MAKECMDGOALS)))
  RUN_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
  $(eval $(RUN_ARGS):;@:)
endif
migrate:
	@docker compose -f local.yml run --rm django python manage.py migrate $(RUN_ARGS)

ifeq (migrate-without-docker,$(firstword $(MAKECMDGOALS)))
  RUN_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
  $(eval $(RUN_ARGS):;@:)
endif
migrate-without-docker:
	@DJANGO_READ_DOT_ENV_FILE=1 python manage.py migrate $(RUN_ARGS)

ifeq (makemigrations,$(firstword $(MAKECMDGOALS)))
  RUN_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
  $(eval $(RUN_ARGS):;@:)
endif
makemigrations:
	@docker compose -f local.yml run --rm django python manage.py makemigrations $(RUN_ARGS)

ifeq (makemigrations-without-docker,$(firstword $(MAKECMDGOALS)))
  RUN_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
  $(eval $(RUN_ARGS):;@:)
endif
makemigrations-without-docker:
	@DJANGO_READ_DOT_ENV_FILE=1 python manage.py makemigrations $(RUN_ARGS)

admin:
	@docker compose -f local.yml exec django python manage.py createsuperuser

local-env:
	@echo "Creating local environment file..."
	@cp .envs/.template_local/.django .envs/.local/.django
	@cp .envs/.template_local/.postgres .envs/.local/.postgres
	@echo "Local environment file created at .envs/.local/"

production-env:
	@echo "Creating production environment file..."
	@cp .envs/.template_production/.django .envs/.production/.django
	@cp .envs/.template_production/.postgres .envs/.production/.postgres
	@echo "Production environment file created at .envs/.production/"

# If the first argument is "startapp"...
ifeq (startapp,$(firstword $(MAKECMDGOALS)))
  # use the rest as arguments for "startapp"
  RUN_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
  # ...and turn them into do-nothing targets
  $(eval $(RUN_ARGS):;@:)
endif
startapp:
	@django-admin startapp $(RUN_ARGS)
	@mv $(RUN_ARGS) apps/$(RUN_ARGS)