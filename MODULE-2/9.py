import random
length = 5
attempts = 5
def generate_otp():
    return f"{random.randint(0, 10**length - 1):0{length}d}"

def main():
    otp = generate_otp()
    print("OTP:", otp)  
    attempt = 0
    while attempt < attempts:
        guess = input(f"Enter the {length}-digit OTP (attempt {attempt+1}/{attempts}): ").strip()
        if guess == otp:
            print("the otp is correct. Verified.")
            return
        else:
            attempt += 1
            print("the otp has been invalid.")
    
    print(" attempts failed . Try again later.")

if __name__ == "__main__":
    main()
