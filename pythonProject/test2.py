import os
from http.server import SimpleHTTPRequestHandler
from http.server import HTTPServer

# The function which stops the server
def stop_server(server):
    print("Stopping the server...")
    server.shutdown()

# The function which sets up the HTTP server for the "Pictures" folder of windows
def picturesFolderHTTPServer():
    # Specify the path to the "Pictures" folder
    pictures_folder_path = (fr'{input("Enter the full path of the 'Pictures' folder of windows:\n")}')

    # Change the current working directory to the "Pictures" folder
    os.chdir(pictures_folder_path)

    # Set up the HTTP server
    port = 8000
    server_address = ('', port)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)

    # The server will be up until there will be a keyboard interrupt
    try:
        print(f"Serving on port {port} for the 'Pictures' folder of windows\n")
        httpd.serve_forever()
    except KeyboardInterrupt:
        stop_server(httpd)

picturesFolderHTTPServer()

