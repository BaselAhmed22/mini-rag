from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv(".env")
from routes import base

app = FastAPI()
app.include_router(base.base_router)



# def print_name():
#     print("Basel")

# def add_stars(my_func):
   
#         def decorator():
#             print("**********")
#             my_func()
#             print("**********")
#         return decorator

# @add_stars
# def print_name():
#     print("Basel")

# print_name()
