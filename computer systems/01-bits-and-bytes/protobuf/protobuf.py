class Protobuf:
    def __init__(self):
        pass

    def encode(self, num: int):
        #2. create an empty data buffer
        buffer = bytearray()
        if num == 0:
            buffer.append(0)
            return bytes(buffer)

        offset = 0
        mask = 0b1111111
        l1 = (num & (mask << offset)) >> offset

        offset += 7
        l2 = (num & (mask << offset)) >> offset
        
        multiplier = 1
        og_num = 0
        while num != og_num:

            #reconstruct the origianl number
            og_num += (l1 * multiplier)
            multiplier = (multiplier << 7)

            # decide the msb
            msb = 1
            if num == og_num:
                msb = 0

            # create the byte and append to the buffer
            new_byte = (msb << 7) | l1
            buffer.append(new_byte)

            # slide the window
            l1 = l2
            offset += 7
            if offset <= 56:
                l2 = (num & (mask << offset)) >> offset
            else:
                l2 = (num & (1 << 63)) >> 63
        

        #4 return buffer
        return bytes(buffer)

    def decode(self, data: bytes):
        # create a buffer num, set to 0
        buffer_num = 0
        # set multiplier as 1
        multiplier = 1
        mask = 0b1111111

        for byte in data:
            #byte_num = int.from_bytes(byte, 'little')
            l1 = byte & mask

            buffer_num += (l1 * multiplier)
            multiplier = (multiplier << 7)

        # read data byte by byte
        # - l1 = extract least significant 7 bits from byte
        # - buffer += l1 * multiplier
        # - multiplier = (multiplier << offset)
        # - msb = read most significant bit
        # - if its zero break(safe side)
        return buffer_num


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

    print('ok')