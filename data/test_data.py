import random
import string


class TestData:
    """Тестовые данные"""
    
    @staticmethod
    def generate_random_string(length=8):
        return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
    
    @staticmethod
    def generate_email():
        return f"test_{TestData.generate_random_string(8)}@example.com"
    
    @staticmethod
    def generate_user_data():
        return {
            "first_name": "Test",
            "last_name": "User",
            "email": TestData.generate_email(),
            "password": "SecurePass123!"
        }
    
    @staticmethod
    def generate_product_name():
        return f"AutoTestProduct_{TestData.generate_random_string(6)}"