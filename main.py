from fastapi import FastAPI
app = FastAPI()

@app.get("/welcome")
def welcome():
    return{
        "message": "Welcome to mini-RAG API!"
    }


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
