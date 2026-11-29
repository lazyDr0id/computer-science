import sys
import re

class ColorConvertor:
    def __init__(self):
        pass

    def convertHexToRgb(self, match: re.Match):
        mstr : str = match.group(0)[1:]

        n = len(mstr)
        step = 2
        if n < 6:
            step = 1

        result = "rgb"
        if n%4 == 0:
            result+="a"
        result+="("

        c = 0
        for i in range(0, n, step):
            c+=1
            hexs = mstr[i:i+step]
            if step == 1:
                hexs += hexs

            deci = int(hexs, 16)
            sdec = f'{str(deci)},'
            if c==4:
                deci/=255
                sdec = f'{deci:.1f},'

            result+=sdec

        result = result[:-1]
        result += ")"

        print(result)

        return result

if __name__ == '__main__':
    msg = sys.stdin.read()

    colorConverter = ColorConvertor()

    pattern = r'#(?:[0-9a-fA-F]{3,4}){1,2}\b'

    msg = re.sub(pattern, colorConverter.convertHexToRgb , msg)

    sys.stdout.write(msg)