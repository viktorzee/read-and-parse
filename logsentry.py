import re

# What a valid line looks like. Each (?P<name>...) captures one field.
pattern = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) LOGIN "
    r"user=(?P<user>\w+) ip=(?P<ip>[\d.]+) status=(?P<status>SUCCESS|FAILED)$"
)

records = []      # every valid line, as a dictionary
total = 0
malformed = 0

with open("sample_auth.log") as file:
    for line in file:
        line = line.strip()       # remove the newline at the end
        total += 1
        print(line)

        match = pattern.match(line)
        if match is None:         # line doesn't fit the pattern: count it, move on
            malformed += 1
            continue

        records.append(match.groupdict())

successful = 0
failed = 0
for record in records:
    if record["status"] == "SUCCESS":
        successful += 1
    else:
        failed += 1

print()
print("Total lines:      ", total)
print("Successful logins:", successful)
print("Failed logins:    ", failed)
print("Malformed lines:  ", malformed)
