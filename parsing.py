def parse_config(filepath):
	config = {}

	with open(filepath) as file:
		for line in file:
			line = line.strip()
			if line == "" or line.startswith("#"):
				continue
			key, value = line.split("=")
			config[key] = value

	return config