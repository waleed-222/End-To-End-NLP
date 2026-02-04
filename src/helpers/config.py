import os 
from dotenv import load_dotenv



load_dotenv(override=True)


APP_NAME = os.getenv("APP_NAME")
VERSION = os.getenv("VERSION")
SECRET_API_KEY = os.getenv("SECRET_API_KEY")




SRC_FOLDER_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORAGE_FOLDER_PATH = os.join(SRC_FOLDER_PATH,"assets","storage")
os.makedirs(STORAGE_FOLDER_PATH,exist_ok = True)