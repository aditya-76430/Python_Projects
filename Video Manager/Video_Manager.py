import json
from pathlib import Path

data = Path(__file__).resolve().parent / "videos.json"

def load_data():
    try:
        with open(data, "r", encoding="utf-8") as file:
            return json.load(file)
        
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_data(videos):
    with open(data, "w") as file:
        json.dump(videos, file)

def list_all_videos(videos):
    for index, videos in enumerate(videos, start=1):
        print(f"{index}.{videos["name"]}, Duration:{videos["time"]}")
        

def add_videos(videos):
    name = input("Enter Video name: ")
    time = input("Enter video duration: ")
    
    videos.append({"name":name, "time":time})
    save_data(videos)

def update_videos(videos):
    list_all_videos(videos)
    index = int(input("Enter the video number to update: "))
    
    if 1 <= index <= len(videos):
        name = input("Enter the New Video name: ")
        time = input("Enter the New Video time: ")
        
        videos[index-1] = {"name":name, "time":time}
        save_data(videos)
    else:
        print("Invalid Index Selected")

def delete_videos(videos):
    list_all_videos(videos)
    index = int(input("Enter the video No. to Delete: "))
    
    if 1<= index <= len(videos):
        del videos[index-1]
        save_data(videos)
        
    else:
        print("Invalid Video No. Selected: ")

def main():
    
    videos = load_data()
    
    while True:
        
        print("\n Youtube Manager | Choose an option.")
        print("1. List all youtube video.")
        print("2. Add a youtube video.")
        print("3. Update a youtube video.")
        print("4. Delete a youtube video.")
        print("5. Exit the app.")
        
        choice = input("Enter your Choice: ")
        
        print("*" * 70)
        
        
        match choice:
            case "1":
                list_all_videos(videos)
                
            case "2":
                add_videos(videos)
                
            case "3":
                update_videos(videos)
                
            case "4":
                delete_videos(videos)
                
            case "5":
                print("App exit!")
                break
            case _:
                print("Invalid Choice.")
                
                
if __name__ == "__main__":
    main()
    
