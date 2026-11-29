import sys
import re

class ColorConvertor:
    def __init__(self):
        self.mapHexCharToDec = dict(zip('0123456789abcdef',range(16)))

    def _convertHexStringToDec(self, hexString):
        return (self.mapHexCharToDec[hexString[0]] << 4) + self.mapHexCharToDec[hexString[1]]

    def convertHexToRgb(self, match: re.Match):
        # normalize to lowercase
        mstr : str = match.group(1).lower()

        # normalize to 6 or 8 digit
        if len(mstr) in {3,4}:
            mstr = "".join([x+x for x in mstr])

        # convert each two digit to dec    
        dec = [self._convertHexStringToDec(mstr[i:i+2]) for i in (0,2,4)]

        # if 8 digit convert last two digit to fraction between 0 to 1
        if len(mstr) == 8:
            label = 'rgba'
            dec.append(self._convertHexStringToDec(mstr[6:]) / 255)
        else:
            label = 'rgb'

        # form string
        return f'{label}({" ".join(str(d) for d in dec)})'

if __name__ == '__main__':
    msg = sys.stdin.read()

    colorConverter = ColorConvertor()

    pattern = r'\#([0-9a-fA-F]+)'

    msg = re.sub(pattern, colorConverter.convertHexToRgb , msg)

    sys.stdout.write(msg)