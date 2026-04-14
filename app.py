import utils

def main():
    email = input("Enter your email address: ")
    masked_email = utils.mask_email(email)
    print(f"Masked Email: {masked_email}")

if __name__ == "__main__":
    main()