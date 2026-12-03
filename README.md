**Kidney Physiology Learning System**





**1. Project Overview**



The Kidney Physiology Learning System is an educational software application developed using Python to support the teaching and learning of fundamental kidney physiology concepts.



The system provides two interfaces:



Command-Line Interface (CLI): Allows users to access learning materials and assessment features through a text-based menu.



Graphical User Interface (GUI): Provides a user-friendly graphical environment with lesson illustrations and interactive learning features.



The application covers three main topics:



**Functions of the Kidneys**



**Glomerular Filtration**



**Tubular Reabsorption and Secretion**



It also provides a topic-search facility, a ten-question multiple-choice quiz and a feature for viewing the latest saved quiz result.





**2. System Requirements**



To run the application, the following are required:



Operating System: Windows 10 or Windows 11.



Python: Python 3.13 or a compatible version.



Required Python libraries:



Pillow



pyttsx3



The application also uses Python standard libraries, including Tkinter and JSON.





**3. Installation**



Step 1: Install Python



Download and install Python from the official website:



https://www.python.org/downloads/



During installation on Windows, ensure that the option to add Python to PATH is selected.



Step 2: Install the Required Libraries



Open PowerShell or Windows Terminal and enter:



python -m pip install Pillow pyttsx3



Press Enter and wait for the installation to complete.





**4. Project Folder Structure**



The project files are organised as follows:



Kidney\_Physiology\_Learning\_System/

│

└── 04\_Source\_Code/

&#x20;   │

&#x20;   ├── cli.py

&#x20;   ├── main.py

&#x20;   ├── core.py

&#x20;   ├── images/

&#x20;   │

&#x20;   └── latest\_result.json



Description of files and folders:



cli.py: Contains the command-line application.



main.py: Launches the graphical application.



core.py: Contains shared learning content and quiz data.



images/: Stores the illustrations used in the GUI lessons.



latest\_result.json: Stores the latest quiz result.



The images folder should remain in the same directory as the application source files to ensure that the GUI can locate and display the lesson illustrations.



The latest\_result.json file is created or updated when a quiz result is saved.





**5. Running the Application**



Both application interfaces can be launched from the 04\_Source\_Code directory.



5.1 Running the Command-Line Application (CLI)



Open File Explorer.



Navigate to the project folder.



Open the 04\_Source\_Code folder.



Right-click an empty space inside the folder.



Select Open in Terminal or Open PowerShell window here.



Enter the following command:



python cli.py



Press Enter to launch the CLI application.



The main menu will appear in the terminal window.



5.2 Running the Graphical Application (GUI)



Follow the same steps used to open the project directory and launch PowerShell or Terminal.



Enter the following command:



python main.py



Press Enter to open the graphical application in a separate window.





**6. Main Application Features**



The Kidney Physiology Learning System provides the following features:



Learning Modules: Three lessons covering fundamental kidney physiology.



Topic Search: Enables users to search for relevant learning content.



Multiple-Choice Quiz: A ten-question assessment to test users' understanding.



Quiz Result Storage: Saves the latest quiz result for subsequent viewing.



Graphical Illustrations: Displays relevant images alongside lesson content in the GUI.



Text-to-Speech: Provides optional audio narration where supported.





**7. Important Notes**



Ensure that Python and the required third-party libraries are installed before running the application.



Run the commands from the 04\_Source\_Code directory.



Do not move or rename the images folder, as this may prevent the GUI from displaying its illustrations.



The latest quiz result is stored in latest\_result.json and is updated when a new result is saved.





**8. Author and Project Information**



**Author: Dr. Paulinus Chukwuemeka Emezie**



Project: Kidney Physiology Learning System



Programming Language: Python



Application Interfaces: Command-Line Interface (CLI) and Graphical User Interface (GUI)



Purpose: Educational software for teaching and learning kidney physiology.

