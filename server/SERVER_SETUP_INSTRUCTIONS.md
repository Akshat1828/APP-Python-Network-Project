# Server Setup Manual - Step-by-Step Guide

**Goal:** Set up a file server that receives requests from clients and sends PDF files back to them.

Follow these steps **in order** to get your server working.

---

## 📋 Step-by-Step Instructions

### STEP 1: Clone the Project from Git

**What to do:**
- Open VS Code
- Press **Ctrl + Shift + P** to open Command Palette
- Type: **Git: Clone**
- Paste your Git repository URL
- Choose where to save the project on your computer
- Click "Open" when it asks to open the cloned repository

**OR use the terminal:**
```powershell
git clone [YOUR-GIT-REPO-URL]
cd "APP Python Network Project\server"
code ..
```

**✅ This will download all the project files to your computer**

**IMPORTANT:** Make sure to navigate to the `server` folder after cloning!

---

### STEP 2: Open Terminal in VS Code

**What to do:**
- At the top menu, click: **Terminal → New Terminal**
- Or press: **Ctrl + `** (backtick key)
- A terminal window will open at the bottom of VS Code

**✅ Good news:** VS Code automatically opens the terminal in your project folder!

---

### STEP 3: Navigate to Server Folder

**Type this command:**
```powershell
cd server
```

**Then verify you're in the server folder:**
```powershell
pwd
```

**You should see:** The path ending with `\server`
```
Path
----
C:\Users\YourName\Documents\APP Python Network Project\server
```
(Your path will be different - that's OK!)

**✅ You're in the right place!** If you see the `\server` at the end, continue to Step 4.

---

### STEP 4: Verify You're in the Server Folder

### STEP 4: Verify You're in the Server Folder

**Type this command to check what files are here:**
```powershell
dir
```

**You should see:**
- server.py
- setup_server_files.ps1
- SERVER_SETUP_INSTRUCTIONS.md

**✅ Perfect!** If you see these files, continue to Step 5.

---

### STEP 5: Create Folders for PDF Files

**Type this command and press Enter:**
```powershell
.\setup_server_files.ps1
```

**What happens:**
- A script will run and create folders
- It will ask: "Do you want to create empty PDF files for testing? (y/n)"
- **Type `y` and press Enter**

**What this creates:**
```
server_files/
├── 21CSC210J/
├── 21CSC202J/
├── 21CSC203P/
├── 21CSC201T/
├── 21MAB210T/
├── 21DSC210P/
└── 21LEM201T/
```

Each folder will have 6 PDF files:
- syllabus.pdf
- notes_unit1.pdf
- notes_unit2.pdf
- notes_unit3.pdf
- notes_unit4.pdf
- notes_unit5.pdf

---

### STEP 6: Verify the Folders Were Created

**Type this command to check:**
```powershell
dir server_files\21CSC210J
```

**You should see:** A list of 6 PDF files

**If you don't see the files:** Go back to Step 5 and run the setup script again.

---

### STEP 7: Find Your Server's IP Address

**Type this command:**
```powershell
ipconfig
```

**What to look for:**
- Scroll through the results
- Find "IPv4 Address" (usually under "Wireless LAN adapter Wi-Fi" or "Ethernet adapter")
- It will look like: `192.168.x.x` or `10.0.x.x`

**IMPORTANT:** Write down YOUR IP address - clients will need it!

**Example of what you might see:**
```
Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . :
   IPv4 Address. . . . . . . . . . . : 192.168.1.100
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.1.1
```

In this example, the server's IP is: **192.168.1.100**

**Your IP will be different!** Write down whatever YOUR "IPv4 Address" shows.

**Special case:** If testing on the same computer, use `127.0.0.1`

---

### STEP 8: Verify Python is Installed

**Type this command:**
```powershell
python --version
```

**You should see:** Something like `Python 3.9.0` or `Python 3.10.5`

**✅ If you see a Python version, you're good to go!**

---

### STEP 9: (Optional) Install PDF Viewer Extension

**What to do:**
- Press **Ctrl + Shift + X** to open Extensions
- Search for: **vscode-pdf**
- Click **Install** on the "vscode-pdf" extension by tomoki1207
- This lets you view PDF files directly in VS Code

**Or install via command:**
- Press **Ctrl + Shift + P**
- Type: **Extensions: Install Extensions**
- Search for **vscode-pdf** and install

**Why this is useful:**
- You can preview the PDFs you're serving without leaving VS Code
- Quickly check if files are correct before clients download them

---

### STEP 10: Start the Server

**Type this command:**

```powershell
python server.py
```

**What you should see:**
```
Server is listening on 0.0.0.0:65432...
Serving files from: [YOUR PROJECT PATH]\server\server_files
Waiting for connections...
```

**✅ SUCCESS!** Your server is now running and waiting for clients!

---

### STEP 11: Keep the Server Running

**IMPORTANT:**
- **DO NOT close this window!**
- Keep it open while clients connect
- You'll see messages when clients connect and download files

**To stop the server later:** Press `Ctrl + C`

---

## 🎉 Your Server is Ready!

**What happens next:**

1. **Client sends a request:** 
   - Example: "I want 21CSC210J unit1 notes"
   - Format: `21CSC210J|unit1` (case doesn't matter - can also type `21csc210j|unit1`)

2. **Server receives the request:**
   - You'll see: `Received request: 21csc210j|unit1 from ('192.168.1.50', 54321)`

3. **Server finds the file:**
   - Looks in: `server_files/21CSC210J/notes_unit1.pdf`
   - You'll see: `Looking for file: server_files\21CSC210J\notes_unit1.pdf`

4. **Server sends the PDF:**
   - Sends file size first
   - Waits for client to say "OK"
   - Sends the file in chunks
   - You'll see: `File sent successfully: 12345 bytes`

5. **Connection closes:**
   - You'll see: `Connection closed with ('192.168.1.50', 54321)`

---

## � Information to Give to Clients

**Tell your clients:**

```
The server is ready! Here's how to connect:

