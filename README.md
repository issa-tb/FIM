File Integrity Monitoring represented in Python using cryptographic hashing and hexadecimal notation.


## Features:

  - Cryptographic hashing using SHA256 hash function with binary file reading
  - Continuous, automatic loop that constantly checks if the file has been tampered with
  - Timestamps to indicate precisely when the change to the file was made
  - Error handling in the case that the file is deleted/missing
  - Additional alerts for the specific cases when the file is deleted or added back
    

## Requirements:

  - Python 3
  - Only standard libraries are used, so no additional installs needed
    

## How to run:

  1. Clone or download the repository and open a terminal in the 'FIM' folder:
        '''bash
        git clone https://github.com/issa-tb/FIM.git
        cd FM
        '''
     
  2. Make sure Python 3 is installed:
        '''bash
        python --version
        '''

  3. Run the script:
        '''
        python s-fim.py
        '''

Now you can test it by modifying, deleting and re-adding the file to what alerts pop up.
Note: the alerts show only once per change, so a constant spam of alerts won't be produced every time the file is check for change.


## Future additions:

I hope to add multi-file functionality in the near future.
