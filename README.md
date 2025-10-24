# Multi-Client File Server Project

A Python-based client-server application demonstrating networking, multi-processing, GUI development, and event handling.

## Project Overview

This project consists of:
1. **Server (`server.py`)**: A concurrent TCP server using multi-processing to handle multiple clients
2. **Client (`client_gui.py`)**: A GUI application built with Tkinter for downloading files from the server

## Features

- **TCP Socket Communication**: Client-server communication using TCP protocol
- **Multi-Processing**: Server handles multiple clients concurrently using separate processes
- **GUI Interface**: User-friendly Tkinter-based client with dropdown menus and status updates
- **Event-Driven Programming**: Button clicks trigger download events
- **Threading**: Client uses separate threads to prevent GUI freezing during downloads
- **File Transfer**: Binary file transfer with chunked reading/writing

## Project Structure

```
APP Python Network Project/
├── server.py           # Multi-processing server
├── client_gui.py       # GUI client application
├── server_files/       # Server's file database (create this)
│   └── [subject_code]/ # Folders for each subject
│       └── *.pdf       # PDF files
├── client_downloads/   # Downloaded files (created automatically)
└── README.md          # This file
```

## Setup Instructions

### 1. Create Server File Structure

Create the following directory structure with sample PDF files:

```
server_files/
├── CS101/
│   ├── syllabus.pdf
│   ├── notes_unit1.pdf
│   ├── notes_unit2.pdf
│   ├── notes_unit3.pdf
│   ├── notes_unit4.pdf
│   └── notes_unit5.pdf
├── MATH201/
│   ├── syllabus.pdf
│   └── notes_unit1.pdf
└── PHY301/
    ├── syllabus.pdf
    └── notes_unit1.pdf
```

**Quick Setup Command (PowerShell):**
```powershell
# Create server_files directory structure
mkdir server_files\CS101
mkdir server_files\MATH201
mkdir server_files\PHY301

# You'll need to add actual PDF files to these directories
# For testing, you can create dummy PDF files or copy existing PDFs
```

### 2. Configure the Client

Edit `client_gui.py` and change the `HOST` variable to your server's IP address:

```python
HOST = '192.168.1.5'  # Change this to your server's IP
```

**To find your server's IP address:**
- **Windows**: Run `ipconfig` in PowerShell
- **Linux/Mac**: Run `ifconfig` or `ip addr`

### 3. Install Required Packages

No additional packages needed! All modules are part of Python's standard library:
- `socket` - Network communication
- `os` - File operations
- `multiprocessing` - Concurrent server processing
- `threading` - Client threading
- `tkinter` - GUI interface

## How to Run

### Step 1: Start the Server

Open a terminal/PowerShell window and run:

```powershell
cd "e:\Programs\APP Python Network Project"
python server.py
```

You should see:
```
Server is listening on 0.0.0.0:65432...
Serving files from: e:\Programs\APP Python Network Project\server_files
Waiting for connections...
```

### Step 2: Run the Client

Open another terminal/PowerShell window and run:

```powershell
cd "e:\Programs\APP Python Network Project"
python client_gui.py
```

A GUI window will appear with:
- Subject Code input field
- Document Type dropdown
- Download File button
- Status display

### Step 3: Download Files

1. Enter a subject code (e.g., `CS101`)
2. Select a document type from the dropdown (e.g., `unit1`)
3. Click "Download File"
4. The file will be downloaded to the `client_downloads` folder

## Protocol Details

### Request Format
```
subject_code|doc_type
```
Example: `CS101|unit1`

### Server Response
1. **If file exists**: Sends file size as string, waits for 'OK', then sends file data
2. **If error**: Sends error message starting with "ERROR:"

### File Mapping
```python
{
    "syllabus": "syllabus.pdf",
    "unit1": "notes_unit1.pdf",
    "unit2": "notes_unit2.pdf",
    "unit3": "notes_unit3.pdf",
    "unit4": "notes_unit4.pdf",
    "unit5": "notes_unit5.pdf"
}
```

## Technical Implementation

### Server Features
- **Multi-Processing**: Each client connection spawns a new process
- **TCP Socket**: Reliable connection-oriented communication
- **Error Handling**: Handles invalid requests, missing files, and connection errors
- **Chunked Transfer**: Files sent in 4KB chunks for efficiency

### Client Features
- **Threading**: Download operations run in separate threads
- **Event-Driven**: Button clicks trigger download events
- **Status Updates**: Real-time download progress and status messages
- **Input Validation**: Checks for empty fields before sending requests

## Troubleshooting

### Server Issues

**"Address already in use" error:**
```powershell
# Wait a few seconds or change the PORT in both files
```

**"File not found" on server:**
- Verify the `server_files` directory structure
- Check that PDF files exist in the correct subject folders
- Ensure file names match the DOC_TYPE_MAP

### Client Issues

**"Connection refused" error:**
- Make sure the server is running
- Verify the HOST IP address in `client_gui.py`
- Check firewall settings

**GUI not appearing:**
- Make sure Python has tkinter installed (usually included by default)
- On Linux: `sudo apt-get install python3-tk`

## Testing Scenarios

1. **Basic Download**: Download a valid file
2. **Invalid Subject**: Request a subject that doesn't exist
3. **Invalid Document Type**: Select a document type not available
4. **Multiple Clients**: Run multiple client instances simultaneously
5. **Large Files**: Test with larger PDF files (>10MB)

## Learning Outcomes

This project demonstrates:
- ✅ **Networking**: TCP client-server communication
- ✅ **Multi-Processing**: Concurrent server handling multiple clients
- ✅ **Tkinter**: GUI development with widgets and layouts
- ✅ **Event Handling**: Button clicks and event-driven programming
- ✅ **Threading**: Preventing GUI freezing during network operations
- ✅ **File I/O**: Binary file reading and writing
- ✅ **Error Handling**: Robust exception handling

## License

This is an educational project for learning purposes.
