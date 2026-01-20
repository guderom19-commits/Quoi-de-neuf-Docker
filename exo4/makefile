include docker/backend.env
include docker/frontend.env
export

COMPOSE = docker compose

all:
	$(COMPOSE) up --build

clean:
	$(COMPOSE) down

fclean:
	$(COMPOSE) down --rmi all

re: fclean all

purge\ bdd:
	$(COMPOSE) down
	- docker volume rm -f $$(docker volume ls -q | grep -E 'pgdata$$' ) 2>/dev/null || true

purge\ all:
	$(COMPOSE) down --rmi all -v --remove-orphans
	- docker network prune -f >/dev/null 2>&1 || true
	$(COMPOSE) up --build
