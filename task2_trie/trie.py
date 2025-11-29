"""trie.py - simple Trie implementation"""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.value = None

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, key: str, value):
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        node = self.root
        for ch in key:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
        node.value = value

    def contains(self, key: str) -> bool:
        node = self.root
        for ch in key:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_end

    def _collect_from_node(self, node, prefix):
        results = []
        if node.is_end:
            results.append(prefix)
        for ch, child in node.children.items():
            results.extend(self._collect_from_node(child, prefix + ch))
        return results

    def keys_with_prefix(self, prefix: str):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]
        return self._collect_from_node(node, prefix)
