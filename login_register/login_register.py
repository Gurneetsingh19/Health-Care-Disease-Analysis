import streamlit as st
from pymongo import MongoClient
import hashlib

# 1. Streamlit Secrets se MongoDB URI connection
MONGO_URI = st.secrets["MONGO_URI"]
client = MongoClient(MONGO_URI)

# Healthcare ke liye dedicated Database aur Collection
db = client['healthcare_db']
users_col = db['users']

# Password ko secure rakhne ke liye Hashing Function
def make_hashes(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

# 2. Register Function (MongoDB Logic)
def reg(data):
    # data format: (user_name, email, password)
    user_name, email, password = data
    try:
        # Check karein ki email pehle se exist toh nahi karta
        if users_col.find_one({"email": email}):
            return False  # Email already registered
        
        # New User Insert karein
        users_col.insert_one({
            "name": user_name,
            "email": email,
            "password": make_hashes(password)  # Hashed password save hoga
        })
        return True
    except Exception as e:
        print("Registration Error:", e)
        return False

# 3. Login Function (MongoDB Logic)
def log(data):
    # data format: (email, password)
    email, password = data
    try:
        hashed_pass = make_hashes(password)
        # Email aur Hashed Password dono match hone chahiye
        user = users_col.find_one({"email": email, "password": hashed_pass})
        
        if user:
            return True
        else:
            return False
    except Exception as e:
        print("Login Error:", e)
        return False

