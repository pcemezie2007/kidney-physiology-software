Kidney Physiology Learning System



1\. Project Overview



The Kidney Physiology Learning System is an educational software application developed using Python to support the teaching and learning of fundamental kidney physiology concepts.



The application provides two interfaces:



Command-Line Interface (CLI): Allows users to access lessons, search learning content and complete quizzes through a text-based menu.



Graphical User Interface (GUI): Provides a graphical learning environment with illustrated lessons, interactive features and optional text-to-speech narration.



The system covers three main areas of kidney physiology:



Functions of the Kidneys



Glomerular Filtration



Tubular Reabsorption and Secretion



It also includes a topic-search facility, a ten-question multiple-choice quiz and a facility for viewing the latest saved quiz result.



2\. Main Features



Three structured kidney physiology learning modules.



Command-line and graphical user interfaces.



Topic-search functionality.



Ten-question multiple-choice quiz.



Storage and retrieval of the latest quiz result.



Illustrated GUI lessons using relevant educational images.



Optional text-to-speech narration in the GUI.



3\. System Requirements



Hardware and Software



Operating System: Windows 10 or Windows 11.



Python: Python 3.13 or a compatible version.



Internet connection: Required for downloading Python and the third-party libraries during installation; not normally required to run the application.



Python Libraries



The GUI requires:



Pillow



pyttsx3



The application also uses Python standard libraries, including:



tkinter



json



os



threading



The CLI uses Python standard libraries and the shared core.py module.



4\. Project Folder Structure



The project is organised into the following directories:



Kidney\_Physiology\_Learning\_Platform/

│

├── 01\_Requirements/

├── 02\_System\_Design/

├── 03\_Database\_Design/

│

├── 04\_Source\_Code/

│   ├── cli.py

│   ├── main.py

│   ├── kidney\_physiology.py

│   ├── core.py

│   ├── latest\_result.json

│   ├── latest\_result\_old.json.json

│   │

│   └── images/

│       ├── lesson1\_kidney\_functions.png

│       ├── lesson1\_kidney\_functions\_2.png

│       ├── lesson1\_kidney\_functions\_3.png

│       ├── lesson2\_glomerular\_filtration.png

│       ├── lesson2\_glomerular\_filtration\_2.png

│       ├── lesson2\_glomerular\_filtration\_3.png

│       ├── lesson3\_tubular\_reabsorption\_secretion.png

│       ├── lesson3\_tubular\_reabsorption\_secretion\_2.png

│       └── lesson3\_tubular\_reabsorption\_secretion\_3.png

│

├── 05\_Testing/

│

├── .gitignore

├── requirements.txt

├── README.md

└── Demo\_video.mp4



Description of Important Files



File or folder



Description



cli.py



Contains the command-line application.



main.py



Launches the graphical application.



core.py



Contains shared learning content and quiz data.



images/



Stores illustrations used in the GUI lessons.



latest\_result.json



Stores the latest quiz result.



05\_Testing/



Contains testing documentation.



The images folder must remain in the same directory as the application source files to allow the GUI to locate its illustrations.



5\. Installation Instructions



Step 1: Install Python



Download Python from the official website:



https://www.python.org/downloads/



During installation on Windows, select the option to add Python to PATH.



Step 2: Download the Project



Clone the GitHub repository using:



git clone https://github.com/pcemezie2007/kidney-physiology-software.git



Alternatively, download the repository as a ZIP file from GitHub and extract it to your preferred location.



Step 3: Install Required Libraries



Open PowerShell or Windows Terminal in the project directory and enter:



python -m pip install -r requirements.txt



Wait for the installation to complete.



6\. Running the Applications



Both applications are launched from the 04\_Source\_Code directory.



6.1 Command-Line Interface (CLI)



Open the project folder.



Navigate to 04\_Source\_Code.



Open PowerShell or Windows Terminal in that folder.



Enter:



python cli.py



Press Enter to launch the application.



The main menu will appear in the terminal window. Follow the displayed menu options to access lessons, search topics and complete the quiz.



6.2 Graphical User Interface (GUI)



Open the project folder.



Navigate to 04\_Source\_Code.



Open PowerShell or Windows Terminal in that folder.



Enter:



python main.py



Press Enter to launch the graphical application.



The GUI provides access to the learning modules, illustrations, topic search, quiz and optional audio narration.



7\. Using the Application



Learning Modules



Select a lesson to explore the corresponding kidney physiology topic.



Topic Search



Use the search feature to find relevant learning content within the application.



Multiple-Choice Quiz



Complete the ten-question quiz to assess understanding of the learning materials.



Quiz Results



The application saves the latest quiz result in latest\_result.json, allowing the user to view the most recently saved result.



Text-to-Speech



The GUI includes optional audio narration using the pyttsx3 library.



8\. Important Notes and Troubleshooting



Ensure Python is installed and accessible from PowerShell.



Install Pillow and pyttsx3 before launching the GUI.



Run the application commands from the 04\_Source\_Code directory.



Keep the images folder in its original location.



If the GUI cannot display images, check that the image files are present in the images folder.



If audio narration does not work, check the pyttsx3 installation and Windows speech support.



The latest quiz result is stored in latest\_result.json and is updated when a new result is saved.



9\. Author and Project Information



Project: Kidney Physiology Learning System



Programming Language: Python



Application Interfaces: Command-Line Interface (CLI) and Graphical User Interface (GUI)



Purpose: Educational software for teaching and learning kidney physiology.



10\. Generative AI Acknowledgement



Generative AI (ChatGPT, OpenAI, https://chatgpt.com/) was used to assist with the organisation, editing and improvement of this README file, including the presentation of installation instructions, project structure and user guidance. The project implementation and technical report are Assessment 1 work and are subject to the separate Assessment 1 rules on permitted GenAI use.

