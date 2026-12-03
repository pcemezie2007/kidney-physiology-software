Data Storage Design



1\. Introduction



The Kidney Physiology Learning System uses a simple file-based approach to data storage. A conventional relational database management system (such as MySQL or SQLite) was not required because the application has a limited data-storage requirement.



2\. Data Storage Method



The application uses a JSON (JavaScript Object Notation) file to store the user's most recent quiz result.



The file is named latest\_result.json and is located in the source code directory.



JSON was selected because it is lightweight, human-readable, easy to process using Python, and suitable for storing structured information.



3\. Data Stored



The application stores the latest quiz result, including the relevant score information. The file is updated when a new quiz result is saved.



Only the latest result is retained; the application does not maintain a comprehensive history of previous quiz attempts.



4\. Data Access and Management



Python's built-in JSON functionality is used to read and write the quiz-result data. This avoids the need to install or configure a separate database management system.



5\. Design Rationale



The file-based approach was selected because it:



Meets the application's limited data-storage requirements.



Reduces implementation complexity.



Avoids unnecessary database configuration.



Provides a straightforward way to save and retrieve quiz results.



6\. Limitations



The current design does not support multiple user accounts, concurrent database transactions, or long-term storage of multiple quiz attempts. These features could be considered in future versions if the application is expanded.

