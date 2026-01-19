# One-time run in python console or separate script
import bcrypt
pw = "admin123"  # CHANGE THIS!
hash_pw = bcrypt.hashpw(pw.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
print(hash_pw)   # copy this