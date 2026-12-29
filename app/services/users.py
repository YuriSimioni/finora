class UserServices:
    
    @staticmethod
    def authenticate(login: str, password: str):
        if not login or not password:
            return False
        
        