import subprocess

topic = input("Enter you topic: ")

def open_youtube():
    subprocess.run([r"C:\Program Files\Google\Chrome\Application\chrome.exe", "https://www.youtube.com/results?search_query=" + topic])
if __name__ == "__main__":
    open_youtube()