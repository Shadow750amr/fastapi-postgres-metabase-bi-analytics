# What
This is a FastApi project (test) for sales data an users data (all mocked data of course).

# Why
FastApi is a great tool for microservices: Easy to build, relatively not a high learning curve and a lot of support among developers.
Also, I really wanted to tried it from a long time ago.

# What to know
A lot of ideas and implementation came from the book/guide **Mastering FastAPI with Python: A Practical Guide to High-Performance APIs & Microservices. Prepared by Ayman Alheraki** 
To whom I send my thanks for taking the time to write and structure this.
You may notice that there is a lot of best practices not being followed here (like passwords and repetitive code). This is intentional and I'm aware of this, this is only a test project.

# Tools used
Not to be repetitive but the tools and its use are listed below:
1. FastAPI: Backend and microservice framework that enables RestAPI and in this case syncronous requests.
2. Sqlite: OLTP database (planning to migrate to postgres).
3. SqlAlchemy: Communicates fastapi with sqlite database using ORM approach and contracts. Allows transactions in between tables.
3. Docker (I haven't defined it yet)
4. Github actions (I haven't defined it yet)

## Data modeling
Still working on it
## Modules
Still working on it
# ci/cd
Still working on it
# Containerization
Still working on it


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
to actually apply those changes into postgres

Make sure to check what specific operation is alembic planning to execute by checking the migrations/versions/ specific hash to make sure everything is ok before executing the upgrade head command. Important thing to know is that renamed columns execute a drop column add column statement.


3. Check the docker/posgres-init folder is mapped into postgres container so the metabase database is created. 
    Postgres healtcheck is important so the database is created before even starting the metabase service.


