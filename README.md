# What
This is a FastAPI+Metabase+PostgreSQL project for BI and analytics.
# Why
FastApi is a great tool for microservices: Easy to build, relatively not a high learning curve and a lot of support among developers.
Metabase is a powerful open source tool (AGPL v3) for BI and analytics.
Postgres is one of the most reliable, escalable and used databases for oltp data with some incredible analytics power.
Having this trident working all along, we can build powerful applications such as web apps working with transactions like sales, inventory, and others, bringing not only the benefits of a web app and transactions, but also a tracking and embeded monitoring system for BI implementation.
At the end of the day, the scope of this project is to build an entire application for SMEs (Small Medium Enterprises), making them save a lot of money in implementation by using open-source technologies.

# How
FastAPI runs as backend exposing different REST endpoints that accept http methods (in this case GET and POST only). This is important because this is an active service that can receive data from a wide variety of data sources such a poin of sale (POS), ERPs or directly through the terminal.
This development also incorporates application side rate limiting with slowapi, authentication phases ready to work with any endpoint and other best practices like modularization, DRY (working on it yet), and so on.

Footnote: Everything is totally syncronus, and this is intentional.

## Endpoints
The endpoints are divided (routed) into users, products and orders

| Method | Endpoint | Description | Auth |
| :--- | :--- | :--- | :---: |
| `POST` | `/users` | Creation of new user | N/A |
| `POST` | `/users/token` | Get a session token| N/A|
| `GET` | `/products` | Get all available products | No, but can be|
| `POST` | `/orders` | Add a new order | No, but can be|

With this easy config, we can now login and authenticate users (check app.security for auth flow) and receive orders from de API.

### ERD DIAGRAM
Now, talking about modeling, I followed the standard of modeling techniques and this is a 3NF. Here is a quick image of the diagram:

![alt text](image-1.png)

how a user is created through the terminal
``` bash
 curl -X POST http://localhost:8000/users \
     -H "Content-Type: application/json" \
     -d '{"name": "Marco Antonio Ramirez", "email": "myemail@gmail.com"}'
```

Now, every time a new customer sends his data, it is then stored in a postgreSQL table 'users'.
With little to none of delay (depends on the query itself), once the transaction is commited into postgres (and based on the type of the resource being queried) metabase has instant access to the downstream data. This is why metabase is so useful for tracking systems, monitoring, BI and analytics.

This is an example of how useful metabase is to show simple but efficient metrics for users subscriptions in near real time:

![alt text](image.png)

# What to know
A lot of ideas and implementation came from the book/guide **Mastering FastAPI with Python: A Practical Guide to High-Performance APIs & Microservices. Prepared by Ayman Alheraki** 
To whom I send my thanks for taking the time to write and structure this.
You may notice that there is a lot of best practices not being followed here (like passwords and repetitive code). This is intentional and I'm aware of this (working on this).

# Tools and libraries used
Not to be repetitive but the tools are listed below:
1. FastAPI: Backend and microservice framework that enables RestAPI and in this case syncronous requests.
2. Postgres: OLTP database and query engine for analytics.
3. SqlAlchemy: Communicates fastapi with sqlite database using ORM approach and contracts. Allows transactions in between tables.
3. Docker: Containerized application that runs all three services.
4. Github actions (I haven't defined it yet)
5. Metabase for visualizations.
6. Redis and rq for decoupled services like emailing.


# Challenges of this project

Working with analytical querys directly in postgres would add some overhead to the database, at least not in the beggining but when the system start to grow. Some considerations:
- Adding a read only database (read replica) may be a good fit.
- By using views (either materialized or normal views), these can reduced overhead when working with joins and heavy aggregations, but these only works for non near real time visualizations.
- Decoupled services, like CDC or streaming services (eg. kafka) may be agood fit when more complex and more advanced BI features are intend to be applied.



## Project structure
The project follows the next structure:

```text
├── Dockerfile
├── README.Docker.md
├── README.md
├── alembic.ini
├── app
│   ├── __init__.py
│   ├── __pycache__
│   ├── config.py --- pydantic config settings for env variables
│   ├── database.py  --- Session maker with try except logic to close connections safely in case of failure
│   ├── limiter.py --- rate limiting logic for all endpoints
│   ├── main.py --- app initializign
│   ├── models.py --- table models (relationships, constraints, data types and structure of the psql tables)
│   ├── routers --- Folder to store the rerouting and endpoint logic: users,products,orders
│   ├── schemas.py --- pydantic schemas to received and send data safely with data validation
│   ├── security.py --- password hashing, token generation and auth with session management for persistance
│   └── tasks.py --- functions to trigger decoupled services (task generation with redis/rq )
├── compose.yaml
├── datos.txt --- just a random file jaja
├── docker
│   └── postgres-init
├── image-1.png
├── image.png
├── migrations --- alembic migrations
│   ├── README
│   ├── __pycache__
│   ├── env.py
│   ├── script.py.mako
│   └── versions
├── pyproject.toml
├── robot.logs
├── robot.sh
└── uv.lock
```


## CI/CD

CI/CD logic will be based on ruff and the correct deployment of dockerfile (still working on it)


# Important things to know when working with this repo:

1. First, in order for server and sqlalchemy to read the models, we have to create the tables using alembic, using the following syntax:
``` bash
uv run alembic revision --autogenerate -m "init"
```
2. The advice from above also applies to new added columns into models. This is important for alembic to update tables in postgres. In this order, after every new column addition or change, we must apply the following commands:

``` bash
uv run alembic revision --autogenerate -m "init"
```
to verify the schemas and changes to be applied

``` bash
uv run alembic upgrade head
```
To actually apply those changes into postgres:

Make sure to check what specific operation is alembic planning to execute by checking the migrations/versions/ specific hash to make sure everything is ok before executing the upgrade head command. Important thing to know is that renamed columns execute a drop column add column statement.


3. Check the docker/posgres-init folder is mapped into postgres container so the metabase database is created. 
    Postgres healtcheck is important so the database is created before even starting the metabase service.


