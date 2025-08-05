# Q1 - reverse a given string
def reverse_string(input_string):
    return input_string[::-1]


# Q2 - find the most frequent number in a list
def most_frequent_number(nums):
    # First option
    # nums.sort()
    # return nums[len(nums)//2]

    # Second option
    frequency = {}
    for num in nums:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    max_count = 0
    most_freq = None
    for num, freq in frequency.items():
        if freq > max_count:
            max_count = freq
            most_freq = num
    return most_freq


# Q3 - check if a number is a prime number
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True


# Q4 - calculate the sum of the main diagonal of a square matrix
def sum_diagonal(matrix):
    result_sum = 0
    for i in range(len(matrix)):
        result_sum += matrix[i][i]
    return result_sum


# Q5 - sort words in a sentence in alphabetical order
def sort_words(sen):
    words = sen.split()
    words.sort()
    return ' '.join(words)


if __name__ == '__main__':
    # Test the methods
    print(reverse_string("hello"))
    numbers = [1, 2, 2, 3, 3, 3, 4]
    print(most_frequent_number(numbers))
    print(is_prime(7))
    print(sum_diagonal([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
    print(sort_words("machine learning is fun"))
