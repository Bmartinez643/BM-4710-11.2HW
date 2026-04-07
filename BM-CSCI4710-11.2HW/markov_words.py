import random
import math
from collections import Counter


def makerule(data, context):
    rule = {}
    words = data.split()

    index = context

    for word in words[index:]:
        key = ' '.join(words[index - context:index])

        if key in rule:
            rule[key].append(word)
        else:
            rule[key] = [word]

        index += 1

    return rule


def countrules(rule):
    stats = {}

    for key in rule:
        stats[key] = Counter(rule[key])

    return stats


def highest_choice(counter_obj, temp):
    choices = counter_obj.most_common()

    if len(choices) == 0:
        return ""

    index = math.floor(temp * (len(choices) - 1))
    return choices[index][0]


def makestring(stats, length, temp):
    oldwords = random.choice(list(stats.keys())).split(' ')
    string = ' '.join(oldwords) + ' '

    for i in range(length):
        key = ' '.join(oldwords)

        if key not in stats:
            break

        newword = highest_choice(stats[key], temp)
        string += newword + ' '

        oldwords = oldwords[1:] + [newword]

    return string


print("Markov Text Generator")

again = "y"

while again == "y":
    data = ""

    num_files = int(input("How many text files do you want to combine? "))

    for i in range(num_files):
        filename = input("Enter file name: ")

        file = open(filename, "r", encoding="utf8")
        data += file.read() + " "
        file.close()

    window = int(input("Enter window size: "))
    temp = float(input("Enter temperature from 0.0 to 1.0: "))
    length = int(input("How many words do you want to generate? "))

    rule = makerule(data, window)
    stats = countrules(rule)
    result = makestring(stats, length, temp)

    print("\nGenerated Text:\n")
    print(result)
    print()

    again = input("Do you want to run it again? (y/n): ").lower()