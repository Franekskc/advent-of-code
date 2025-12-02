import re

with open("data.txt", "r+") as file:
    data = file.read().splitlines()

cal_values = []
for line in data:
    tmp = []
    while re.search("one", line) or re.search("two", line) or re.search("three",
    line) or re.search("four", line) or re.search("five", line) or re.search("six",
    line) or re.search("seven", line) or re.search("eight", line) or re.search("nine", line):
        min_index = float('inf')
        number = None
        number_text = None
        if re.search("one",line) and re.search("one",line).span()[0] < min_index:
            min_index = re.search("one",line).span()[0]
            number = '1'
            number_text = "one"
        if re.search("two",line) and re.search("two",line).span()[0] < min_index:
            min_index = re.search("two",line).span()[0]
            number = '2'
            number_text = "two"
        if re.search("three",line) and re.search("three",line).span()[0] < min_index:
            min_index = re.search("three",line).span()[0]
            number = '3'
            number_text = "three"
        if re.search("four",line) and re.search("four",line).span()[0] < min_index:
            min_index = re.search("four",line).span()[0]
            number = '4'
            number_text = "four"
        if re.search("five",line) and re.search("five",line).span()[0] < min_index:
            min_index = re.search("five",line).span()[0]
            number = '5'
            number_text = "five"
        if re.search("six",line) and re.search("six",line).span()[0] < min_index:
            min_index = re.search("six",line).span()[0]
            number = '6'
            number_text = "six"
        if re.search("seven",line) and re.search("seven",line).span()[0] < min_index:
            min_index = re.search("seven",line).span()[0]
            number = '7'
            number_text = "seven"
        if re.search("eight",line) and re.search("eight",line).span()[0] < min_index:
            min_index = re.search("eight",line).span()[0]
            number = '8'
            number_text = "eight"
        if re.search("nine",line) and re.search("nine",line).span()[0] < min_index:
            min_index = re.search("nine",line).span()[0]
            number = '9'
            number_text = "nine"

        line = re.sub(number_text, number, line)

    for letter in line:
        if '0' <= letter <= '9':
            tmp.append(int(letter))
    cal_values.append(tmp[0] * 10 + tmp[-1])


print(sum(cal_values))

print(re.search("one" and "two", "onetwo").span()[0])