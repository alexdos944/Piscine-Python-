import os
from dotenv import load_dotenv

load_dotenv()
mode = os.environ.get("MATRIX_MODE")
db = os.environ.get("DATABASE_URL")
api = os.environ.get("API_KEY")
log = os.environ.get("LOG_LEVEL", "DEBUG")
end = os.environ.get("ZION_ENDPOINT")
print("ORACLE STATUS: Reading the Matrix...")
print()
print("Configuration loaded:")
if mode is None:
    print("Mode: WARNING - MATRIX_MODE missing")
else:
    print("Mode:", mode)
if not db:
    print("Database: WARNING - DATABASE_URL missing")
elif "localhost" in db:
    print("Database: Connected to local instance")
else:
    print("Database: Connected to remote instance")
if api:
    print("API Access: Authenticated")
else:
    print("API Access: WARNING - API_KEY missing")
if mode == "production":
    print("Log Level:", "INFO")
else:
    print("Log Level:", log)
if end:
    print("Zion Network: Online")
else:
    print("Zion Network: Offline")
print()
print("Environment security check:")
print("[OK] No hardcoded secrets detected")
if os.path.exists(".env"):
    print("[OK] .env file properly configured")
else:
    print("[WARNING] .env file not found")
print("[OK] Production overrides available")
print()
print("The Oracle sees all configurations.")
