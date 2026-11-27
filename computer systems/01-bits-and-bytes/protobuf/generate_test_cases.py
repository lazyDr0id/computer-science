test_cases = [0, 127, 1048576, 1000, 140000, 18446744073709551615]

for i in test_cases:
    file_name = f'{i}.uint64'
    with open(file_name, "wb") as f:
        f.write(i.to_bytes(8, "big"))

for i in test_cases:
    file_name = f'{i}.uint64'
    with open(file_name, "rb") as f:
        data = f.read()
        num = int.from_bytes(data, "big")
        print(num)