Server IP Address: [YOUR IP FROM STEP 6]
Port: 65432

To download files:
1. Clone the same Git repository
2. Navigate to the client folder: cd "APP Python Network Project\client"
3. Open client_gui.py in VS Code
4. Find line 15 that says: HOST = '192.168.1.5'
5. Change it to: HOST = '[YOUR SERVER IP ADDRESS]'
6. Save the file
7. Open terminal in VS Code (Ctrl + `)
8. Run: python client_gui.py
9. Enter subject code (e.g., 21CSC210J, 21MAB210T, etc. - case doesn't matter)
10. Select document type (syllabus, unit1, unit2, etc.)
11. Click "Download File"
```

---

## ❌ Common Problems and Solutions

### Problem 1: "Address already in use"
**What it means:** Port 65432 is being used by another program
**Solution:** 
- Wait 1 minute and try again
- OR close other programs and try again

---

### Problem 2: Client says "Connection refused"
**What to check:**
1. Is the server running? (You should see "Waiting for connections...")
2. Did you give the client the correct IP address?
3. Is Windows Firewall blocking it?
   - If asked "Allow Python through firewall?" → Click "Yes"

---

### Problem 3: Client says "File not found"
**What to check:**
1. Did you run the setup script in Step 5?
2. Do the folders exist? Check with: `dir server_files`
3. Are the PDF files there? Check with: `dir server_files\21CSC210J`
4. Did the client enter a valid subject code? Valid codes:
   - 21CSC210J, 21CSC202J, 21CSC203P, 21CSC201T, 21MAB210T, 21DSC210P, 21LEM201T

---

## ✅ Quick Checklist

Copy this and check off each step as you complete it:

```
☐ Step 1: Cloned project from Git
☐ Step 2: Opened terminal in VS Code (Ctrl + `)
☐ Step 3: Navigated to server folder (cd server)
☐ Step 4: Verified I'm in server folder (has server.py)
☐ Step 5: Ran setup script (created folders and PDFs)
☐ Step 6: Verified files exist
☐ Step 7: Found my IP address: _______________
☐ Step 8: Checked Python is installed
☐ Step 9: (Optional) Installed vscode-pdf extension
☐ Step 10: Started the server
☐ Step 11: Server is running (don't close VS Code!)

Server Status: _______________
Date/Time Started: _______________
```

---

## 🎯 Example of What You'll See

**When you start the server:**
```
Server is listening on 0.0.0.0:65432...
Serving files from: C:\Users\YourName\Documents\APP Python Network Project\server\server_files
Waiting for connections...
```
(Your path will be different based on where you cloned the project)

**When a client connects and downloads:**
```
Connected by ('192.168.1.75', 52341)
Received request: 21csc210j|unit1 from ('192.168.1.75', 52341)
Looking for file: server_files\21CSC210J\notes_unit1.pdf
File size: 8192 bytes
Received confirmation: OK
File sent successfully: 8192 bytes
Connection closed with ('192.168.1.75', 52341)
```

**This means:**
- A client at IP 192.168.1.75 connected
- They requested 21csc210j unit1 notes (typed in lowercase)
- Server found the correct folder (21CSC210J) and sent the file successfully
- Connection closed cleanly

---

## 🎉 You're Done!

Your server is now running and ready to send PDF files to clients!

**Remember:**
- Keep the VS Code terminal window open
- The server will automatically handle multiple clients
- Each client download will show in the logs
- Press `Ctrl + C` in the terminal to stop the server when done

**Share with clients:**
- Your server IP address from Step 6
- The Git repository URL (so they can clone the client code)
- Tell them to update the HOST address in client_gui.py
