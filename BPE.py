from collections import Counter


class SimpleBPE:
    def __init__(self, num_merges = 2500):
        self.num_merges = num_merges
        self.merges = [] # list of merges done
        self.vocab = {} # token -> token_id
        self.inverse_vocab = {} # token_id -> token

    def train(self, text):
        # Step-1: split text into words and then chars
        words = text.split()
        corpus = [list(word) for word in words]
        
        # print("Printing corpus - ", corpus)

        # Step-2: Count initial pairs
        for _ in range(self.num_merges):
            pairs = Counter()
            for word in corpus:
                pairs.update(zip(word, word[1:]))
            if not pairs:
                break
            # if _ == 0:
            #     print("Printing pairs ", pairs)
            
            # Step-3: Find the most common pair
            # if _ == 0:
            #     print("Printing most common(1) ", pairs.most_common(1))
            best_pair = pairs.most_common(1)[0][0]
            self.merges.append(best_pair)

            # Step-4: Merge this pair in all words
            new_corpus = []
            for word in corpus:
                new_word = []
                i = 0
                while i < len(word):
                    if i < len(word) - 1 and (word[i], word[i + 1]) == best_pair:
                        new_word.append(word[i] + word[i + 1])
                        i += 2
                    else:
                        new_word.append(word[i])
                        i += 1
                new_corpus.append(new_word)
            corpus = new_corpus
            # if _ == 2499:
            #     print("Printing new corpus ", new_corpus)
        # Step-5: Build vocab from final corpus
        unique_tokens = set()
        for word in corpus:
            # print(word)
            unique_tokens.update(word)
        print(unique_tokens)
        self.vocab = {tok : idx for idx, tok in enumerate(sorted(unique_tokens))}
        self.inverse_vocab = {idx: tok for tok, idx in self.vocab.items()}

    def getVocab(self):
        return self.vocab

    def getMerges(self):
        return self.merges

with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

bpe = SimpleBPE()
bpe.train(raw_text)
# print("Vocabulary ", bpe.getVocab())
# print("Merges ", bpe.getMerges())