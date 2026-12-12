.PHONY: deploy up down restart logs init status

deploy:
	bash deploy.sh

up:
	docker compose up -d --build

down:
	docker compose down

restart:
	docker compose restart

logs:
	docker compose logs -f

status:
	docker compose ps

init:
	docker compose exec backend python init_db.py
