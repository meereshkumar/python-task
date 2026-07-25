class login:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def authenticate(self):
        # Placeholder for authentication logic
        if self.username == "admin" and self.password == "password123":
            return True
        else:
            return False
class otp_login(login):
    def __init__(self, username, password, otp_code):
        super().__init__(username, password)
        self.otp_code = otp_code

    def verify_otp(self):
        # Placeholder for OTP verification logic
        if self.otp_code == "123456":
            return True
        else:
            return False
x=otp_login("admin", "password123", "123456")
if x.authenticate() == True and x.verify_otp() == True:
    print("Login successful")
else:  
    print("Login failed")