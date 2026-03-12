
import random, time

words = [("python","🐍"),("galaxy","🌌"),("bridge","🌉"),("thunder","⛈️"),
         ("castle","🏰"),("wizard","🧙"),("jungle","🌿"),("cookie","🍪")]

score, lives = 0, 3
print("\n✨ WORD SCRAMBLE ✨  |  Unscramble the word!\n")

for word, emoji in random.sample(words, 5):
    scrambled = list(word)
    while scrambled == list(word): random.shuffle(scrambled)
    print(f"  {emoji}  {''.join(scrambled).upper()}  ({len(word)} letters)")
    start = time.time()
    guess = input("  Your answer: ").strip().lower()
    elapsed = round(time.time() - start, 1)
    if guess == word:
        pts = max(10, 30 - int(elapsed))
        score += pts
        print(f"  ✅ Correct in {elapsed}s! +{pts} points\n")
    else:
        lives -= 1
        print(f"  ❌ It was '{word}'. Lives left: {'❤️'*lives}\n")
    if lives == 0:
        print("  💀 Out of lives!"); break

print(f"\n🏆 Final Score: {score} | Words solved: {5 - lives if lives > 0 else 5}/5")
