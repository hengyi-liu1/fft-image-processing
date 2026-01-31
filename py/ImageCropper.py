
def cropImage(buffer, width, height, startX = 100, startY = 100, endX = 200, endY = 250):

    lowerX = min(startX, endX)
    higherX = max(startX, endX) + 1

    lowerY = min(startY, endY) + 1
    higherY = max(startY, endY) + 1

    newbuf = bytearray()
    newWidth = higherX - lowerX
    newHeight = higherY - lowerY + 1

    for y in range(higherY, lowerY - 1, -1):
        offset = (height - y) * width
        newbuf += buffer[(offset + lowerX) * 3 : (offset + higherX) * 3]

    return newbuf, newWidth, newHeight
