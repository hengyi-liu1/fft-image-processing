# BmpWriter.py

import struct

HEADER_BYTES = 14
SIGNATURE = b'BM'

INFO_HEADER_BYTES = 40
BITS_PER_PIXEL = 24
NO_COMPRESSION = 0
DPI = 96 # a common screen resolution
PIXELS_PER_METER = int(DPI * 39.3701)

# buffer: bytearray (rgb)
# compression 0
# bitsperpixel 24
def writeBmp(filename, buffer, width, height):

    with open(filename, 'wb') as file:
        pad_bytes = (4 - width * 3 % 4) % 4

        # write header
        data_offset = HEADER_BYTES + INFO_HEADER_BYTES
        image_size = (width * 3 + pad_bytes) * height
        file_size = data_offset + image_size
        packed_header = struct.pack("<2sIII",
                                    SIGNATURE,   # BM (2 bytes)
                                    file_size,   # size of the file
                                    0,           # reserved (4 bytes)
                                    data_offset) # offset to pixel data
        file.write(packed_header)

        # write info header

        packed_info_header = struct.pack("<IIIHHIIIIII",
                                         INFO_HEADER_BYTES,
                                         width,
                                         height,
                                         1,         # ???
                                         BITS_PER_PIXEL,
                                         NO_COMPRESSION,
                                         image_size,
                                         PIXELS_PER_METER,
                                         PIXELS_PER_METER,
                                         0,
                                         0)
        file.write(packed_info_header)

        # write pixel data
        pixel_data = bytearray()
        for row in range(height - 1, -1, -1):
            for column in range(width):
                for color_index in range(2, -1, -1):
                    pixel_data.append(buffer[(row * width + column) * 3 + color_index])
            if pad_bytes > 0:
                pixel_data += b'\x00' * pad_bytes

        file.write(pixel_data)
        print(pad_bytes)
        print(len(pixel_data), image_size, len(buffer), height * width * 3)
