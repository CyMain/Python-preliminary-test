import psycopg
import os, random

# COLOR DATASET QUESTIONS
monday = ["GREEN", "YELLOW", "GREEN", "BROWN", "BLUE", "PINK", "BLUE", "YELLOW", "ORANGE", "CREAM", "ORANGE", "RED", "WHITE", "BLUE"," WHITE", "BLUE", "BLUE", "BLUE", "GREEN"]
tuesday = ["ARSH", "BROWN", "GREEN", "BROWN", "BLUE", "BLUE", "BLEW", "PINK", "PINK", "ORANGE", "ORANGE", "RED", "WHITE", "BLUE", "WHITE", "WHITE", "BLUE", "BLUE", "BLUE"]
wednesday = ["GREEN", "YELLOW", "GREEN", "BROWN", "BLUE", "PINK", "RED", "YELLOW", "ORANGE", "RED", "ORANGE", "RED", "BLUE", "BLUE", "WHITE", "BLUE", "BLUE", "WHITE", "WHITE"]
thursday = ["BLUE", "BLUE", "GREEN", "WHITE", "BLUE", "BROWN", "PINK", "YELLOW", "ORANGE", "CREAM", "ORANGE", "RED", "WHITE", "BLUE", "WHITE", "BLUE", "BLUE", "BLUE", "GREEN"]
friday = ["GREEN", "WHITE", "GREEN", "BROWN", "BLUE", "BLUE", "BLACK", "WHITE", "ORANGE", "RED", "RED", "RED", "WHITE", "BLUE", "WHITE", "BLUE", "BLUE", "BLUE", "WHITE"]

# Util functions
def get_all_colors(*args):
    # Extraction of all colors.
    all_colors = []
    for day in args:
        all_colors.extend(day)
    return all_colors

def get_all_colours_no_arg():
    all_colors = []
    for day in [monday, tuesday, wednesday, thursday, friday]:
        all_colors.extend(day)
    return all_colors

# Question functions below:
def get_mean(*args):
    return "\ncan't get mean of categorical data."

def get_mode(*args):
    all_colors = get_all_colors()

    # Getting each color.
    individual_clrs = []
    for color in all_colors:
        if color not in individual_clrs:
            individual_clrs.append(color)
    max_color = {
        "name":"none",
        "count": 0
    }
    for color in individual_clrs:
        color_count = all_colors.count(color)
        if color_count > max_color["count"]:
            max_color["name"] = color
            max_color["count"] = color_count
    return max_color["name"]

def get_median(*args):
    return "\n Also cannot get the median of categorical data."

def get_variance(*args):
    return "\n Cannot get variance of categorical data."

def get_probability(color):
    all_colors = get_all_colours_no_arg()
    color = color.upper()
    if color not in all_colors:
        return f"0% of getting {color}"
    prob =  all_colors.count(color) / len(all_colors)
    return f"{prob}% probability of getting {color}"

# 6. Save the colours and their frequencies in postgresql database
def save_colours_in_sql_db(*args):#TEST TS
    all_colors = get_all_colors(*args)
    freq_dict = {}

    # Getting each color.
    individual_clrs = []
    for color in all_colors:
        if color not in individual_clrs:
            individual_clrs.append(color)

    for color in individual_clrs:
        freq_dict[color] = all_colors.count(color)


    create_table_sql_command = """
    CREATE TABLE IF NOT EXISTS shirt_colours (
        color TEXT PRIMARY KEY,
        frequency INTEGER NOT NULL
    )
    """

    insert_sql = """
    INSERT INTO shirt_colours (color, frequency)
    VALUES (%s, %s)
    ON CONFLICT (color)
    DO UPDATE SET frequency = EXCLUDED.frequency
    """

    with psycopg.connect(
        dbname=os.getenv("PGDATABASE", "bincom_test"),
        user=os.getenv("PGUSER", "postgres"),
        password=os.getenv("PGPASSWORD", ""),
        host = os.getenv("PGHOST", "localhost"),
        port = os.getenv("PGPORT", "5432")
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(create_table_sql_command)
            rows = [(color.strip().upper(), freq) for color, freq in freq_dict.items()]
            cur.executemany(insert_sql, rows)

    print("saved.")


print("\n1. Which color of shirt is the mean color?\n", get_mean(monday, tuesday, wednesday, thursday, friday))
print("\n2. Which color is mostly worn throughout the week?\n ", get_mode(monday, tuesday, wednesday, thursday, friday))
print("\n3. Which color is the median?\n", get_median(monday, tuesday, wednesday, thursday, friday))
print("\n4. BONUS Get the variance of the colors\n", get_variance(monday, tuesday, wednesday, thursday, friday))
print("\n5. BONUS if a colour is chosen at random, what is the probability that the color is red?\n", get_probability("red"))
print("\n6. Save the colours and their frequencies in postgresql database\n")
save_colours_in_sql_db(monday, tuesday, wednesday, thursday, friday)



# THE OTHER QUESTIONS
# 7. BONUS write a recursive searching algorithm to search for a number entered by user in a list of numbers.
# INCOMPLETE!!!
def recursive_search_algorithm(num, nums, range_start=0, range_end=None):
    if num not in nums :
        return
    
    list_length = len(nums)

    if range_end is None:
        range_end = list_length - 1

    if range_start > range_end:
        return None

    if nums[range_start] == num:
        return {"num":num, "index":range_start}

    if range_start == range_end:
        return None

    mid = (range_start + range_end) // 2

    found = recursive_search_algorithm(num, nums, range_start+1, mid)
    if found is not None:
        return found

    return recursive_search_algorithm(num, nums, mid+1, range_end)

print(f"\nfeature no. 7: ", recursive_search_algorithm(1, [3, 1, 4, 6, 30, 4, 10]))


# 8. Write a program that generates random 4 digits number of 0s and 1s and convert the generated number to base 10.
def generate_random_digits():
    number = ""
    while len(number) < 4:
        number += str(random.randint(0, 1))
    return number

def convert_to_decimal(number):
    exp = len(number) - 1
    decimal = 0
    for num in number:
        decimal += int(num) ** exp
        exp -= 1
    print(f"converted {number} to {decimal}")
    return decimal

def question_eight():
    return convert_to_decimal(generate_random_digits())

print("\nfeature no. 8: ", question_eight())

# 9. Write a program to sum the first 50 fibonacci sequence.
def fifty_fibonnaci(first_num=0, second_num=1, curr_count=2, sum=1):
    print("curr_count:", curr_count)
    print("sum:", sum)
    if curr_count>=50:
        return sum
    next_num = first_num + second_num
    return fifty_fibonnaci(first_num=second_num, second_num= next_num, curr_count=curr_count+1, sum=sum+next_num)

def question_nine():
    print("\nsum of the first 50 in the fibonnaci sequence is: ", fifty_fibonnaci())

question_nine()