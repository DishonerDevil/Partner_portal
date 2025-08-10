"""
Random Generator Function
Generates random strings based on length and type parameters
"""
import random
import string


class RandomGenerator:
    """Class to generate random data for test cases"""
    
    @staticmethod
    def generate_random(length: int, data_type: str) -> str:
        """
        Generate random string based on length and type
        
        Args:
            length (int): Length of the string to generate
            data_type (str): Type of data to generate ('number', 'email', 'string', etc.)
            
        Returns:
            str: Generated random string
        """
        data_type = data_type.lower()
        
        if data_type == "number":
            return RandomGenerator._generate_random_number(length)
        elif data_type == "email":
            return RandomGenerator._generate_random_email(length)
        elif data_type == "string":
            return RandomGenerator._generate_random_string(length)
        elif data_type == "phone":
            return RandomGenerator._generate_random_phone(length)
        else:
            # Default to random string
            return RandomGenerator._generate_random_string(length)
    
    @staticmethod
    def _generate_random_number(length: int) -> str:
        """Generate random number string starting with 7-9"""
        if length < 1:
            return ""
        
        # First digit should be 7, 8, or 9
        first_digit = str(random.randint(7, 9))
        
        # Generate remaining digits
        remaining_digits = ''.join(random.choices(string.digits, k=length-1))
        
        return first_digit + remaining_digits
    
    @staticmethod
    def _generate_random_email(length: int) -> str:
        """Generate random email address"""
        if length < 5:
            length = 10  # Minimum length for email
        
        # Generate username part
        username_length = min(length - 4, 8)  # Leave space for @domain
        username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=username_length))
        
        # Generate domain part
        domain_length = length - username_length - 1  # -1 for @
        domain = ''.join(random.choices(string.ascii_lowercase, k=domain_length))
        
        return f"{username}@{domain}.com"
    
    @staticmethod
    def _generate_random_string(length: int) -> str:
        """Generate random alphabetic string"""
        return ''.join(random.choices(string.ascii_letters, k=length))
    
    @staticmethod
    def _generate_random_phone(length: int) -> str:
        """Generate random phone number starting with 7-9"""
        return RandomGenerator._generate_random_number(length)


# Convenience function for easier usage
def generate_random(length: int, data_type: str) -> str:
    """
    Convenience function to generate random data
    
    Args:
        length (int): Length of the string to generate
        data_type (str): Type of data to generate
        
    Returns:
        str: Generated random string
    """
    return RandomGenerator.generate_random(length, data_type) 