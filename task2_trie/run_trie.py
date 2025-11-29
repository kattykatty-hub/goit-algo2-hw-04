"""run_trie.py - quick test runner for Homework trie"""
from homework import Homework

def main():
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, w in enumerate(words):
        trie.put(w, i)

    print("count_words_with_suffix('e') =", trie.count_words_with_suffix("e"))
    print("count_words_with_suffix('ion') =", trie.count_words_with_suffix("ion"))
    print("has_prefix('app') =", trie.has_prefix("app"))

if __name__ == "__main__":
    main()
