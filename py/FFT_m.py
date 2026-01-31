import math
import time

def fft_1d(values, N, k):

    result = 0 + 0j

    for n in range(N):
        theta = -2 * math.pi * k * n / N
        real = values[n] * math.cos(theta)
        imag = values[n] * math.sin(theta)
        result += complex(real, imag)

    return result

def fft_mag_spectrum(greyscale, width, height):

    fft_result = [[0 + 0j for _ in range(width)] for _ in range(height)]
    log_max = 0.0

    start = time.perf_counter()

    for new_row in range(height):
        for new_column in range(width):
            fft_1d_result = [fft_1d(greyscale[row * width : (row + 1) * width], width, new_column) for row in range(height)]
            fft_result[new_row][new_column] = math.log(1 + abs(fft_1d(fft_1d_result, height, new_row)))
            if (fft_result[new_row][new_column] > log_max):
                log_max = fft_result[new_row][new_column]

    end = time.perf_counter()
    print(f"Elapsed time old: {end - start:.6f} seconds")

    magnitude_spectrum = bytearray(width * height * 1)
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
