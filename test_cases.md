# Test Cases

| ID | Test | Expected result |
|---|---|---|
| TC01 | Launch the program | GUI opens with an empty 3 x 3 board |
| TC02 | Start Two Players | X is prompted first |
| TC03 | Click one empty cell | X appears in the selected cell |
| TC04 | Select an occupied cell | Existing symbol remains unchanged |
| TC05 | Complete a row with X | Player X wins |
| TC06 | Complete a diagonal with O | Player O wins |
| TC07 | Fill board without a winning line | Draw message appears |
| TC08 | Click Reset Game | Board clears and mode selection is required |
| TC09 | Start Play vs Computer | Human plays X and computer plays O |
| TC10 | Computer can win in one move | Computer takes the winning position |
| TC11 | Human has an immediate winning threat | Computer blocks that position |
