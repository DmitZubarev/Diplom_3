from helpers.data_generator import generate_credentials


def user_create():
    email, password, name = generate_credentials()
    return {
        "email": email,
        "password": password,
        "name": name
    }

def user_auth(token):
    return {
        "Authorization": token
    }
