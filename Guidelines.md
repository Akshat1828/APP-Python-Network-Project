This prompt is structured as a technical specification, breaking down every requirement for both the server and the client to ensure all syllabus topics (Networking, Multi-Processing, Tkinter, and Event Handling) are included.

Prompt for Code Generation
Project Goal: Create a Python-based, multi-client File-Server application. The system will consist of two parts:

A concurrent server (server.py) that uses multi-processing to handle multiple file requests simultaneously.

A GUI client (client_gui.py) built with Tkinter that allows a user to request files from the server.

This project must implement the Client/Server Model using TCP Sockets and the Event-Driven Programming paradigm.

Part 1: Server Specifications (server.py)
Libraries: Import socket, os, and multiprocessing.

Configuration:

HOST = '0.0.0.0' (to listen on all available network interfaces).

PORT = 65432 (or any available port).

FILE_DATABASE = "server_files" (the root folder for all files).

BUFFER_SIZE = 4096.

File Mapping: Create a global dictionary DOC_TYPE_MAP that maps user-friendly document types to their exact filenames. All files are PDFs.

Python

DOC_TYPE_MAP = {
    "syllabus": "syllabus.pdf",
    "unit1": "notes_unit1.pdf",
    "unit2": "notes_unit2.pdf",
    "unit3": "notes_unit3.pdf",
    "unit4": "notes_unit4.pdf",
    "unit5": "notes_unit5.pdf"
}
Main Server Function (main):

Create a TCP Socket (socket.SOCK_STREAM).

Bind the socket to (HOST, PORT).

Set the socket to listen (s.listen()).

Print a "Server is listening..." message.

Enter an infinite while True loop to accept new connections (s.accept()).

Concurrency (Syllabus: Multi-Processing):

When a new connection (conn, addr) is accepted, the main loop must not be blocked.

It must immediately create a new multiprocessing.Process.

The target for this new process should be a separate handler function (e.g., handle_client).

The args for the process should be the conn object and addr.

Start the new process (p.start()).

Client Handler Function (handle_client):

This function takes conn and addr as arguments.

It should print a "Connected by {addr}" message.

It must be wrapped in a try...except block to catch ConnectionResetError or other exceptions, printing a "Client disconnected" message.

It must use a with conn: block to ensure the socket is automatically closed.

Protocol Logic:

Receive the request: request_data = conn.recv(1024).decode('utf-8').

Parse the request: subject_code, doc_type = request_data.split('|').

Find the real filename: doc_name = DOC_TYPE_MAP.get(doc_type).

Handle invalid doc_type (if doc_name is None): Send b"ERROR: Invalid document type." and close the connection.

Construct the full file path: file_path = os.path.join(FILE_DATABASE, subject_code, doc_name).

Check for File (File Transfer Logic):

If os.path.exists(file_path) is False: Send b"ERROR: File not found on server."

If os.path.exists(file_path) is True:

Get file size: file_size = os.path.getsize(file_path).

Send the file size as a string: conn.sendall(str(file_size).encode('utf-8')).

Wait for the client's 'OK' confirmation: conn.recv(1024).

Open the file in binary read mode: with open(file_path, 'rb') as f:.

In a loop, read the file in BUFFER_SIZE chunks (bytes_read = f.read(BUFFER_SIZE)) and send each chunk (conn.sendall(bytes_read)) until the file is empty (if not bytes_read: break).

Print a "File sent successfully" message.

Part 2: Client Specifications (client_gui.py)
Libraries: Import socket, os, threading, and tkinter (specifically tk, ttk, messagebox).

Configuration:

HOST = '192.168.1.5' (Must be a configurable string, set to the server's local IP address).

PORT = 65432.

BUFFER_SIZE = 4096.

DOWNLOAD_FOLDER = "client_downloads".

GUI Structure (Syllabus: Tkinter):

Create a class-based Tkinter application (e.g., FileClientApp).

The main window should have a title ("File Downloader") and a fixed size.

Widgets:

A ttk.Label and ttk.Entry for "Subject Code".

A ttk.Label and ttk.Combobox (dropdown) for "Document Type".

The Combobox values must be the keys from the server's DOC_TYPE_MAP (["syllabus", "unit1", "unit2", ...]).

A ttk.Button with text "Download File".

A ttk.Label at the bottom for "Status:" updates.

Create the DOWNLOAD_FOLDER on startup if it doesn't exist.

Event Handling (Syllabus: Event Handler, Triggers, Events):

The "Download File" button's command (the trigger) must be linked to an event handler function (e.g., start_download_thread).

GUI Concurrency (Prevent Freezing):

The start_download_thread function must not perform the network operations directly.

It must create and start a new threading.Thread.

The target of this thread will be the actual download function (e.g., download_file). This prevents the GUI from freezing during the download.

Download Function (download_file):

This function runs in the separate thread.

It must be wrapped in a try...except block to catch ConnectionRefusedError, socket.timeout, etc.

Protocol Logic:

Get subject_code and doc_type from the GUI widgets.

Check if either is empty. If so, show a messagebox.showerror and stop.

Update status label: status_label.config(text="Status: Connecting...").

Format the request string: request_data = f"{subject_code}|{doc_type}".

Format the save path: save_path = os.path.join(DOWNLOAD_FOLDER, f"{subject_code}_{doc_type}.pdf").

Create a TCP Socket and connect() to (HOST, PORT).

Send the request: s.sendall(request_data.encode('utf-8')).

Receive the first response: first_response = s.recv(1024).decode('utf-8').

Check Response (File Transfer Logic):

If first_response.startswith("ERROR:"): Show the error using messagebox.showerror and update the status label.

If it's not an error:

It's the file size. Convert it: file_size = int(first_response).

Update status label: status_label.config(text=f"Status: Downloading {file_size} bytes...").

Send the 'OK' confirmation: s.sendall(b'OK').

Open the save_path in binary write mode: with open(save_path, 'wb') as f:.

Loop to receive chunks (chunk = s.recv(BUFFER_SIZE)) and write them (f.write(chunk)) until bytes_received == file_size.

Update status label: status_label.config(text="Status: Download complete!").

Show a messagebox.showinfo with the success message.

Error Handling: All except blocks (e.g., ConnectionRefusedError) must show a messagebox.showerror and update the status label to "Status: Error...".

The socket must be closed at the end, preferably with a with socket.socket(...) as s: block.

Final Instruction: Please generate the complete Python code for both server.py and client_gui.py based on these exact specifications. Include comments explaining the key parts, especially the socket operations, the multi-processing, and the Tkinter event handling.