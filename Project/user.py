import hashlib
import getpass
class User:
    def __init__(self, name, username, password_hash,filename="LoginInfo.txt"):
        self.name = name
        self.username = username
        self.password_hash = password_hash
        self.filename=filename
    
    
    def encrypt_password(self,password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def save_user(self, user):
        try:
            with open(self.filename, 'a') as fp:
                fp.write(f"{user.name}, {user.username}, {user.password_hash}\n")
            print("✅ Registration successful!")
        except Exception as e:
            print("❌ Error saving user:", e)
    def register(self):
        player_name=input("Enter your name:")
        username=input("Enter new username:")
        password=getpass.getpass("Enter password:")
        hashed_password=self.encrypt_password(password)
        users=[]
        try:
            with open(self.filename,'r') as fp:
                for line in fp:
                    line=line.strip()
                    if not line:
                        continue
                    parts = [p.strip() for p in line.split(",")]
                    if(len(parts)!=3):
                        continue
                    pname,uname,hashed=parts
                    users.append(uname)
                    
        except FileNotFoundError:
            pass 
        if username in users:
            print(f"❌ {username} User already exists!")
            return None  

 
        
        user=User(player_name,username,hashed_password)
        self.save_user(user)
        return user
        
    def login(self):
        users=[]
        try:
            with open(self.filename,'r') as fp:
                for line in fp:
                    line=line.strip()
                    if not line:
                        continue
                    parts = [p.strip() for p in line.split(",")]
                    if(len(parts)!=3):
                        continue
                    
                    pname,username, hashed_password = parts
                    users.append(User(pname,username, hashed_password))
        except FileNotFoundError:
            print("📭 No user data found! Please register first.")
            return 
        username=input("Enter username:")
        password=getpass.getpass("Enter password:")
        hashed_password=self.encrypt_password(password)
        for user in users:
            if user.username == username and user.password_hash == hashed_password:
                print("✅ Login successful!")
                return user     # ← return a User object

        print("❌ Invalid credentials")
        return None
            
                    
        
