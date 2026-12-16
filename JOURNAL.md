12/12 - Getting errors when entering in characters or symbols instead of numbers and floats in prompts - Fixed this by using try and except in get_valid_amount instead of if and else

12/12 - Getting to long decimals when changing transaction ammounts - Fixed this by rounding the floats to 2 decimal places

12/13 - Neeeded a placeholder for empty transactions in matrix - Fixed this by using [0.0] x 12 

12/13 - Didnt know what recrussive binary search was - Looked up the concept on google and then implemented it using the concept

12/13 - Fixed the padding for matrix - Used 15 for header and 12 for months 

12/13 - Changed refund tollerance from 0.00 to less then equal to 0.001 so it accounts for rounding - abs(total) <= 0.01

12/13 - Messy output - Fixed by adding \n and spacing 