# ============================================================
#  DSA PRACTICE PROBLEMS + SOLUTIONS + TEST CASES (PYTHON)
# ============================================================


# ============================================================
# 1. TWO SUM
# ============================================================
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff], i]
        seen[num] = i


# ============================================================
# 2. REVERSE STRING
# ============================================================
def reverse_string(s):
    return s[::-1]


# ============================================================
# 3. PALINDROME CHECK
# ============================================================
def is_palindrome(s):
    return s == s[::-1]


# ============================================================
# 4. FIND MAX ELEMENT
# ============================================================
def find_max(arr):
    m = arr[0]
    for num in arr:
        if num > m:
            m = num
    return m


# ============================================================
# 5. VALID PARENTHESES
# ============================================================
def is_valid(s):
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}

    for char in s:
        if char in pairs.values():
            stack.append(char)
        else:
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


# ============================================================
# 6. MERGE TWO SORTED ARRAYS
# ============================================================
def merge_sorted(arr1, arr2):
    i = j = 0
    res = []

    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            res.append(arr1[i])
            i += 1
        else:
            res.append(arr2[j])
            j += 1

    return res + arr1[i:] + arr2[j:]


# ============================================================
# 7. BINARY SEARCH
# ============================================================
def binary_search(arr, target):
    l, r = 0, len(arr) - 1
    while l <= r:
        mid = (l + r) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            l = mid + 1
        else:
            r = mid - 1
    return -1


# ============================================================
# 8. FIBONACCI (DP)
# ============================================================
def fibonacci(n):
    dp = [0, 1]
    for i in range(2, n + 1):
        dp.append(dp[-1] + dp[-2])
    return dp[n]


# ============================================================
# 9. LONGEST SUBSTRING WITHOUT REPEATING (SLIDING WINDOW)
# ============================================================
def length_of_longest_substring(s):
    seen = {}
    left = 0
    max_len = 0

    for right, char in enumerate(s):
        if char in seen and seen[char] >= left:
            left = seen[char] + 1
        seen[char] = right
        max_len = max(max_len, right - left + 1)

    return max_len


# ============================================================
# 10. KADANE'S ALGORITHM (MAX SUBARRAY)
# ============================================================
def max_subarray(nums):
    max_ending = max_so_far = nums[0]
    for num in nums[1:]:
        max_ending = max(num, max_ending + num)
        max_so_far = max(max_so_far, max_ending)
    return max_so_far


# ============================================================
# 11. COIN CHANGE (DP)
# ============================================================
def coin_change(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[amount] if dp[amount] != float("inf") else -1


# ============================================================
# 12. BFS TRAVERSAL
# ============================================================
from collections import deque


def bfs(graph, start):
    queue = deque([start])
    visited = set([start])

    result = []
    while queue:
        node = queue.popleft()
        result.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return result


# ============================================================
# 13. DFS TRAVERSAL
# ============================================================
def dfs(graph, start, visited=None, result=None):
    if visited is None:
        visited = set()
    if result is None:
        result = []

    visited.add(start)
    result.append(start)

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited, result)

    return result


# ============================================================
# 14. HEIGHT OF BINARY TREE
# ============================================================
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def height(root):
    if not root:
        return 0
    return 1 + max(height(root.left), height(root.right))


# ============================================================
# 15. VALIDATE BINARY SEARCH TREE
# ============================================================
def is_valid_bst(root, low=float("-inf"), high=float("inf")):
    if not root:
        return True
    if not (low < root.val < high):
        return False
    return is_valid_bst(root.left, low, root.val) and is_valid_bst(
        root.right, root.val, high
    )


# ============================================================
#                 TEST CASES (OUTPUT CHECK)
# ============================================================
print("\n========== TESTING OUTPUT ==========\n")

print("1. Two Sum:", two_sum([2, 7, 11, 15], 9))
print("2. Reverse String:", reverse_string("hello"))
print("3. Palindrome:", is_palindrome("racecar"), is_palindrome("hello"))
print("4. Find Max:", find_max([1, 4, 2, 10, 3]))
print("5. Valid Parentheses:", is_valid("()[]{}"), is_valid("(]"))
print("6. Merge Sorted:", merge_sorted([1, 3, 5], [2, 4, 6]))
print("7. Binary Search:", binary_search([1, 2, 4, 6, 8], 6))
print("8. Fibonacci:", fibonacci(10))
print("9. Longest Substring:", length_of_longest_substring("abcabcbb"))
print("10. Kadane:", max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
print("11. Coin Change:", coin_change([1, 2, 5], 11))

graph = {"A": ["B", "C"], "B": ["D"], "C": ["E"], "D": [], "E": []}
print("12. BFS:", bfs(graph, "A"))
print("13. DFS:", dfs(graph, "A"))

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
print("14. Tree Height:", height(root))

bst = Node(5)
bst.left = Node(3)
bst.right = Node(7)
bst.left.left = Node(2)
bst.left.right = Node(4)
print("15. Is Valid BST:", is_valid_bst(bst))

print("\n========== END OF TEST ==========\n")
