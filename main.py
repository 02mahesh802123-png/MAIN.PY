import os
import time

# हैकर-स्टाइल का बैनर दिखाने के लिए फंक्शन
def show_banner():
    # स्क्रीन क्लियर करने के लिए (Windows के लिए 'cls', Mac/Linux के लिए 'clear')
    os.system('cls' if os.name == 'nt' else 'clear') 
    
    # हरे रंग (Green Color) का इस्तेमाल करने के लिए ANSI कोड
    print("\033[92m") 
    print("==================================================")
    print("        🔥 MY ANDROID PENTESTING TOOL 🔥        ")
    print("==================================================")
    print("\033[0m") # रंग को वापस नार्मल करने के लिए

# मेन मेन्यू फंक्शन
def main_menu():
    while True:
        show_banner()
        print("1. Check Connected Devices (कनेक्टेड डिवाइस चेक करें)")
        print("2. Analyze APK File (APK फाइल एनालाइज करें)")
        print("3. Exit (बाहर निकलें)")
        
        choice = input("\nअपना विकल्प चुनें (1/2/3): ")
        
        if choice == '1':
            print("\n[+] ADB कनेक्शन चेक किया जा रहा है...")
            time.sleep(2) # 2 सेकंड का इंतज़ार (प्रोसेसिंग का इफ़ेक्ट देने के लिए)
            print("[!] अभी कोई डिवाइस कनेक्टेड नहीं है।")
            input("\nवापस जाने के लिए Enter दबाएं...")
            
        elif choice == '2':
            print("\n[+] APK एनालाइज़र मॉड्यूल लोड हो रहा है...")
            time.sleep(2)
            print("[!] यह फीचर अभी डेवलपमेंट में है।")
            input("\nवापस जाने के लिए Enter दबाएं...")
            
        elif choice == '3':
            print("\nटूल बंद हो रहा है। अलविदा!")
            break # लूप को रोककर प्रोग्राम बंद करना
            
        else:
            print("\n[-] गलत विकल्प! कृपया 1, 2 या 3 चुनें।")
            time.sleep(2)

# प्रोग्राम को यहाँ से शुरू करें
if __name__ == "__main__":
    main_menu()