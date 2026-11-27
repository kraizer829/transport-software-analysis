"""Аналітичне завдання 5 — Дерева (Tree).
Голуб Владислав Анатолійович, КН-4
"""
from collections import defaultdict, deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


def build(values: List[Optional[int]]) -> Optional[TreeNode]:
    """Будує дерево з level-order списку у форматі LeetCode."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root


def to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    """Перетворює дерево у level-order список (без кінцевих None)."""
    res, q = [], deque([root])
    while q:
        node = q.popleft()
        if node:
            res.append(node.val)
            q.append(node.left)
            q.append(node.right)
        else:
            res.append(None)
    while res and res[-1] is None:
        res.pop()
    return res


# 1. Те саме дерево
def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    if not p and not q:
        return True
    if not p or not q or p.val != q.val:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


# 2. Симетричне дерево
def is_symmetric(root: Optional[TreeNode]) -> bool:
    def mirror(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
        if not a and not b:
            return True
        if not a or not b or a.val != b.val:
            return False
        return mirror(a.left, b.right) and mirror(a.right, b.left)
    return mirror(root.left, root.right) if root else True


# 3. Інвертувати бінарне дерево
def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if root:
        root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


# 4. K-й найменший елемент у BST (ітеративний inorder)
def kth_smallest(root: Optional[TreeNode], k: int) -> int:
    stack, cur = [], root
    while True:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        k -= 1
        if k == 0:
            return cur.val
        cur = cur.right


# 5. Серіалізація та десеріалізація (preorder з маркером '#')
class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        out = []

        def dfs(node: Optional[TreeNode]) -> None:
            if not node:
                out.append("#")
                return
            out.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(out)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        it = iter(data.split(","))

        def dfs() -> Optional[TreeNode]:
            v = next(it)
            if v == "#":
                return None
            node = TreeNode(int(v))
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()


# 6. Максимальна сума шляху
def max_path_sum(root: TreeNode) -> int:
    best = root.val

    def gain(node: Optional[TreeNode]) -> int:
        nonlocal best
        if not node:
            return 0
        left = max(gain(node.left), 0)
        right = max(gain(node.right), 0)
        best = max(best, node.val + left + right)
        return node.val + max(left, right)

    gain(root)
    return best


# 7. Камери бінарного дерева (жадібно знизу вгору)
def min_camera_cover(root: TreeNode) -> int:
    NOT_COVERED, HAS_CAMERA, COVERED = 0, 1, 2
    cameras = 0

    def dfs(node: Optional[TreeNode]) -> int:
        nonlocal cameras
        if not node:
            return COVERED
        left, right = dfs(node.left), dfs(node.right)
        if left == NOT_COVERED or right == NOT_COVERED:
            cameras += 1
            return HAS_CAMERA
        if left == HAS_CAMERA or right == HAS_CAMERA:
            return COVERED
        return NOT_COVERED

    if dfs(root) == NOT_COVERED:
        cameras += 1
    return cameras


# 8. Вертикальний обхід бінарного дерева
def vertical_traversal(root: TreeNode) -> List[List[int]]:
    cols = defaultdict(list)   # col -> [(row, val)]

    def dfs(node: Optional[TreeNode], row: int, col: int) -> None:
        if not node:
            return
        cols[col].append((row, node.val))
        dfs(node.left, row + 1, col - 1)
        dfs(node.right, row + 1, col + 1)

    dfs(root, 0, 0)
    return [[v for _, v in sorted(cols[c])] for c in sorted(cols)]


# 9. Відновити дерево з preorder-обходу з тире
def recover_from_preorder(traversal: str) -> Optional[TreeNode]:
    stack = []   # шлях від кореня до поточного вузла
    i, n = 0, len(traversal)
    while i < n:
        depth = 0
        while i < n and traversal[i] == "-":
            depth += 1
            i += 1
        start = i
        while i < n and traversal[i].isdigit():
            i += 1
        node = TreeNode(int(traversal[start:i]))
        while len(stack) > depth:
            stack.pop()
        if stack:
            parent = stack[-1]
            if parent.left is None:
                parent.left = node
            else:
                parent.right = node
        stack.append(node)
    return stack[0] if stack else None


if __name__ == "__main__":
    assert is_same_tree(build([1, 2, 3]), build([1, 2, 3])) is True
    assert is_same_tree(build([1, 2]), build([1, None, 2])) is False
    assert is_same_tree(build([1, 2, 1]), build([1, 1, 2])) is False

    assert is_symmetric(build([1, 2, 2, 3, 4, 4, 3])) is True
    assert is_symmetric(build([1, 2, 2, None, 3, None, 3])) is False

    assert to_list(invert_tree(build([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]
    assert to_list(invert_tree(build([2, 1, 3]))) == [2, 3, 1]
    assert to_list(invert_tree(build([]))) == []

    assert kth_smallest(build([3, 1, 4, None, 2]), 1) == 1
    assert kth_smallest(build([5, 3, 6, 2, 4, None, None, 1]), 3) == 3

    codec = Codec()
    for vals in ([1, 2, 3, None, None, 4, 5], []):
        assert to_list(codec.deserialize(codec.serialize(build(vals)))) == vals

    assert max_path_sum(build([1, 2, 3])) == 6
    assert max_path_sum(build([-10, 9, 20, None, None, 15, 7])) == 42

    assert min_camera_cover(build([0, 0, None, 0, 0])) == 1
    assert min_camera_cover(build([0, 0, None, 0, None, 0, None, None, 0])) == 2

    assert vertical_traversal(build([3, 9, 20, None, None, 15, 7])) == [[9], [3, 15], [20], [7]]
    assert vertical_traversal(build([1, 2, 3, 4, 5, 6, 7])) == [[4], [2], [1, 5, 6], [3], [7]]
    assert vertical_traversal(build([1, 2, 3, 4, 6, 5, 7])) == [[4], [2], [1, 5, 6], [3], [7]]

    assert to_list(recover_from_preorder("1-2--3--4-5--6--7")) == [1, 2, 5, 3, 4, 6, 7]
    assert to_list(recover_from_preorder("1-2--3---4-5--6---7")) == [1, 2, 5, 3, None, 6, None, 4, None, 7]
    assert to_list(recover_from_preorder("1-401--349---90--88")) == [1, 401, None, 349, 88, 90]

    print("Дерева: усі тести пройдено")
