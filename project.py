import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, 'youtube.txt')


def load_data():
    try:
        with open(FILE_PATH, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_data_helper(videos):
    with open(FILE_PATH, 'w') as file:
        json.dump(videos, file, indent=4)


def list_all_videos(videos):
    if not videos:
        print("No videos found.")
        return

    for index, video in enumerate(videos, start=1):
        print(f"{index}. {video['name']} - {video['time']}")


def add_video(videos):
    name = input("Enter video name: ")
    time = input("Enter video time: ")

    videos.append({
        'name': name,
        'time': time
    })

    save_data_helper(videos)
    print("Video added successfully!")


def update_video(videos):
    list_all_videos(videos)

    if not videos:
        return

    try:
        index = int(input("Enter the video number you want to update: "))

        if index < 1 or index > len(videos):
            print("Invalid video number.")
            return

        name = input("Enter new video name: ")
        time = input("Enter new video time: ")

        videos[index - 1]['name'] = name
        videos[index - 1]['time'] = time

        save_data_helper(videos)
        print("Video updated successfully!")

    except ValueError:
        print("Please enter a valid number.")


def delete_video(videos):
    list_all_videos(videos)

    if not videos:
        return

    try:
        index = int(input("Enter the video number you want to delete: "))

        if index < 1 or index > len(videos):
            print("Invalid video number.")
            return

        deleted_video = videos.pop(index - 1)

        save_data_helper(videos)

        print(f"Deleted: {deleted_video['name']}")

    except ValueError:
        print("Please enter a valid number.")


def main():
    videos = load_data()

    while True:
        print("\nYouTube Manager | Choose an option")
        print("1. List all YouTube videos")
        print("2. Add a YouTube video")
        print("3. Update a YouTube video")
        print("4. Delete a YouTube video")
        print("5. Exit the app")

        choice = input("Enter your choice: ")

        match choice:
            case '1':
                list_all_videos(videos)

            case '2':
                add_video(videos)

            case '3':
                update_video(videos)

            case '4':
                delete_video(videos)

            case '5':
                print("Exiting YouTube Manager...")
                break

            case _:
                print("Invalid input. Please choose between 1 and 5.")


if __name__ == "__main__":
    main()