"""homework.py - Homework subclass of Trie implementing required methods"""
from trie import Trie

class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        if not isinstance(pattern, str):
            raise TypeError("Pattern must be a string")
        if pattern == "":
            return 0
        words = self._collect_from_node(self.root, "")
        return sum(1 for w in words if w.endswith(pattern))

    def has_prefix(self, prefix) -> bool:
        if not isinstance(prefix, str):
            raise TypeError("Prefix must be a string")
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]

        # If this exact prefix is a word
        if node.is_end:
            return True

        # Otherwise check if ANY continuation exists
        stack = [node]
        while stack:
            cur = stack.pop()
            if cur.is_end:
                return True
            for child in cur.children.values():
                stack.append(child)
        return False

if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    assert trie.count_words_with_suffix("e") == 1
    assert trie.count_words_with_suffix("ion") == 1
    assert trie.count_words_with_suffix("a") == 1
    assert trie.count_words_with_suffix("at") == 1

    assert trie.has_prefix("app") is True
    assert trie.has_prefix("bat") is False
    assert trie.has_prefix("ban") is True
    assert trie.has_prefix("ca") is True

    print("All Homework Trie tests passed.")
