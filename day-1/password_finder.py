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

		if action[0] == "L":
			move = -1 * int(action[1:])%100
		else:
			move = 1 * int(action[1:])%100
		value = value + move
		if value % 100 == 0:
			zero_count += 1
	return zero_count

if __name__ == "__main__":
	input_list = read_file_into_list(sys.argv[1])
	print(find_zero(input_list))
