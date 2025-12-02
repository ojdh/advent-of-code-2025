import sys

def read_file_into_list(file_name):
	with open(file_name) as f:
		list_of_lines = f.readlines()
	return list_of_lines

def find_zero(input_list):
	zero_count = 0
	value = 50
	for each_action in input_list:
		action = each_action.strip()
		value += int(action[1:]) * (-1 if action[0] == "L" else 1)
		zero_count += 1 if value%100 == 0 else 0
	return zero_count

if __name__ == "__main__":
	input_list = read_file_into_list(sys.argv[1])
	print(find_zero(input_list))
