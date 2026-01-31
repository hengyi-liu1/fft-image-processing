import math

def fft_1d(imag_values):

    N = len(imag_values)

    result = []
    for k in range(N):
        
        sum = 0 + 0j
        for n in range(N):
            theta = -2 * math.pi * k * n / N
            real = math.cos(theta)
            imag = math.sin(theta)
            sum += imag_values[n] * complex(real, imag)

        result.append(sum)

    return result

def fft_mag_spectrum(greyscale, width, height):

    fft_result = [[0 + 0j for _ in range(width)] for _ in range(height)]
    log_max = 0.0

    for u in range(width):
        for v in range(height):
            fft_1d_results = []
            for x in range(width):
                fft_1d_results = []
            x = fft_1d(greyscale[y * width : (y + 1) * width])
            fft_result[v][u] = math.log(1 + abs(fft_1d(fft_1d_result, height, v)))
            if (fft_result[v][u] > log_max):
                log_max = fft_result[v][u]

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
