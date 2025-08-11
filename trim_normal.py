from statistics import mean
estimates=[72, 19, 85, 47, 33, 91, 12, 67, 44, 26, 95, 61, 28, 39, 76, 5, 83, 31, 59, 70, 16, 99, 24, 53, 38, 65, 9, 49, 21, 88, 36, 62, 14, 98, 20, 11, 46, 50, 41, 75, 66, 8, 93, 15, 58, 4, 90, 6, 13, 30, 96, 55, 23, 3, 92, 1, 60, 18, 97, 7, 22, 81, 42, 37, 56, 68, 87, 35, 32, 25,34, 43, 2, 10, 64]
estimates.sort()
trimmed_value=int(0.1*len(estimates))
estimates=estimates[trimmed_value:]
estimates=estimates[:len(estimates)-trimmed_value]
print(mean(estimates))