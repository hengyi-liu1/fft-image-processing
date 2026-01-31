import math

def grayscale(buffer, width, height):

    grayscale_buffer = bytearray(width * height)

    for row in range(height):
        row_offset = row * width
        for column in range(width):
            r_index = (row_offset + column) * 3
            g_index = r_index + 1
            b_index = g_index + 1
            grayscale_buffer[row_offset + column] = round(0.299 * buffer[r_index] \
                + 0.587 * buffer[g_index] + 0.114 * buffer[b_index])

    return grayscale_buffer

def pad_grayscale(grayscale_buffer, width, height):

    padded_buffer = bytearray(width * height * 3)

    for row in range(height):
        row_offset = row * width
        for column in range(width):
            pixel_offset = (row_offset + column) * 3
            for channel in range(3):
                padded_buffer[pixel_offset + channel] = grayscale_buffer[row_offset + column]

    return padded_buffer

def fft_mag_spectrum(greyscale, width, height):

    magnitude_spectrum = bytearray(width * height * 1)

    fft_result = [[0 + 0j for _ in range(width)] for _ in range(height)]
    log_max = 0.0

    for new_row in range(height):
        for new_column in range(width):
            for row in range(height):
                row_offset = row * width
                for column in range(width):
                    theta = -2 * math.pi * (new_row * row / height + new_column * column / width)
                    real = greyscale[row_offset + column] * math.cos(theta)
                    imag = greyscale[row_offset + column] * math.sin(theta)
                    fft_result[new_row][new_column] += complex(real, imag)
            fft_result[new_row][new_column] = math.log(1 + abs(fft_result[new_row][new_column]))
            if (fft_result[new_row][new_column] > log_max):
                log_max = fft_result[new_row][new_column]

    row_midpoint = height // 2
    column_midpoint = width // 2
    row_shift = height - row_midpoint
    column_shift = width - column_midpoint

    for row in range(height):
        row_offset = (row + row_shift) % height * width
        for column in range(width):
                magnitude_spectrum[row_offset + (column + column_shift) % width] = round(fft_result[row][column] * 255 / log_max)
                # print(magnitude_spectrum[row_offset + new_column])



    return magnitude_spectrum
