import numpy as np

a = np.array([[1], [2], [3], [4]])
print("Mảng a (shape: {}):".format(a.shape))
print(a)
print()

b = np.array([[10, 20, 30, 40, 50]])
print("Mảng b (shape: {}):".format(b.shape))
print(b)
print()

result = a * b
print("Kết quả a * b (shape: {}):".format(result.shape))
print(result)
print()

sqrt_result = np.sqrt(result)
print("Kết quả sqrt(a * b):")
print(sqrt_result)
print()

log_result = np.log(result)
print("Kết quả log(a * b):")
print(log_result)
print()

min_axis1 = np.min(result, axis=1)
max_axis1 = np.max(result, axis=1)
mean_axis1 = np.mean(result, axis=1)
std_axis1 = np.std(result, axis=1)

print("Min:", min_axis1)
print("Max:", max_axis1)
print("Mean:", mean_axis1)
print("Std:", std_axis1)
print()

print("Mảng gốc a * b:")
print(result)
print("\nCác phép toán:")
print("sqrt(a*b):")
print(sqrt_result)
print("\nlog(a*b):")
print(log_result)
print("\nThống kê theo hàng:")
stats_summary = np.column_stack([min_axis1, max_axis1, mean_axis1, std_axis1])
print("[[min, max, mean, std]]")
print(stats_summary)
