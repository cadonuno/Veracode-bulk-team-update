# Veracode-bulk-team-update
This script allows you to easily assign a team to a list of users.

# Inputs:
The script reads a file with a list of e-mails, one per line. After reading the file, it will prompt you to select the team you want to assign to the users.

# Output:
Users that weren't updated will be logged at the end to assist on debugging.

# Running the script:
Make sure to install the requirements: 

    pip install -r requiremenets.txt

After that, you can run the file with Python:

    py update-users.py