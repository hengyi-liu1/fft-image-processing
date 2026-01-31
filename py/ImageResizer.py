
def resizeImage(buffer, width, height, newWidth, newHeight):
    newBuffer = bytearray(newWidth * newHeight * 3)
    for row in range(newHeight):
        row_offset_old = round(row * (height - 1) / newHeight) * width
        row_offset_new = row * newWidth
        for column in range(newWidth):
            newBuffer[(row_offset_new + column) * 3 : \
                      (row_offset_new + column + 1) * 3] = \
            buffer[(row_offset_old + round(column * (width - 1) / newWidth)) * 3 : \
                   (row_offset_old + round(column * (width - 1) / newWidth) + 1) * 3]
    return newBuffer
