import random
import string

def generate_password(length=8):
    """
    Generate a random password consisting of lowercase letters, uppercase letters, and numbers.
    The password is shuffled using the random module.
    """
    # Define the character set
    chars = string.ascii_lowercase + string.ascii_uppercase + string.digits
    
    # Generate the password by randomly selecting characters
    password = ''.join(random.choice(chars) for _ in range(length))
    
    # Shuffle the password
    password_list = list(password)
    random.shuffle(password_list)
    shuffled_password = ''.join(password_list)
    
    return shuffled_password

# Example usage
if __name__ == "__main__":
    password = generate_password(12)  # Generate a 12-character password
    print(f"Generated password: {password}")