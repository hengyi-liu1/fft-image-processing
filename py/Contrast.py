# Contrast.py

def adjustContrast(buffer, width, height, factor):
    newbuffer = bytearray(width * height * 3)
    for row in range(height):
        row_offset = row * width
        for column in range(width):
            pixel_offset = (row_offset + column) * 3
            for color_offset in range(0, 3):
                pos = pixel_offset + color_offset
                result = (buffer[pos] - 128) * factor + 128
                newbuffer[pos] = max(0, min(255, round(result)))
    return newbuffer
