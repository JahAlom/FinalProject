# FinalProject
IS_601 Final Project

The goal of the final project is to create a REST API backend that will be used for the DOSA restaurant. I needed to use a SQLite database and FastAPI to give access to three objects: customers, items, and orders. I also used the example_orders.json file that I had previously from the midterm project.

I created an API that supports CRUD (create, read, update, delete) for the three objects. The script for this that was used was init_db.py that initializes an empty database using relational constraints from the example_orders.json file that was used in the midterm project. The SQLite database is in a file called db.sqlite. My FastAPI is able to read and write from db.sqlite and the file is called main.py

I connected to the FastAPI interactive documentation (https://127.0.0.1:8000/docs) using the python -m uvicorn main:app command after I installed fastapi and uvicorn packages and I was able to run each endpoint fine. 

There were 12 endpoints, 4 per object. POST, GET, DELETE, and PUT. Each endpoint had their own job. POST would create the object, GET would retrieve info of that object, DELETE would remove the object, and PUT would update the object. I tested each endpoint successfully opening the interactive documentation portal I listed above and tested multiple IDs, strings, and integer values to verify the requirements for the project have been met. 

Pylint was used to evaluate code styling conventions and standards to assure the code is clean, readable, and functional.

It's been a fun class and I really appreciated the learning environment you've created this semester professor. Have a great break!
