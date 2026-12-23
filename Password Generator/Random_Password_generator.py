import random   # It will pick random character
import string   # give us access to a list of all of the chareacters that are lowercase, uppercase, digits or special chareacters

def generate_password():
    length = int(input("Enter required length: ").strip())   # take a required length and remove the unecessary space
    include_uppercase = input("Include uppercase letter? (yes/no): ").strip().lower()   # ask if user want upper case
    include_special = input("Include special character? (yes/no): ").strip().lower()    # ask if user want special charactger.
    include_digits = input("Include digits? (yes/no): ").strip().lower()     # ask if user want digits .
    

    if length < 4:    # check the length of the password at least 4
        print("password length must at least 4 characters.")   
        return   # return the genereate_password() function if executed.
    
    lower = string.ascii_lowercase   # It will give all the lowercase letter
    uppercase = string.ascii_uppercase if include_uppercase == "yes" else "" # It will give all the uppercase letter and else"" this is inline statementa or ternart statement which give empty string
    special = string.punctuation if include_special == "yes" else ""  # It will give all the special letter
    digits = string.digits if include_digits == "yes" else ""  # gives all the digit
    
    all_characters = lower + uppercase + special + digits  # It called string cancatination which combine all the string 
    
    # Random pick the character and numbers.
    
    requied_characters = []
    if include_uppercase == "yes":
        requied_characters.append(random.choice(uppercase))   # randomly pick atleast one character
    if include_special == "yes":
        requied_characters.append(random.choice(special))     # randomly pick atleast one character
    if include_digits == "yes":
        requied_characters.append(random.choice(digits))      # randomly pick atleast one character
    
    remaining_length = length - len(requied_characters)  # it will check if required character is picked so it will minus that character and pick the random lefer over required character
    password = requied_characters  # renameing the password
    
    for _ in range(remaining_length):   # it will pick the chareacter according to the requirement
    # _ this is a place holder variable when you don't want to define somtehing
        character = random.choice(all_characters)  # pick valid character
        password.append(character)  # add the picked chareacter
        
    # More random shuffle pick up
    random.shuffle(password)
    
    # Converting this list into string
    str_password = "".join(password)  # it will take a list and join without space and make a string
    return str_password
    
         
password = generate_password() 
print(password)   