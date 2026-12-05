⚠️ ATTENTION TESTERS: NEW LOCAL DNS SETUP ⚠️
 
We upgraded the delivery method. NextDNS is dead. We now use a local DNS spoofer and HTTPS server to serve the payload directly from your PC to your PS5.
 
You need a PC (Windows/Mac/Linux) for this. Here is the step-by-step:
 
Step 1: Find your PC's local IP.
• Windows: Open Command Prompt (cmd) and type ipconfig. Look for "IPv4 Address" (e.g., 192.168.1.50).
• Mac/Linux: Open Terminal and type ifconfig or ip a. Look for your local IP. 
Step 2: Edit dns.py.
• Open dns.py in a text editor (Notepad/TextEdit) and change TARGET_IP = "10.30.1.100" to your local IP from Step 1. Save the file. 
Step 3: Generate Certificate (Requires OpenSSL).
• Open a terminal in the folder with the testkit and run exactly this:
openssl req -new -x509 -days 365 -nodes -out cert.pem -keyout key.pem -subj "/CN=manuals.playstation.net" 
Step 4: Start the Servers.
• Open two terminal windows in the testkit folder.
• Window 1: Run sudo python3 dns.py (Enter your PC password if needed).
• Window 2: Run sudo python3 host.py 
Step 5: Configure your PS5.
• Go to PS5 Settings > Network > Set Up Internet Connection > Select your network > Advanced Settings.
• Set DNS to Manual.
• Primary DNS: Enter your PC's local IP from Step 1.
• Secondary DNS: Leave blank or 0.0.0.0.
• IPv6: Set to "Do Not Use" (Crucial!).
• Save and Reboot the PS5 completely. 
Step 6: Trigger the Exploit.
• Open the User Guide.
• Bypass the SSL warning (Options > Advanced > Proceed).
• Look at the screen. If you see the green text [WRITE-OK] or [ALIAS-FOUND], take a photo and post it here! That means we have full Read/Write!
