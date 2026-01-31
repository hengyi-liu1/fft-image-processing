# Brightness.py

def adjustBrightness(buffer, width, height, factor):
    newbuffer = bytearray(width * height * 3)
    for row in range(height):
        row_offset = row * width
        for column in range(width):
            pos = (row_offset + column) * 3
            for color_offset in range(0, 3):
                newbuffer[pos + color_offset] = max(0, min(255, round(buffer[pos + color_offset] * factor)))
                
    return newbuffer
