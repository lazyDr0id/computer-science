class Protobuf:
    def __init__(self):
        pass

    def encode(self, num: int):
        #2. create an empty data buffer
        buffer = bytearray()

        while True:
            payload = num & 0x7f
            num >>= 7

            if num > 0:
                buffer.append(payload | 0x80)
            else:
                buffer.append(payload)
                break

        return bytes(buffer)

    def decode(self, data: bytes):
        # create a buffer num, set to 0
        result = 0
        # set multiplier as 1
        multiplier = 1

        for byte in data:
            payload = byte & 0x7f
            result += (payload * multiplier)
            multiplier <<= 7

        return result


if __name__ == '__main__':
    cases = (
        ('0.uint64', b'\x00'),
        ('1.uint64', b'\x01'),
        ('150.uint64', b'\x96\x01')
    )

    proto = Protobuf()

    for fname, expected in cases:
        with open(fname, 'rb') as f:
            num = int.from_bytes(f.read())
            encoded = proto.encode(num)
            assert encoded == expected
            decoded = proto.decode(encoded)
            assert decoded == num

    print('ok')