from cryptography.hazmat.primitives import serialization


def load_server_public_key():
    with open("server_public_key.pem", "rb") as f:
        return serialization.load_pem_public_key(f.read())


def generate_client_key_pair(parameters):
    private_key = parameters.generate_private_key()
    return private_key, private_key.public_key()


def derive_shared_secret(private_key, peer_public_key):
    return private_key.exchange(peer_public_key)


def main():
    server_public_key = load_server_public_key()
    private_key, _ = generate_client_key_pair(server_public_key.parameters())
    print("Shared Secret:", derive_shared_secret(private_key, server_public_key).hex())


if __name__ == "__main__":
    main()
