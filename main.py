import base64


def main():
    def decode(s,n):
        for a in range(n):
            sample_string_bytes = s.encode("ascii")
            base64_bytes = base64.b64decode(sample_string_bytes)
            base64_string = base64_bytes.decode("ascii")
            s = base64_string
        return base64_string


    def encode(s,n):
        for a in range(n):
            sample_string_bytes = s.encode("ascii")
            base64_bytes = base64.b64encode(sample_string_bytes)
            base64_string = base64_bytes.decode("ascii")
            s = base64_string
        return base64_string

    def ask():
        a = input("1)Encode or 2)Decode\n")
        if a == "1":
            print(encode(input("Enter string :"),int(input("Encode amount :"))))
        elif a == "2":
            print(decode(input("Enter string :"),int(input("Decode amount :"))))
        else:
            ask()
    ask()
main()