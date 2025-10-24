"""
Multi-Client File Server using TCP Sockets and Multi-Processing
This server handles multiple client connections concurrently using separate processes.
"""

import socket
import os
import multiprocessing

# Configuration
HOST = '0.0.0.0'  # Listen on all available network interfaces
PORT = 65432
FILE_DATABASE = "server_files"  # Root folder for all files
BUFFER_SIZE = 4096

# File Mapping: Maps user-friendly document types to actual filenames
DOC_TYPE_MAP = {
    "syllabus": "syllabus.pdf",
    "unit1": "notes_unit1.pdf",
    "unit2": "notes_unit2.pdf",
    "unit3": "notes_unit3.pdf",
    "unit4": "notes_unit4.pdf",
    "unit5": "notes_unit5.pdf"
}


def handle_client(conn, addr):
    """
    Handler function for each client connection.
    Runs in a separate process to handle concurrent requests.
    
    Args:
        conn: Socket connection object
        addr: Client address (IP, port)
    """
    print(f"Connected by {addr}")
    
    try:
        with conn:
            # Receive the request from client
            request_data = conn.recv(1024).decode('utf-8')
            print(f"Received request: {request_data} from {addr}")
            
            # Parse the request: Format is "subject_code|doc_type"
            parts = request_data.split('|')
            if len(parts) != 2:
                conn.sendall(b"ERROR: Invalid request format.")
                return
            
            subject_code, doc_type = parts
            
            # Find the real filename from the document type
            doc_name = DOC_TYPE_MAP.get(doc_type)
            
            # Handle invalid document type
            if doc_name is None:
                error_msg = f"ERROR: Invalid document type '{doc_type}'."
                conn.sendall(error_msg.encode('utf-8'))
                print(f"Invalid document type requested: {doc_type}")
                return
            
            # Construct the full file path - try case-insensitive match
            # First, try to find a matching folder (case-insensitive)
            subject_folder = None
            if os.path.exists(FILE_DATABASE):
                for folder_name in os.listdir(FILE_DATABASE):
                    folder_path = os.path.join(FILE_DATABASE, folder_name)
                    if os.path.isdir(folder_path) and folder_name.upper() == subject_code.upper():
                        subject_folder = folder_name
                        break
            
            if subject_folder is None:
                # No matching folder found
                error_msg = f"ERROR: Subject code '{subject_code}' not found on server."
                conn.sendall(error_msg.encode('utf-8'))
                print(f"Subject code not found: {subject_code}")
                return
            
            # Use the actual folder name (with correct case) for the file path
            file_path = os.path.join(FILE_DATABASE, subject_folder, doc_name)
            print(f"Looking for file: {file_path}")
            
            # Check if file exists
            if not os.path.exists(file_path):
                error_msg = f"ERROR: File not found on server."
                conn.sendall(error_msg.encode('utf-8'))
                print(f"File not found: {file_path}")
                return
            
            # File exists - proceed with file transfer
            # Get file size
            file_size = os.path.getsize(file_path)
            print(f"File size: {file_size} bytes")
            
            # Send file size to client
            conn.sendall(str(file_size).encode('utf-8'))
            
            # Wait for client's 'OK' confirmation
            confirmation = conn.recv(1024).decode('utf-8')
            print(f"Received confirmation: {confirmation}")
            
            # Open and send the file in chunks
            with open(file_path, 'rb') as f:
                bytes_sent = 0
                while True:
                    # Read chunk from file
                    bytes_read = f.read(BUFFER_SIZE)
                    
                    # If no more data, break the loop
                    if not bytes_read:
                        break
                    
                    # Send the chunk to client
                    conn.sendall(bytes_read)
                    bytes_sent += len(bytes_read)
                
                print(f"File sent successfully: {bytes_sent} bytes")
    
    except ConnectionResetError:
        print(f"Client {addr} disconnected unexpectedly")
    except Exception as e:
        print(f"Error handling client {addr}: {e}")
    finally:
        print(f"Connection closed with {addr}")


def main():
    """
    Main server function.
    Creates TCP socket, listens for connections, and spawns new processes for each client.
    """
    # Create the server_files directory if it doesn't exist
    if not os.path.exists(FILE_DATABASE):
        os.makedirs(FILE_DATABASE)
        print(f"Created {FILE_DATABASE} directory")
    
    # Create a TCP Socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # Allow port reuse
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        # Bind socket to address and port
        s.bind((HOST, PORT))
        
        # Start listening for connections
        s.listen()
        print(f"Server is listening on {HOST}:{PORT}...")
        print(f"Serving files from: {os.path.abspath(FILE_DATABASE)}")
        print("Waiting for connections...\n")
        
        # Infinite loop to accept new connections
        while True:
            try:
                # Accept new connection (blocking call)
                conn, addr = s.accept()
                
                # Create a new process to handle this client
                # This allows the server to handle multiple clients concurrently
                p = multiprocessing.Process(target=handle_client, args=(conn, addr))
                
                # Start the new process
                p.start()
                
                # Close the connection in the main process
                # (the child process has its own copy)
                conn.close()
                
            except KeyboardInterrupt:
                print("\nServer shutting down...")
                break
            except Exception as e:
                print(f"Error accepting connection: {e}")


if __name__ == "__main__":
    main()
