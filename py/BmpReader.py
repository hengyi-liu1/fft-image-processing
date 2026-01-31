from dataclasses import dataclass
import BmpWriter

Signature_Offset = 0x0000
Signature_Bytes = 2
Data_Offset_Offset = 0x000A
Data_Offset_Bytes = 4
Width_Offset = 0x0012
Width_Bytes = 4
Height_Offset = 0x0016
Height_Bytes = 4
Bits_Per_Pixel_Offset = 0x001C
Bits_Per_Pixel_Bytes = 2
COMPRESSION_OFFSET = 0x001E
COMPRESSION_BYTES = 4
Image_Size_Offset = 0x0022
Image_Size_Bytes = 4
X_PIXELS_PER_M_OFFSET = 0x0026
X_PIXELS_PER_M_BYTES = 4
Y_PIXELS_PER_M_OFFSET = 0x002A
Y_PIXELS_PER_M_BYTES = 4
COLORS_USED_OFFSET = 0x002E
COLORS_USED_BYTES = 4
IMPORTANT_COLORS_OFFSET = 0x0032
IMPORTANT_COLORS_BYTES = 4

@dataclass
class BMPData:
    width: int
    height: int
    bits_per_pixel: int
    compression: int
    x_pixels_per_m: int
    y_pixels_per_m: int
    colors_used: int
    important_colors: int
    pixel_data: bytes

def read_bmp(path):
    with open(path, "rb") as file:
        file.seek(Signature_Offset)
        if (file.read(Signature_Bytes).decode("utf-8", errors="ignore") == "BM"):
            file.seek(Data_Offset_Offset)
            data_offset = int.from_bytes(file.read(Data_Offset_Bytes), byteorder="little")
            file.seek(Width_Offset)
            width = int.from_bytes(file.read(Width_Bytes), byteorder="little")
            file.seek(Height_Offset)
            height = int.from_bytes(file.read(Height_Bytes), byteorder="little")
            file.seek(Bits_Per_Pixel_Offset)
            bits_per_pixel = int.from_bytes(file.read(Bits_Per_Pixel_Bytes), byteorder="little")
            file.seek(COMPRESSION_OFFSET)
            compression = int.from_bytes(file.read(COMPRESSION_BYTES), byteorder="little")
            file.seek(Image_Size_Offset)
            image_size = int.from_bytes(file.read(Image_Size_Bytes), byteorder="little")
            file.seek(X_PIXELS_PER_M_OFFSET)
            x_pixels_per_m = int.from_bytes(file.read(X_PIXELS_PER_M_BYTES), byteorder="little")
            file.seek(Y_PIXELS_PER_M_OFFSET)
            y_pixels_per_m = int.from_bytes(file.read(Y_PIXELS_PER_M_BYTES), byteorder="little")
            file.seek(COLORS_USED_OFFSET)
            colors_used = int.from_bytes(file.read(COLORS_USED_BYTES), byteorder="little")
            file.seek(IMPORTANT_COLORS_OFFSET)
            important_colors = int.from_bytes(file.read(IMPORTANT_COLORS_BYTES), byteorder="little")

            pixel_data = []
            padding_bytes = (4 - (3 * width) % 4) % 4
            file.seek(data_offset)
            for row in range(height):
                row_pixels = []
                for column in range(width):
                    b = file.read(1)
                    g = file.read(1)
                    r = file.read(1)
                    row_pixels.append((r, g, b))
                pixel_data.append(row_pixels)
                file.seek(padding_bytes, 1)
            pixel_data.reverse()

        buffer = bytearray()
        for row in pixel_data:
            for column in row:
                for color in column:
                    buffer.extend(color) # [~color[0] & 0xFF]

    return BMPData(width, height, bits_per_pixel, compression, x_pixels_per_m, y_pixels_per_m, colors_used, important_colors, buffer)

# image = read_bmp('./Mona-Lisa.bmp')
# BmpWriter.writeBmp("test.bmp", )
