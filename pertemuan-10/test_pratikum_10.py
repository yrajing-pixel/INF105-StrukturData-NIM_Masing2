"""Unit test untuk BinarySearchTree dan fungsi rotasi AVL."""

import unittest
from pratikum_10 import BSTNode, BinarySearchTree, left_rotate, right_rotate


class TestBSTAndAVL(unittest.TestCase):
    """Kumpulan pengujian otomatis untuk BST dan rotasi AVL."""

    def setUp(self):
        """Menyiapkan BST awal sebelum tiap metode pengujian dijalankan."""
        self.bst = BinarySearchTree()
        for val in [50, 30, 70, 20, 40, 60, 80]:
            self.bst.insert(val)

    def test_empty_tree(self):
        """Menguji perilaku BST kosong pada traversal, search, dan tinggi."""
        empty_bst = BinarySearchTree()
        self.assertIsNone(empty_bst.root)
        self.assertEqual(empty_bst.inorder_traversal(), [])
        self.assertFalse(empty_bst.search(10))
        self.assertEqual(empty_bst.get_height(empty_bst.root), -1)
        self.assertEqual(empty_bst.get_balance_factor(empty_bst.root), 0)

    def test_insert_and_inorder(self):
        """Menguji penyisipan data acak dan hasil urutan ascending In-Order."""
        self.assertEqual(
            self.bst.inorder_traversal(),
            [20, 30, 40, 50, 60, 70, 80],
        )

    def test_search(self):
        """Menguji pencarian kunci yang ada maupun tidak ada di BST."""
        self.assertTrue(self.bst.search(40))
        self.assertTrue(self.bst.search(80))
        self.assertFalse(self.bst.search(99))

    def test_delete_all_cases(self):
        """Menguji penghapusan leaf node, node 1 anak, dan node 2 anak (root)."""
        # Kasus 1: Hapus leaf node (20)
        self.bst.delete(20)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [30, 40, 50, 60, 70, 80],
        )

        # Kasus 2: Hapus node 1 anak (30, yang kini hanya punya anak kanan 40)
        self.bst.delete(30)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 50, 60, 70, 80],
        )

        # Kasus 3: Hapus node 2 anak (50 root -> digantikan In-Order Successor 60)
        self.bst.delete(50)
        self.assertEqual(self.bst.root.key, 60)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 60, 70, 80],
        )

        # Kasus tambahan: Hapus kunci yang tidak ada tidak merusak pohon
        self.bst.delete(999)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 60, 70, 80],
        )

    def test_skewed_vs_balanced_height(self):
        """Menguji perbedaan tinggi dan Balance Factor antara balanced & skewed BST."""
        balanced = BinarySearchTree()
        for val in [40, 20, 60, 10, 30, 50, 70]:
            balanced.insert(val)
        self.assertEqual(balanced.get_height(balanced.root), 2)
        self.assertEqual(balanced.get_balance_factor(balanced.root), 0)

        skewed = BinarySearchTree()
        for val in [10, 20, 30, 40]:
            skewed.insert(val)
        self.assertEqual(skewed.get_height(skewed.root), 3)
        self.assertEqual(skewed.get_balance_factor(skewed.root), -3)

    def test_avl_rotations(self):
        """Menguji Single Right Rotation (LL) dan Single Left Rotation (RR)."""
        # Uji kasus Left-Left (30 -> 20 -> 10)
        root_ll = BSTNode(30)
        root_ll.left = BSTNode(20)
        root_ll.left.left = BSTNode(10)
        new_root_ll = right_rotate(root_ll)
        self.assertEqual(new_root_ll.key, 20)
        self.assertEqual(new_root_ll.left.key, 10)
        self.assertEqual(new_root_ll.right.key, 30)
        self.assertIsNone(new_root_ll.left.left)
        self.assertIsNone(new_root_ll.right.right)

        # Uji kasus Right-Right (10 -> 20 -> 30)
        root_rr = BSTNode(10)
        root_rr.right = BSTNode(20)
        root_rr.right.right = BSTNode(30)
        new_root_rr = left_rotate(root_rr)
        self.assertEqual(new_root_rr.key, 20)
        self.assertEqual(new_root_rr.left.key, 10)
        self.assertEqual(new_root_rr.right.key, 30)
        self.assertIsNone(new_root_rr.left.left)
        self.assertIsNone(new_root_rr.right.right)


if __name__ == "__main__":
    unittest.main()