"""
GUI Client for File Server using Tkinter and Threading
This client provides a graphical interface to download files from the server.
Uses threading to prevent GUI freezing during network operations.
"""

import socket
import os
import threading
import tkinter as tk
from tkinter import ttk, messagebox

# Configuration
HOST = '192.168.1.5'  # Server's IP address (CHANGE THIS TO YOUR SERVER'S IP)
PORT = 65432
BUFFER_SIZE = 4096
DOWNLOAD_FOLDER = "client_downloads"


class FileClientApp:
    """
    Main application class for the File Downloader GUI.
    Implements event-driven programming with Tkinter.
    """
    
    def __init__(self, root):
        """
        Initialize the GUI application.
        
        Args:
            root: The main Tkinter window
        """
        self.root = root
        self.root.title("File Downloader")
        self.root.geometry("500x300")
        self.root.resizable(False, False)
        
        # Create download folder if it doesn't exist
        if not os.path.exists(DOWNLOAD_FOLDER):
            os.makedirs(DOWNLOAD_FOLDER)
            print(f"Created {DOWNLOAD_FOLDER} directory")
        
        # Setup GUI components
        self.setup_gui()
    
    def setup_gui(self):
        """
        Create and arrange all GUI widgets.
        """
        # Main frame with padding
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title Label
        title_label = ttk.Label(
            main_frame,
            text="File Server Client",
            font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Subject Code Input
        subject_label = ttk.Label(main_frame, text="Subject Code:", font=("Arial", 10))
        subject_label.grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.subject_entry = ttk.Entry(main_frame, width=30, font=("Arial", 10))
        self.subject_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        self.subject_entry.insert(0, "21CSC210J")  # Default value
        
        # Document Type Dropdown
        doc_type_label = ttk.Label(main_frame, text="Document Type:", font=("Arial", 10))
        doc_type_label.grid(row=2, column=0, sticky=tk.W, pady=5)
        
        self.doc_type_combo = ttk.Combobox(
            main_frame,
            width=28,
            font=("Arial", 10),
            state="readonly"  # Read-only dropdown
        )
        # Values must match the server's DOC_TYPE_MAP keys
        self.doc_type_combo['values'] = [
            "syllabus",
            "unit1",
            "unit2",
            "unit3",
            "unit4",
            "unit5"
        ]
        self.doc_type_combo.current(0)  # Select first item by default
        self.doc_type_combo.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Download Button (Event Trigger)
        self.download_button = ttk.Button(
            main_frame,
            text="Download File",
            command=self.start_download_thread  # Event Handler
        )
        self.download_button.grid(row=3, column=0, columnspan=2, pady=20)
        
        # Status Label
        status_frame = ttk.Frame(main_frame)
        status_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        ttk.Label(status_frame, text="Status:", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
        
        self.status_label = ttk.Label(
            status_frame,
            text="Ready",
            font=("Arial", 10),
            foreground="blue"
        )
        self.status_label.pack(side=tk.LEFT, padx=(5, 0))
        
        # Server Info Label
        server_info = ttk.Label(
            main_frame,
            text=f"Connected to: {HOST}:{PORT}",
            font=("Arial", 8),
            foreground="gray"
        )
        server_info.grid(row=5, column=0, columnspan=2, pady=(10, 0))
    
    def start_download_thread(self):
        """
        Event handler for the Download button.
        Creates a new thread to handle the download without freezing the GUI.
        """
        # Disable button during download
        self.download_button.config(state="disabled")
        
        # Create and start a new thread for the download operation
        download_thread = threading.Thread(target=self.download_file, daemon=True)
        download_thread.start()
    
    def download_file(self):
        """
        Perform the actual file download operation.
        Runs in a separate thread to prevent GUI freezing.
        """
        try:
            # Get values from GUI widgets
            subject_code = self.subject_entry.get().strip()
            doc_type = self.doc_type_combo.get().strip()
            
            # Validate input
            if not subject_code or not doc_type:
                messagebox.showerror(
                    "Input Error",
                    "Please enter both Subject Code and select Document Type."
                )
                self.update_status("Error: Missing input", "red")
                return
            
            # Update status
            self.update_status("Connecting...", "orange")
            
            # Format the request string
            request_data = f"{subject_code}|{doc_type}"
            
            # Format the save path
            save_path = os.path.join(DOWNLOAD_FOLDER, f"{subject_code}_{doc_type}.pdf")
            
            # Create TCP Socket and connect to server
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                # Set timeout to avoid indefinite hanging
                s.settimeout(10)
                
                # Connect to server
                s.connect((HOST, PORT))
                self.update_status("Connected. Sending request...", "orange")
                
                # Send the request to server
                s.sendall(request_data.encode('utf-8'))
                
                # Receive the first response (file size or error)
                first_response = s.recv(1024).decode('utf-8')
                
                # Check if response is an error
                if first_response.startswith("ERROR:"):
                    messagebox.showerror("Server Error", first_response)
                    self.update_status(f"Error: {first_response}", "red")
                    return
                
                # Response is file size
                file_size = int(first_response)
                self.update_status(f"Downloading {file_size} bytes...", "orange")
                
                # Send 'OK' confirmation to server
                s.sendall(b'OK')
                
                # Receive and save the file
                bytes_received = 0
                with open(save_path, 'wb') as f:
                    while bytes_received < file_size:
                        # Receive chunk from server
                        chunk = s.recv(BUFFER_SIZE)
                        
                        if not chunk:
                            break
                        
                        # Write chunk to file
                        f.write(chunk)
                        bytes_received += len(chunk)
                        
                        # Update progress
                        progress = (bytes_received / file_size) * 100
                        self.update_status(
                            f"Downloading... {progress:.1f}% ({bytes_received}/{file_size} bytes)",
                            "orange"
                        )
                
                # Download complete
                self.update_status("Download complete!", "green")
                messagebox.showinfo(
                    "Success",
                    f"File downloaded successfully!\n\nSaved to: {os.path.abspath(save_path)}"
                )
        
        except ConnectionRefusedError:
            error_msg = f"Could not connect to server at {HOST}:{PORT}.\nMake sure the server is running."
            messagebox.showerror("Connection Error", error_msg)
            self.update_status("Error: Connection refused", "red")
        
        except socket.timeout:
            messagebox.showerror("Timeout Error", "Connection timed out.")
            self.update_status("Error: Timeout", "red")
        
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
            self.update_status(f"Error: {str(e)}", "red")
        
        finally:
            # Re-enable the download button
            self.download_button.config(state="normal")
    
    def update_status(self, message, color="blue"):
        """
        Update the status label text and color.
        Thread-safe using after() method.
        
        Args:
            message: Status message to display
            color: Color of the status text
        """
        def update():
            self.status_label.config(text=message, foreground=color)
        
        # Use after() to ensure thread-safe GUI updates
        self.root.after(0, update)


def main():
    """
    Main function to run the application.
    """
    # Create the main window
    root = tk.Tk()
    
    # Create the application
    app = FileClientApp(root)
    
    # Start the GUI event loop
    root.mainloop()


if __name__ == "__main__":
    main()
