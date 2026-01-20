# Exo 4 - Stack PostgreSQL + pgAdmin + Backend + Frontend

## En quoi ca consiste
Une stack Docker Compose complete avec :
- **PostgreSQL** : base de donnees
- **pgAdmin** : interface web pour administrer PostgreSQL
- **Backend (Flask)** : API REST CRUD sur une ressource `users`
- **Frontend (Nginx + HTML/JS)** : interface web CRUD qui appelle le backend

Toute la configuration (ports, URL, credentials) est faite via des fichiers `.env` dans `./docker/`.

## Services et ports
- Frontend : http://localhost:3000
- Backend  : http://localhost:5000
- PostgreSQL: localhost:5432 (utile si tu veux te connecter avec un client)
- pgAdmin  : http://localhost:5050

## Lancer
Dans ce dossier :
```bash
docker compose up --build
```

## Tester
### Frontend
Ouvre http://localhost:3000
- Create un user (username/password) -> il apparait dans la liste
- Update / Delete avec l'id

### Backend (API)
- Health : http://localhost:5000/api/health
- Liste :  http://localhost:5000/api/users

### pgAdmin
Ouvre http://localhost:5050
- login : values dans `docker/pgadmin.env`
- serveur pre-declare via `docker/pgadmin_servers.json` (host: postgres)
Le mot de passe DB est dans `docker/postgres.env`.

## Nettoyage / purge
Stop :
```bash
docker compose down
```

Supprimer seulement la base (volume pgdata) :
```bash
make purge bdd
```

Tout nettoyer puis relancer :
```bash
make purge all
```
