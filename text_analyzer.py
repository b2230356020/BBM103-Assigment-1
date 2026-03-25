from sys import argv
from collections import Counter
import locale
locale.setlocale(locale.LC_ALL, "en_US")

def first_sentence():
    with open(argv[2], "w") as s:
        q = "Statistics about"
        x = argv[1]
        s.write(f"{q:<17}{x:<7}:\n")

def number_words():
    with open(argv[1], "r") as f:
        list_text = f.read().split()
    empty_list = []
    for i in list_text:                                                    # removing punctuation marks from each word
        for punch in [".", ",", ";", ":", "?", "!", "(", ")", "…"]:
            i = i.replace(punch, "")
        empty_list.append(i)                                               # collecting them in empty_list
    with open(argv[2], "a") as s:
        q = "#Words"
        s.write(f"{q:24}: {len(empty_list)}\n")


def number_words_return():
    with open(argv[1], "r") as f:
        list_text = f.read().split()                                       # for return to words_divide_sentences()
    empty_list = []
    for i in list_text:
        for punch in [".", ",", ";", ":", "?", "!", "(", ")", "…"]:
            i = i.replace(punch, "")
        empty_list.append(i)
    return len(empty_list)

def number_sentences():
    with open(argv[1], "r") as f:
        list_text = f.read().split()
    empty_list1 = []                                                       # Temporary storage for words until a sentence ends
    empty_list2 = []                                                       # Stores complete sentences
    for i in list_text:
        a, b, c, d = ".", "!", "?", "…"                                    # Define sentence-ending characters
        y = list(i)                                                        # Convert the current word into a list of character
        # Check if the word contains any sentence-ending character
        if a in y or b in y or c in y or d in y:
            empty_list1.append(i)                                          # add the word to the temporary
            c = "".join(empty_list1)                                       # Combine the words in the temp list into a sentence
            empty_list2.append(c)                                          # add the sentence to the final list
            empty_list1 = []                                               # reset the temp list for the next sentence
        else:
            empty_list1.append(i)                                          # continue adding words until punctuation
    with open(argv[2], "a") as s:                                          # write the result in append mode
        q = "#Sentences"
        s.write(f"{q:24}: {len(empty_list2)}\n")
    return len(empty_list2)

def number_sentences_return():
    with open(argv[1], "r") as f:
        list_text = f.read().split()                                        # for return to words_divide_sentences()
    empty_list1 = []
    empty_list2 = []
    for i in list_text:
        a, b, c, d = ".", "!", "?", "…"
        y = list(i)
        if a in y or b in y or c in y or d in y:
            empty_list1.append(i)
            c = "".join(empty_list1)
            empty_list2.append(c)
            empty_list1 = []
        else:
            empty_list1.append(i)
    return len(empty_list2)
#
def words_divide_sentences():
    x = number_words_return()                                              # call a function to get the total number of words
    y = number_sentences_return()                                          # call a function to get the total number of sentences
    with open(argv[2], "a") as s:                                          # write the result in append mode
        q = "#Words/#Sentences"
        s.write("%-24s: %.2f\n" % (q, x / y))

def number_everything():
    with open(argv[1], "r") as f:
        x = list(f)
        y = "".join(x)
    with open(argv[2], "a") as s:
        q = "#Characters"
        s.write(f"{q:24}: {len(y)}\n")

def number_something():
    with open(argv[1], "r") as f:
        list_text = f.read().split()
    empty_list1 = []
    empty_list2 = []
    for i in list_text:
        for punch in [".", ",", ";", ":", "?", "!", "(", ")", "…"]:
            i = i.replace(punch, "")
        empty_list1.append(i)
    empty_list2 = "".join(empty_list1)
    with open(argv[2], "a") as s:
        q = "#Characters (Just Words)"
        s.write(f"{q:24}: {len(empty_list2)}\n")

