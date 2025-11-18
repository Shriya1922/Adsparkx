## Overview
This is a simple **Python-based support chatbot** that interacts with users and provides replies based on the type of message they send. The chatbot can recognize **frustrated users, technical questions, business-related queries, and requests for human assistance**, and responds accordingly.

---

## Features
- Detects **empty messages** and asks the user to type something.  
- Handles **frustrated users** by acknowledging their issues.  
- Provides guidance for **technical problems** (like API errors or server issues).  
- Responds to **business-related inquiries**.  
- Transfers **unsolved issues to a human agent** when requested.  
- Provides a **default response** encouraging users to describe their problem if none of the conditions match.  
- **Continuous chat** until the user types `exit`.  

---

## How It Works

### 1. `chatbot_reply(message)` Function
This function processes the user input:  
1. Converts the message to **lowercase** for easier comparison.  
2. Checks for **keywords** in the message to identify the type of query.  
3. Returns an appropriate response based on detected keywords.

### 2. `chatbot()` Function
This function runs the interactive chat loop.  
- Greets the user.  
- Continuously takes input from the user.  
- Calls `chatbot_reply()` to get the bot’s response.  
- Stops when the user types `exit`.  

---

## How to Run
1. Install **Python 3.x** from [python.org](https://www.python.org/downloads/).  
2. Save the chatbot code in a file named `chatbot.py`.  
3. Open a terminal and navigate to the folder containing `chatbot.py`.  
4. Run the chatbot using.

```bash
python chatbot.py
