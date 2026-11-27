"""Аналітичне завдання 3 — Пов'язаний список (Linked list).
Голуб Владислав Анатолійович, КН-4
"""
import heapq
from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


def build(values: List[int]) -> Optional[ListNode]:
    dummy = ListNode()
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head: Optional[ListNode]) -> List[int]:
    res = []
    while head:
        res.append(head.val)
        head = head.next
    return res


# 1. Об'єднати два відсортовані списки
def merge_two_lists(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy
    while list1 and list2:
        if list1.val <= list2.val:
            tail.next, list1 = list1, list1.next
        else:
            tail.next, list2 = list2, list2.next
        tail = tail.next
    tail.next = list1 or list2
    return dummy.next


# 2. Видалити дублікати з відсортованого списку
def delete_duplicates(head: Optional[ListNode]) -> Optional[ListNode]:
    cur = head
    while cur and cur.next:
        if cur.val == cur.next.val:
            cur.next = cur.next.next
        else:
            cur = cur.next
    return head


# 3. Цикл пов'язаного списку (алгоритм Флойда «черепаха і заєць»)
def has_cycle(head: Optional[ListNode]) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


# 4. Перевпорядкувати список L0 → Ln → L1 → Ln-1 → ...
def reorder_list(head: Optional[ListNode]) -> None:
    if not head or not head.next:
        return
    # знаходимо середину
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    # розвертаємо другу половину
    prev, cur = None, slow.next
    slow.next = None
    while cur:
        cur.next, prev, cur = prev, cur, cur.next
    # зливаємо почергово
    first, second = head, prev
    while second:
        n1, n2 = first.next, second.next
        first.next = second
        second.next = n1
        first, second = n1, n2


# 5. Видалити вузол (доступ лише до самого вузла)
def delete_node(node: ListNode) -> None:
    node.val = node.next.val
    node.next = node.next.next


# 6. Подвоїти число, представлене списком
def double_it(head: Optional[ListNode]) -> Optional[ListNode]:
    if head.val >= 5:
        head = ListNode(0, head)
    cur = head
    while cur:
        cur.val = (cur.val * 2) % 10
        if cur.next and cur.next.val >= 5:
            cur.val += 1
        cur = cur.next
    return head


# 7. Об'єднати k відсортованих списків (купа)
def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    dummy = ListNode()
    tail = dummy
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next


# 8. Розвернути вузли в k-групах
def reverse_k_group(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    group_prev = dummy
    while True:
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if not kth:
                return dummy.next
        group_next = kth.next
        prev, cur = group_next, group_prev.next
        while cur is not group_next:
            cur.next, prev, cur = prev, cur, cur.next
        first = group_prev.next
        group_prev.next = kth
        group_prev = first


# 9. Розділити список відносно x
def partition(head: Optional[ListNode], x: int) -> Optional[ListNode]:
    less, greater = ListNode(), ListNode()
    l, g = less, greater
    while head:
        if head.val < x:
            l.next = head
            l = l.next
        else:
            g.next = head
            g = g.next
        head = head.next
    g.next = None
    l.next = greater.next
    return less.next


if __name__ == "__main__":
    assert to_list(merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert to_list(merge_two_lists(build([]), build([]))) == []
    assert to_list(merge_two_lists(build([]), build([0]))) == [0]

    assert to_list(delete_duplicates(build([1, 1, 2]))) == [1, 2]
    assert to_list(delete_duplicates(build([1, 1, 2, 3, 3]))) == [1, 2, 3]

    def with_cycle(values, pos):
        head = build(values)
        if pos >= 0:
            tail, target, i, cur = None, None, 0, head
            while cur:
                if i == pos:
                    target = cur
                tail = cur
                cur = cur.next
                i += 1
            tail.next = target
        return head
    assert has_cycle(with_cycle([3, 2, 0, -4], 1)) is True
    assert has_cycle(with_cycle([1, 2], 0)) is True
    assert has_cycle(with_cycle([1], -1)) is False

    h = build([1, 2, 3, 4]); reorder_list(h); assert to_list(h) == [1, 4, 2, 3]
    h = build([1, 2, 3, 4, 5]); reorder_list(h); assert to_list(h) == [1, 5, 2, 4, 3]

    h = build([4, 5, 1, 9]); delete_node(h.next); assert to_list(h) == [4, 1, 9]
    h = build([4, 5, 1, 9]); delete_node(h.next.next); assert to_list(h) == [4, 5, 9]

    assert to_list(double_it(build([1, 8, 9]))) == [3, 7, 8]
    assert to_list(double_it(build([9, 9, 9]))) == [1, 9, 9, 8]

    assert to_list(merge_k_lists([build([1, 4, 5]), build([1, 3, 4]), build([2, 6])])) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert to_list(merge_k_lists([])) == []
    assert to_list(merge_k_lists([build([])])) == []

    assert to_list(reverse_k_group(build([1, 2, 3, 4, 5]), 2)) == [2, 1, 4, 3, 5]
    assert to_list(reverse_k_group(build([1, 2, 3, 4, 5]), 3)) == [3, 2, 1, 4, 5]

    assert to_list(partition(build([1, 4, 3, 2, 5, 2]), 3)) == [1, 2, 2, 4, 3, 5]
    assert to_list(partition(build([2, 1]), 2)) == [1, 2]

    print("Пов'язаний список: усі тести пройдено")
