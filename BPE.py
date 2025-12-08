from collections import Counter


class SimpleBPE:
    def __init__(self, num_merges = 300):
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
        for m in self.merges:
            print("Printing self merges ", m[0], m[1])
            unique_tokens.add(m[0] + m[1])
        for ch in set(text):
            unique_tokens.add(ch)
        for words in corpus:
            for word in words:
              #  print("Printing word ",word)
                unique_tokens.add(word)
        # print(unique_tokens)
        self.vocab = {tok : idx for idx, tok in enumerate(sorted(unique_tokens))}
        self.inverse_vocab = {idx: tok for tok, idx in self.vocab.items()}
        unknown_token_id = len(self.vocab)
        self.vocab["<unk>"] = unknown_token_id
        self.inverse_vocab[unknown_token_id] = "<unk>"

    def getVocab(self):
        return self.vocab

    def getMerges(self):
        return self.merges
    
    def encode(self, word):
        # Step-1 split the words into characters
        tokens = list(word)

        # Step-2 Apply merges
        for a, b in self.merges:
            i = 0
            while i < len(tokens) - 1:
                if tokens[i] == a and tokens[i + 1] == b:
                    tokens[i] = a + b
                    del tokens[i + 1]
                else:
                    i+=1
        # Convert to IDs
        print(tokens)
        token_ids = []
        for tok in tokens:
            if tok in self.vocab:
                token_ids.append(self.vocab[tok])
            else:
                token_ids.append(self.vocab["<unk>"])
        return token_ids
    
    def decode(self, token_id):
        # Step - 1 Convert token IDs back to tokens
        tokens = [self.inverse_vocab[i] for i in token_id]

        # Step - 2 Join tokens into text
        text = "".join(tokens)

        # # Step - 3 Fix spacing and punctuations
        # import re
        # text = re.sub(r'(\w)([^\w\s])', r'\1\2', text)    # word + punctuation (no space)
        # text = re.sub(r'([^\w\s])(\w)', r'\1 \2', text)    # punctuation + word (add space)
        return text

with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

bpe = SimpleBPE()
bpe.train(raw_text)

print("Vocabulary ", bpe.getVocab())
token_ids = bpe.encode("Implemented Byte pair encoding@#$!~`?")
print(token_ids)
# print("Merges ", bpe.getMerges())
print(bpe.decode(token_ids))

