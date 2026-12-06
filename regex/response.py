from validator_collection import validators, errors



def main():
    email = input("What's your email adress? ").strip()

    try:
        email_adress = validators.email(email)
        if email_adress:
            print("Valid")


    except (errors.EmptyValueError, errors.InvalidEmailError):
        print("Invalid")




if __name__ == "__main__":
    main()