def shortest_word_or_word():
    with open(argv[1], "r") as f:
        list_text = f.read().split()
    empty_list1 = []
    empty_list2 = []
    for i in list_text:                                                     # remove punctuation
        for punch in [".", ",", ";", ":", "?", "!", "(", ")", "…"]:
            i = i.replace(punch, "")
        empty_list1.append(i)
    for i in empty_list1:                                                   # convert to lowercase
        empty_list2.append(i.lower())
    empty_list2.sort(key=len)                                               # sort words by length
    word_counts = Counter(empty_list2)                                      # count occurrences of each word
    shortest_length = min(len(word) for word in empty_list2)                # find the shortest word length
    shortest_words = [word for word, count in word_counts.items() if len(word) == shortest_length]        # get all the shortest words
    sorted_shortest_words = sorted(shortest_words, key=lambda word: (-word_counts[word], word))           # sort the shortest words by frequency (descending) and then alphabetically
    x = number_words_return()
    with open(argv[2], "a") as s:
        if len(sorted_shortest_words) == 1:
            word = sorted_shortest_words[0]
            frequency = word_counts[word] / x
            q = "The Shortest Word"
            s.write(f"{q:<24}: {word:<24} ({frequency:.4f})\n")
        else:
            q = "The Shortest Words"
            with open(argv[2], "a") as s:
                s.write(f"{q:<24}:\n")
                for i in sorted_shortest_words:
                    frequency = word_counts[i] / x
                    s.write(f"{i:<24} ({frequency:.4f})\n")

def lomgest_words_or_word():
    with open(argv[1], "r") as f:
        list_text = f.read().split()
    empty_list1 = []
    empty_list2 = []
    for i in list_text:                                                      # remove punctuation
        for punch in [".", ",", ";", ":", "?", "!", "(", ")", "…"]:
            i = i.replace(punch, "")
        empty_list1.append(i)
    for i in empty_list1:                                                    # convert to lowercase
        empty_list2.append(i.lower())
    empty_list2.sort(key=len)                                                # sort words by length
    word_counts = Counter(empty_list2)                                       # count occurrences of each word
    longest_lenght = max(len(word) for word in empty_list2)                  # find the longest word length
    longest_words = [word for word, count in word_counts.items() if len(word) == longest_lenght]         # get all the longest words
    sorted_longest_words = sorted(longest_words, key=lambda word: (-word_counts[word], word))            # sort the longest words by frequency (descending) and then alphabetically
    x = number_words_return()
    with open(argv[2], "a") as s:
        if len(sorted_longest_words) == 1:
            word = sorted_longest_words[0]
            frequency = word_counts[word] / x
            q = "The Longest Word"
            s.write(f"{q:<24}: {word:<24} ({frequency:.4f})\n")
        else:
            q = "The Longest Words"
            with open(argv[2], "a") as s:
                s.write(f"{q:<24}:\n")
                for i in sorted_longest_words:
                    frequency = word_counts[i] / x
                    s.write(f"{i:<24} ({frequency:.4f})\n")

def frequencies_words():
    with open(argv[1], "r") as f:
        list_text = f.read().split()
    empty_list1 = []
    empty_list2 = []
    for i in list_text:                                                       # remove punctuation
        for punch in [".", ",", ";", ":", "?", "!", "(", ")", "…"]:
            i = i.replace(punch, "")
        empty_list1.append(i)
    for i in empty_list1:                                                     # convert to lowercase
        empty_list2.append(i.lower())
    empty_list2.sort(key=len)                                                 # sort words by length
    word_counts = Counter(empty_list2)
    desired_words = [word for word, count in word_counts.items()]
    sorted_frequencies_words = sorted(desired_words, key=lambda word: (-word_counts[word], word))         # sort the words by frequency (descending) and then alphabetically
    x = number_words_return()
    with open(argv[2], "a") as s:
        q = "Words and Frequencies"
        s.write(f"{q:<24}:\n")
        for i in sorted_frequencies_words:
            frequency = word_counts[i] / x
            s.write(f"{i:<24} {frequency:.4f}\n")

def main():
    first_sentence()
    number_words()
    number_sentences()
    words_divide_sentences()
    number_everything()
    number_something()
    shortest_word_or_word()
    lomgest_words_or_word()
    frequencies_words()

if __name__ == "__main__":
    main()



































































































