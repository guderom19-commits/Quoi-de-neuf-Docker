all:
	docker compose up --build

clean:
	docker compose down

fclean:
	docker compose down --rmi all

purge:
	rm -rf ./db

re: fclean all
