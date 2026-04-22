# students = [
#     ("Sukma", 80),
#     ("Firdaus", 75),
#     ("Alan", 90),
#     ("Tomas", 70),
#     ("Dyo", 85)
# ]

# def quick_sort(data):
#     if len(data) <= 1:
#         return data
#     pivot = data[-1]  # pivot: elemen terakhir
#     left = [x for x in data[:-1] if x[1] < pivot[1]]
#     right = [x for x in data[:-1] if x[1] >= pivot[1]]
#     return quick_sort(left) + [pivot] + quick_sort(right)

# print("Hasil Quick Sort:")
# for name, score in quick_sort(students):
#     print(name, score)


# students = [
#     ("Sukma", 80),
#     ("Firdaus", 75),
#     ("Alan", 90),
#     ("Tomas", 70),
#     ("Dyo", 85)
# ]

# def merge_sort(data):
#     if len(data) <= 1:
#         return data
    
#     mid = len(data) // 2
#     left = merge_sort(data[:mid])
#     right = merge_sort(data[mid:])
    
#     result = []
#     i = j = 0

#     # proses merge
#     while i < len(left) and j < len(right):
#         if left[i][1] < right[j][1]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1

#     # tambahkan sisa elemen
#     result.extend(left[i:])
#     result.extend(right[j:])
    
#     return result

# print("Hasil Merge Sort:")
# for name, score in merge_sort(students):
#     print(name, score)


# # Struktur Node Tree
# class Node:
#     def __init__(self, nama):
#         self.nama = nama
#         self.kiri = None
#         self.kanan = None

# # Traversal Preorder
# def preorder(node):
#     if node:
#         print(node.nama, end=" -> ")
#         preorder(node.kiri)
#         preorder(node.kanan)

# # Traversal Inorder
# def inorder(node):
#     if node:
#         inorder(node.kiri)
#         print(node.nama, end=" -> ")
#         inorder(node.kanan)

# # Traversal Postorder
# def postorder(node):
#     if node:
#         postorder(node.kiri)
#         postorder(node.kanan)
#         print(node.nama, end=" -> ")

# # Membuat pohon keluarga
# kakek = Node("Kakek")
# ayah = Node("Ayah")
# paman = Node("Paman")
# saya = Node("Saya")
# adik = Node("Adik")
# sepupu = Node("Sepupu")

# # Menyusun struktur pohon
# kakek.kiri = ayah
# kakek.kanan = paman
# ayah.kiri = saya
# ayah.kanan = adik
# paman.kanan = sepupu

# # Menampilkan hasil traversal
# print("=== Preorder Traversal (Root → Left → Right) ===")
# preorder(kakek)
# print("\n")

# print("=== Inorder Traversal (Left → Root → Right) ===")
# inorder(kakek)
# print("\n")

# print("=== Postorder Traversal (Left → Right → Root) ===")
# postorder(kakek)
# print("\n")


# # Algoritma Greedy: Coin Change (IDR)
# def greedy_coin_change(amount, coins):
#     coins.sort(reverse=True)
#     result = {}
#     for coin in coins:
#         if amount >= coin:
#             count = amount // coin
#             result[coin] = count
#             amount -= coin * count
#     return result

# # Contoh penggunaan
# coins = [1000, 500, 200, 100, 50, 25, 10, 5, 1]
# amount = 2875
# print("Jumlah uang:", amount)
# print("Koin yang digunakan:", greedy_coin_change(amount, coins))

#  Dynamic Programming: Fibonacci
def fibonacci_dp(n):
    if n <= 1:
        return n
    fib = [0] * (n + 1)
    fib[1] = 1
    for i in range(2, n + 1):
        fib[i] = fib[i - 1] + fib[i - 2]
    return fib[n]

# # Contoh penggunaan
n = 10
print(f"Fibonacci ke-{n} adalah {fibonacci_dp(n)}")


# # Dynamic Programming: Knapsack 0/1
# def knapsack_01(weights, values, capacity):
#     n = len(values)
#     dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    
#     for i in range(1, n + 1):
#         for w in range(1, capacity + 1):
#             if weights[i - 1] <= w:
#                 dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]], dp[i - 1][w])
#             else:
#                 dp[i][w] = dp[i - 1][w]
#     return dp[n][capacity]

# # Contoh penggunaan
# weights = [2, 3, 4, 5]
# values = [3, 4, 5, 6]
# capacity = 5
# print("Nilai maksimal yang dapat dibawa:", knapsack_01(weights, values, capacity))