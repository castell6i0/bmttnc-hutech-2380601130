from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import dh


def generate_dh_parameters():
    return dh.generate_parameters(generator=2, key_size=2048)


def generate_server_key_pair(parameters):
    private_key = parameters.generate_private_key()
    return private_key, private_key.public_key()


def save_public_key(public_key):
    with open("server_public_key.pem", "wb") as f:
        f.write(public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        ))


def main():
    print("Generating DH parameters, this can take a minute...")
    _, public_key = generate_server_key_pair(generate_dh_parameters())
    save_public_key(public_key)
    print("Saved server_public_key.pem")


if __name__ == "__main__":
    main()
