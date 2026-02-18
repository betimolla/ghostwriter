
import re
import random
import requests

# =====================================
# 1. NOVEL LIST
# =====================================
novels = {
    1: {"title": "Pride and Prejudice", "urls": ["https://www.gutenberg.org/files/1342/1342-0.txt"]},
    2: {"title": "Moby Dick", "urls": ["https://www.gutenberg.org/files/2701/2701-0.txt"]},
    3: {"title": "Sherlock Holmes", "urls": ["https://www.gutenberg.org/files/1661/1661-0.txt"]}
}

# =====================================
# 2. FETCH TEXT (LIMIT MEMORY)
# =====================================
def fetch_text_from_url(url, max_chars=200000):  # limit memory usage
    headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(url, headers=headers)
    if resp.status_code != 200:
        print("Failed to fetch")
        return ""
    return resp.text[:max_chars]

# =====================================
# 3. CLEAN + TOKENIZE
# =====================================
def parse_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text.split(" ")

# =====================================
# 4. TRAIN BIGRAM
# =====================================
def train_bigram(tokens):
    counts = {}
    for i in range(len(tokens)-1):
        w1, w2 = tokens[i], tokens[i+1]
        counts.setdefault(w1, {})
        counts[w1][w2] = counts[w1].get(w2, 0) + 1
    return counts

# =====================================
# 5. TRAIN TRIGRAM
# =====================================
def train_trigram(tokens):
    counts = {}
    for i in range(len(tokens)-2):
        w1, w2, w3 = tokens[i], tokens[i+1], tokens[i+2]
        prefix = (w1, w2)
        counts.setdefault(prefix, {})
        counts[prefix][w3] = counts[prefix].get(w3, 0) + 1
    return counts

# =====================================
# 6. LAPLACE SMOOTHING
# =====================================
def calc_probs(counts):
    vocab = set()
    for prefix in counts:
        vocab.update(counts[prefix].keys())
    V = len(vocab)
    probs = {}
    for prefix in counts:
        total = sum(counts[prefix].values())
        probs[prefix] = {}
        for word in vocab:
            count = counts[prefix].get(word, 0)
            probs[prefix][word] = (count + 1) / (total + V)
    return probs

# =====================================
# 7. WEIGHTED RANDOM CHOICE
# =====================================
def weighted_choice(prob_dict):
    return random.choices(list(prob_dict.keys()), weights=list(prob_dict.values()))[0]

# =====================================
# 8. GENERATE BIGRAM
# =====================================
def generate_bigram(seed, probs, length=50):
    output = [seed]
    current = seed
    for _ in range(length-1):
        if current in probs:
            next_word = weighted_choice(probs[current])
        else:
            # Random prefix if current word not found
            current = random.choice(list(probs.keys()))
            next_word = weighted_choice(probs[current])
        output.append(next_word)
        current = next_word
    return " ".join(output)

# =====================================
# 9. GENERATE TRIGRAM
# =====================================
def generate_trigram(seed1, seed2, probs, length=50):
    output = [seed1, seed2]
    for _ in range(length-2):
        prefix = (output[-2], output[-1])
        if prefix in probs:
            next_word = weighted_choice(probs[prefix])
        else:
            # Random valid prefix if current pair not found
            prefix = random.choice(list(probs.keys()))
            next_word = weighted_choice(probs[prefix])
        output.append(next_word)
    return " ".join(output)

# =====================================
# 10. MAIN PROGRAM
# =====================================
print("Select a Novel:")
for n in novels:
    print(f"{n}. {novels[n]['title']}")


choice = int(input("\nEnter number: "))
if choice not in novels:
    print("Invalid choice.")
else:
    novel = novels[choice]
    url = random.choice(novel["urls"])
    print(f"Fetching '{novel['title']}' (first 200k chars)...")
    raw_text = fetch_text_from_url(url)
    tokens = parse_text(raw_text)

    print("Training Bigram & Trigram models...")
    bigram_counts = train_bigram(tokens)
    trigram_counts = train_trigram(tokens)
    bigram_probs = calc_probs(bigram_counts)
    trigram_probs = calc_probs(trigram_counts)

    seed_bigram = input("\nEnter seed word for Bigram: ").lower()
    seed_tri1 = input("Enter first seed word for Trigram: ").lower()
    seed_tri2 = input("Enter second seed word for Trigram: ").lower()

    print("\n===== BIGRAM GENERATED TEXT =====")
    print(generate_bigram(seed_bigram, bigram_probs, 50))

    print("\n===== TRIGRAM GENERATED TEXT =====")
    print(generate_trigram(seed_tri1, seed_tri2, trigram_probs, 50))