import math
import time

    # temp = [[fn[i] for i in range(N)] for _ in range(N)]
    # for p in range(round(math.log(N, 2))):
    #     for k in range(N):
    #         theta = -2 * math.pi * k / 2 ** p
    #         odd_coeff = complex(math.cos(theta), math.sin(theta))
    #         half_length = N // 2 ** (p + 1)
    #         for n in range(half_length):
    #             temp[k][n] = fn[n] + odd_coeff * fn[n + half_length]

    # return [temp[k][0] for k in range(N)]

def fft_1d(fn):
    if not math.log(len(fn), 2).is_integer():
        print("not power of 2")
        exit()
    result = [complex(fn[i]) for i in range(len(fn))]
    fft_1d_recursion(result)
    return result

def fft_1d_recursion(fn):
    if (len(fn) == 2):
        f0 = fn[0]
        fn[0] = f0 + fn[1]
        fn[1] = f0 - fn[1]
    else:
        even = fft_1d_recursion(fn[::2])
        odd = fft_1d_recursion(fn[1::2])
        for k in range(len(even)):
            theta = -math.pi * k / len(even)
            coeff = complex(math.cos(theta), math.sin(theta))
            fn[k] = even[k] + coeff * odd[k]
            fn[k + len(even)] = even[k] - coeff * odd[k]
    return fn


def fft_mag_spectrum(grayscale, width, height):

    if not math.log(width * height, 2).is_integer():
        print("not power of 2")
        exit()

    fft_result = [[0 + 0j for _ in range(width)] for _ in range(height)]
    log_max = 0.0

    start = time.perf_counter()

    for x in range(height):
        fft_result[x] = fft_1d(grayscale[x * width : (x + 1) * width])
    for y in range(width):
        result = fft_1d([fft_result[x][y] for x in range(height)])
        for x in range(height):
            fft_result[x][y] = math.log(1 + abs(result[x]))
            if (fft_result[x][y] > log_max):
                log_max = fft_result[x][y]

    end = time.perf_counter()
    print(f"Elapsed time new: {end - start:.6f} seconds")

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
