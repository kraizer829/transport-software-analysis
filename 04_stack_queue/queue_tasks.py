"""Аналітичне завдання 4 — Черга (Queue).
Голуб Владислав Анатолійович, КН-4
"""
from collections import deque
from typing import List


# 1. Перший унікальний символ у рядку
def first_uniq_char(s: str) -> int:
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


# 2. Стек на двох чергах
class MyStack:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        self.q2.append(x)
        while self.q1:
            self.q2.append(self.q1.popleft())
        self.q1, self.q2 = self.q2, self.q1

    def pop(self) -> int:
        return self.q1.popleft()

    def top(self) -> int:
        return self.q1[0]

    def empty(self) -> bool:
        return not self.q1


# 3. Кількість останніх викликів
class RecentCounter:
    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        self.q.append(t)
        while self.q[0] < t - 3000:
            self.q.popleft()
        return len(self.q)


# 3 (дод.). Замкнута двобічна черга (кільцевий буфер)
class MyCircularDeque:
    def __init__(self, k: int):
        self.buf = [0] * k
        self.cap = k
        self.head = 0      # індекс першого елемента
        self.size = 0

    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False
        self.head = (self.head - 1) % self.cap
        self.buf[self.head] = value
        self.size += 1
        return True

    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False
        self.buf[(self.head + self.size) % self.cap] = value
        self.size += 1
        return True

    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False
        self.head = (self.head + 1) % self.cap
        self.size -= 1
        return True

    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False
        self.size -= 1
        return True

    def getFront(self) -> int:
        return -1 if self.isEmpty() else self.buf[self.head]

    def getRear(self) -> int:
        return -1 if self.isEmpty() else self.buf[(self.head + self.size - 1) % self.cap]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.cap


# 4. Замкнута (циклічна) черга без вбудованої черги
class MyCircularQueue:
    def __init__(self, k: int):
        self.buf = [0] * k
        self.cap = k
        self.head = 0
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        self.buf[(self.head + self.size) % self.cap] = value
        self.size += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self.head = (self.head + 1) % self.cap
        self.size -= 1
        return True

    def Front(self) -> int:
        return -1 if self.isEmpty() else self.buf[self.head]

    def Rear(self) -> int:
        return -1 if self.isEmpty() else self.buf[(self.head + self.size - 1) % self.cap]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.cap


# 5. Штампування послідовності (зворотний хід: «знімаємо» штампи з target)
def moves_to_stamp(stamp: str, target: str) -> List[int]:
    m, n = len(stamp), len(target)
    t = list(target)
    done = [False] * (n - m + 1)
    res = []
    stars = 0

    def can_unstamp(i: int) -> bool:
        changed = False
        for j in range(m):
            if t[i + j] == "?":
                continue
            if t[i + j] != stamp[j]:
                return False
            changed = True
        return changed

    while stars < n:
        progress = False
        for i in range(n - m + 1):
            if not done[i] and can_unstamp(i):
                for j in range(m):
                    if t[i + j] != "?":
                        t[i + j] = "?"
                        stars += 1
                done[i] = True
                res.append(i)
                progress = True
        if not progress:
            return []
    return res[::-1] if len(res) <= 10 * n else []


# 6. Максимум ковзного вікна (монотонна дек-черга)
def max_sliding_window(nums: List[int], k: int) -> List[int]:
    dq = deque()   # індекси, значення спадають
    res = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            res.append(nums[dq[0]])
    return res


# 7. Обмежена сума підпослідовності (DP + монотонна черга)
def constrained_subset_sum(nums: List[int], k: int) -> int:
    dp = [0] * len(nums)
    dq = deque()   # індекси з dp у спадному порядку
    best = nums[0]
    for i, x in enumerate(nums):
        if dq and dq[0] < i - k:
            dq.popleft()
        dp[i] = x + (max(0, dp[dq[0]]) if dq else 0)
        best = max(best, dp[i])
        while dq and dp[dq[-1]] <= dp[i]:
            dq.pop()
        dq.append(i)
    return best


def _check_stamp(stamp: str, target: str, moves: List[int]) -> bool:
    s = ["?"] * len(target)
    for i in moves:
        s[i:i + len(stamp)] = stamp
    return "".join(s) == target


if __name__ == "__main__":
    assert first_uniq_char("leopard") == 0
    assert first_uniq_char("loveleopard") == 2
    assert first_uniq_char("aabb") == -1

    st = MyStack(); st.push(1); st.push(2)
    assert st.top() == 2 and st.pop() == 2 and st.empty() is False

    rc = RecentCounter()
    assert [rc.ping(t) for t in (1, 100, 3001, 3002)] == [1, 2, 3, 3]

    d = MyCircularDeque(3)
    out = [d.insertLast(1), d.insertLast(2), d.insertFront(3), d.insertFront(4),
           d.getRear(), d.isFull(), d.deleteLast(), d.insertFront(4), d.getFront()]
    assert out == [True, True, True, False, 2, True, True, True, 4]

    q = MyCircularQueue(3)
    out = [q.enQueue(1), q.enQueue(2), q.enQueue(3), q.enQueue(4),
           q.Rear(), q.isFull(), q.deQueue(), q.enQueue(4), q.Rear()]
    assert out == [True, True, True, False, 3, True, True, True, 4]

    for stamp, target in (("abc", "ababc"), ("abca", "aabcaca")):
        mv = moves_to_stamp(stamp, target)
        assert mv and _check_stamp(stamp, target, mv)

    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert max_sliding_window([1], 1) == [1]

    assert constrained_subset_sum([10, 2, -10, 5, 20], 2) == 37
    assert constrained_subset_sum([-1, -2, -3], 1) == -1
    assert constrained_subset_sum([10, -2, -10, -5, 20], 2) == 23

    print("Черга: усі тести пройдено")
