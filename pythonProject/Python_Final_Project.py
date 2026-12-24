# importing the required packages for the code
from art import *
import platform, os, psutil, socket, re, uuid
from requests import get
from http.server import SimpleHTTPRequestHandler
from http.server import HTTPServer

#printing welcome message using tprint function from art
tprint("Welcome!")

#------------------------------------------------------------------------------
#The function which gets the text file name and path  and returning the 5 most repeating words
def textRead():
    try:
        file = open(input("\nEnter the full path of the text file:\n"), "r") #for example: C:\\pythonProject\\sample.txt.txt
        frequent_word = ""
        frequency = 0
        word_frequencies = {}
        # Traversing file line by line
        for line in file:
            # splits each line into
            # words and removing spaces
            # and punctuations from the input
            line_words = line.lower().replace(',', '').replace('.', '').replace('"', '').split(" ")

            # Adding words to the dictionary
            for word in line_words:
                if word in word_frequencies:
                    word_frequencies[word] += 1
                else:
                    word_frequencies[word] = 1

        file.close()

        # Sorting the dictionary by frequency in descending order
        sorted_word_frequencies = sorted(word_frequencies.items(), key=lambda x: x[1], reverse=True)

        # Printing the top 5 repeated words
        print("\nTop 5 repeated words:")
        for i in range(min(5, len(sorted_word_frequencies))):
            word, frequency = sorted_word_frequencies[i]
            print(f"{word}: {frequency} times")
    except:
        print("Error. Check the file path and the word syntax.\n")
#----------------------------------------------------------------------

# The function which provide the full information about your PC
def pcInfo():

    # ------------System Information----------
    os_name = platform.system()         # Get the operating system name
    os_release = platform.release()     # Get the operating system release version
    os_version = platform.version()     # Get the operating system version
    print("\n-------Basic System Information-------\n")
    print("Operating system name: ", os_name)
    print("Node name: ", platform.node())
    print("Operating system's release: ", os_release)
    print("Operating system's version: ", os_version)
    print("Processor: ", platform.processor())
    print("Machine : ", platform.machine())
    print("Current path library: ", os.getcwd())
    print("Logged in with the user: ", os.getlogin())

    # --------CPU Information----------------
    cpu_count = os.cpu_count()                      # Get the number of CPUs
    cpu_percent = psutil.cpu_percent(interval=1)    # Get the CPU usage percentage (over a 1-second interval)
    print("\n\n--------CPU Information---------------- \n")

    print("CPU Count: ", cpu_count)
    print("CPU Usage: ", cpu_percent, "%")

    # --------Memory and Storage--------
    memory = psutil.virtual_memory()    # Get information about virtual memory usage
    disk = psutil.disk_usage('/')       # Get information about disk usage for the root directory
    print("\n\n--------Memory and Storage--------\n")
    print("Total Memory: ", round(memory.total / (1024 ** 3)), "Gb")
    print("Available Memory: ", round(memory.available / (1024 ** 3)), "Gb")
    print("Total Disk Space: ", round(disk.total / (1024 ** 3)), "Gb")
    print("Free Disk Space: ", round(disk.free / (1024 ** 3)), "Gb")

    # --------Network Information--------
    print("\n\n--------Network Information--------")
    # Get the hostname of the local machine
    hostname = socket.gethostname()
    # Get the IP address corresponding to the hostname
    ip_address = socket.gethostbyname(hostname)
    print("Private IP address: ", ip_address)

    # Make a GET request to the ipify API to get the public IP address
    try:
        public_ip = get('https://api.ipify.org').content.decode('utf8')
        print("Public IP address: ", public_ip)
    except:
        print("No internet connection - no public IP.")
    # Generate a MAC address in hexadecimal format and format it
    mac_hex = "%012x" % uuid.getnode()

    # Use regular expression to split the hexadecimal string into pairs of two characters
    mac_pairs = re.findall('..', mac_hex)

    # Join the pairs with colons to create the MAC address in the standard format
    formatted_mac_address = ":".join(mac_pairs)

    # Print the formatted MAC address
    print("Mac address: ", formatted_mac_address)

#--------------------------------------------------------

# The function which checks the internet connection to google.com
def checkInternetConnection():
    # Set the hostname to "google.com"
    hostname = "google.com"
    print("Trying to ping google.com...")
    # Use os.popen to execute the ping command and capture the output
    response = os.popen(f"ping {hostname}").read()

    # Check if the string "Received = 4" is present in the output
    if "Received = 4" in response:
        # If the string is present, print "Connected" using ASCII art
        tprint("Connected")
    else:
        # If the string is not present, print "Not connected" using ASCII art
        tprint("Disconnected")

#--------------------------------------------------------
#The function which finds how many times the word exists in a text file
def wordCount():
    try:
        file_name = input("Please enter the full path of the text file to search the word: ")  # for expample: C:\\pythonProject\\sample.txt.txt
        word_to_find = input("Please enter the word to search: ")

        # Get file object reference to the file
        with open(file_name, "r") as file:
            occurrences = 0

            for line in file:
                # splits each line into
                # words and removing spaces
                # and punctuations from the input
                line_words = line.lower().replace(',', '').replace('.', '').replace('"', '').split(" ")

                # Count occurrences of the word in the line
                occurrences += line_words.count(word_to_find)

        print(f'Number of occurrences of the word "{word_to_find}": {occurrences}\n')
    except:
        print("Error. Check the file path and the word syntax.\n")
#--------------------------------------------------------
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

#--------------------------------------------------------
# The function which gets the user's choice as input
def inPut():
    while True:
        print("Choose an option between 1 to 6\n")
        print("1.Get the top 5 reoccurring words from a text file")
        print("2.Provide the full information about your PC")
        print("3.Test internet connection to google.com")
        print("4.Find the number of times a word exists in a text file")
        print("5.Create an HTTP server of the 'Pictures' folder of windows")
        print("6.Exit the menu")
        num = input("\nPlease enter your choice:\n\n")

        # Run the function which relates to the option the user chose
        if num == "1":
            textRead()
            print("\n")
        elif num == "2":
            pcInfo()
            print("\n")
        elif num == "3":
            checkInternetConnection()
            print("\n")
        elif num == "4":
            wordCount()
            print("\n")
        elif num == "5":
            picturesFolderHTTPServer()
            print("\n")
        elif num == "6":
            tprint("Good bye.")
            break
        else:
            print("\nERROR: Check your input and try again\n")
inPut()