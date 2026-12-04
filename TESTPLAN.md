No. | Test                       | Data    | Input                  | Expected                             | Actual                                    |
1.) | Update file                | Normal  | 1,100,Fast charger,10,6,2 | Fast charger 100                  | Fast charger 100                          |
2.) | Invalid option             | Invalid | 7                         | "Enter valid option"              | "Enter valid option"                      | 
3.) | Invalid wattage            | Invalid | 1,-100                    | "Wattage is invalid"              | "Wattage is invalid"                      |
4.) | Search                     | Normal  | 4, Fast charger           | "Found: Fast charger"             | "Found: Fast charger"                     |
5.) | Total consumption          | Normal  | 3                         | "1KWH" "with 2.40KWH used per day"| "1KWH"  "1KWH" "with 2.40KWH used per day"|
6.) | Search without caps        | Normal  | 4, fast charger           | "Found: Fast charger"             | "Found: Fast charger"                     |
7.) | Invalid pricees            | Invalid | 5, 0                      | "Invalid input"                   | "Invalid input"                           |
8.) | Valid price                | Normal  | 5, 10                     | "Rs10 in total"  "Rs24 per day"   | "Rs10 in total"  "Rs24 per day"           |
9.) | Search non-existent file   | Normal  | 4, er                     | "No matching appliences found"    | "No matching appliences found"            |
10.)| Exit                       | Normal  | 6                         | ""Saving and Exiting"             | "Saving and Exting"                       |