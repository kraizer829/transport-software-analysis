"""Аналітичне завдання 2 — Масиви.
Голуб Владислав Анатолійович, КН-4
"""
from typing import List


# 1. Максимальна кількість повторень одиниць
def find_max_consecutive_ones(nums: List[int]) -> int:
    best = cur = 0
    for x in nums:
        cur = cur + 1 if x == 1 else 0
        best = max(best, cur)
    return best


# 2. Числа з парною кількістю цифр
def find_numbers(nums: List[int]) -> int:
    count = 0
    for x in nums:
        digits = 0
        while x > 0:
            x //= 10
            digits += 1
        if digits % 2 == 0:
            count += 1
    return count


# 3. Квадрати відсортованого масиву (два вказівники, O(n))
def sorted_squares(nums: List[int]) -> List[int]:
    n = len(nums)
    res = [0] * n
    left, right = 0, n - 1
    for pos in range(n - 1, -1, -1):
        if abs(nums[left]) > abs(nums[right]):
            res[pos] = nums[left] * nums[left]
            left += 1
        else:
            res[pos] = nums[right] * nums[right]
            right -= 1
    return res


# 4. Подвійні нулі (на місці)
def duplicate_zeros(arr: List[int]) -> None:
    n = len(arr)
    zeros = arr.count(0)
    i = n - 1
    j = n + zeros - 1  # позиція у «віртуальному» розширеному масиві
    while i >= 0:
        if j < n:
            arr[j] = arr[i]
        if arr[i] == 0:
            j -= 1
            if j < n:
                arr[j] = 0
        i -= 1
        j -= 1


# 5. Об'єднати відсортовані масиви (результат у nums1)
def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    i, j, k = m - 1, n - 1, m + n - 1
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1


# 6. Видалити дублікати з відсортованого масиву
def remove_duplicates(nums: List[int]) -> int:
    if not nums:
        return 0
    k = 1
    for i in range(1, len(nums)):
        if nums[i] != nums[k - 1]:
            nums[k] = nums[i]
            k += 1
    return k


# 7. Чи існують N і його подвійник
def check_if_exist(arr: List[int]) -> bool:
    seen = set()
    for x in arr:
        if 2 * x in seen or (x % 2 == 0 and x // 2 in seen):
            return True
        seen.add(x)
    return False


# 8. Дійсний гірський масив
def valid_mountain_array(arr: List[int]) -> bool:
    n = len(arr)
    if n < 3:
        return False
    i = 0
    while i + 1 < n and arr[i] < arr[i + 1]:
        i += 1
    if i == 0 or i == n - 1:
        return False
    while i + 1 < n and arr[i] > arr[i + 1]:
        i += 1
    return i == n - 1


# 9. Замінити елементи найбільшим елементом праворуч
def replace_elements(arr: List[int]) -> List[int]:
    max_right = -1
    for i in range(len(arr) - 1, -1, -1):
        arr[i], max_right = max_right, max(max_right, arr[i])
    return arr


# 10. Відсортувати масив за парністю
def sort_array_by_parity(nums: List[int]) -> List[int]:
    k = 0
    for i in range(len(nums)):
        if nums[i] % 2 == 0:
            nums[k], nums[i] = nums[i], nums[k]
            k += 1
    return nums


if __name__ == "__main__":
    assert find_max_consecutive_ones([1, 1, 0, 1, 1, 1]) == 3
    assert find_max_consecutive_ones([1, 0, 1, 1, 0, 1]) == 2

    assert find_numbers([12, 345, 2, 6, 7896]) == 2
    assert find_numbers([555, 901, 482, 1771]) == 1

    assert sorted_squares([-4, -1, 0, 3, 10]) == [0, 1, 9, 16, 100]
    assert sorted_squares([-7, -3, 2, 3, 11]) == [4, 9, 9, 49, 121]

    a = [1, 0, 2, 3, 0, 4, 5, 0]; duplicate_zeros(a)
    assert a == [1, 0, 0, 2, 3, 0, 0, 4]
    a = [1, 2, 3]; duplicate_zeros(a)
    assert a == [1, 2, 3]

    a = [1, 2, 3, 0, 0, 0]; merge(a, 3, [2, 5, 6], 3)
    assert a == [1, 2, 2, 3, 5, 6]
    a = [1]; merge(a, 1, [], 0); assert a == [1]
    a = [0]; merge(a, 0, [1], 1); assert a == [1]

    a = [1, 1, 2]; k = remove_duplicates(a)
    assert k == 2 and a[:k] == [1, 2]
    a = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]; k = remove_duplicates(a)
    assert k == 5 and a[:k] == [0, 1, 2, 3, 4]

    assert check_if_exist([10, 2, 5, 3]) is True
    assert check_if_exist([3, 1, 7, 11]) is False

    assert valid_mountain_array([2, 1]) is False
    assert valid_mountain_array([3, 5, 5]) is False
    assert valid_mountain_array([0, 3, 2, 1]) is True

    assert replace_elements([17, 18, 5, 4, 6, 1]) == [18, 6, 6, 6, 1, -1]
    assert replace_elements([400]) == [-1]

    r = sort_array_by_parity([3, 1, 2, 4])
    assert sorted(r[:2]) == [2, 4] and sorted(r[2:]) == [1, 3]
    assert sort_array_by_parity([0]) == [0]

    print("Масиви: усі тести пройдено")
