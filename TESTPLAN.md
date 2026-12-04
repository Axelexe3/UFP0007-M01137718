No. | Test               | Data    | Input                  | Expected              | Actual                |
1.) | Update file        | Normal  | 1,100,Fast charger,10,5,2 | Fast charger 100      | Fast charger 100      |
2.) | Invalid option     | Invalid | 6                         | "Enter valid option"  | "Enter valid option"  |
3.) | Invalid wattage    | Invalid | 1,-100                    | "Wattage is invalid"  | "Wattage is invalid"  |
4.) | Search             | Normal  | 4, Fast charger           | "Found: Fast charger" | "Found: Fast charger" |
5.) | Total consumption  | Normal  | 3                         | "1000 WH"             | "1000 WH"             |
6.) | Search without caps| Normal  | 4, fast charger           | "Found: Fast charger" | "Found: Fast charger" |
7.) | 