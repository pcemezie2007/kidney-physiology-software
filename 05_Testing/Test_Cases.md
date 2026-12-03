Kidney Physiology Learning System – Test Cases
| Test ID | Application | Feature | Test action | Expected result | Actual result | Status |
|--------|--------|--------|--------|--------|--------|--------|
| TC01 | CLI | Main menu | Run the application | Five menu options are displayed | Five options displayed | Pass |
| TC02 | CLI | Read lessons | Select Read Lessons | Three lessons are displayed | Three lessons displayed | Pass |
| TC03 | CLI | Search | Search for glomerulus | Matching lesson content is displayed | Matching content displayed | Pass |
| TC04 | CLI | Search validation | Search for rice | No matching topic message appears | No matching topic message displayed | Pass |
| TC05 | CLI | Quiz | Complete all ten questions | Questions and answer options are displayed | Quiz completed successfully | Pass |
| TC06 | CLI | Quiz feedback | Submit correct and incorrect answers | Feedback and explanations are displayed | Feedback and explanations displayed | Pass |
| TC07 | CLI | Quiz result | Complete the quiz | Score and answer review are displayed | Score and answer review displayed | Pass |
| TC08 | CLI | File handling | Complete a quiz | Results are saved in JSON format | Results saved successfully | Pass |
| TC09 | CLI | Latest result | Select View Latest Quiz Result | Saved result is displayed | Saved result displayed | Pass |
| TC10 | GUI | Read lessons | Open each lesson | Lesson text and relevant images appear | All three lessons and nine images displayed | Pass |
| TC11 | GUI | Search | Search for glomerulus | Relevant lesson content is displayed | Search works correctly | Pass |
| TC12 | GUI | Quiz | Complete the quiz | Questions, feedback and explanations appear | Quiz works correctly | Pass |
| TC13 | GUI | Latest result | Open latest quiz result | Saved quiz result is displayed | Result displayed | Pass |
| TC14 | GUI | Voice narration | Start and stop narration | Voice starts and stops appropriately | Both controls work | Pass |
| TC15 | GUI | Main menu | Test the five main buttons | Each button opens its corresponding feature | All five buttons work | Pass |