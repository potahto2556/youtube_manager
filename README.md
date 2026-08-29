# YouTube Manager 🎬

A simple **YouTube Video Manager** built using Python.
This is a beginner-friendly command-line application that allows users to store and manage YouTube video information using a JSON-formatted text file.

## 📌 Features

* 📋 List all saved YouTube videos
* ➕ Add a new YouTube video
* ✏️ Update video details
* 🗑️ Delete a video
* 💾 Automatically save data to a local file
* 📂 Load previously saved videos when the program starts
* ⚠️ Handles invalid input and missing/empty data files

## 🛠️ Technologies Used

* **Python 3**
* **JSON**
* **File Handling**
* **Lists & Dictionaries**
* **Functions**
* **Exception Handling**
* **Pattern Matching (`match-case`)**

## 📁 Project Structure

```text
youtube-manager/
│
├── youtube_manager.py
├── youtube.txt
└── README.md
```

### `youtube_manager.py`

Contains the main application logic and all functions required to manage videos.

### `youtube.txt`

Stores the video information in JSON format. The file is automatically created when data is saved.

### `README.md`

Project documentation.

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/youtube-manager.git
```

### 2. Navigate to the project directory

```bash
cd youtube-manager
```

### 3. Run the program

```bash
python youtube_manager.py
```

## 💻 Usage

When the program starts, you will see:

```text
YouTube Manager | Choose an option
1. List all YouTube videos
2. Add a YouTube video
3. Update a YouTube video
4. Delete a YouTube video
5. Exit the app

Enter your choice:
```

### Add a Video

Select option `2`:

```text
Enter your choice: 2
Enter video name: Python Tutorial
Enter video time: 15:30

Video added successfully!
```

### List Videos

Select option `1`:

```text
1. Python Tutorial - 15:30
2. C Programming - 20:45
```

### Update a Video

Select option `3` and enter the video number:

```text
Enter the video number you want to update: 1
Enter new video name: Advanced Python Tutorial
Enter new video time: 25:10

Video updated successfully!
```

### Delete a Video

Select option `4`:

```text
Enter the video number you want to delete: 2

Deleted: C Programming
```

## 🧠 Concepts Practiced

This project was created to practice fundamental Python concepts, including:

* Variables and data types
* Functions
* Lists
* Dictionaries
* Loops
* Conditional statements
* `match-case`
* User input
* File handling
* JSON serialization and deserialization
* Exception handling
* CRUD operations

## 🔄 CRUD Operations

The project follows the basic **CRUD** concept:

| Operation | Function            | Description          |
| --------- | ------------------- | -------------------- |
| Create    | `add_video()`       | Add a new video      |
| Read      | `list_all_videos()` | Display saved videos |
| Update    | `update_video()`    | Modify video details |
| Delete    | `delete_video()`    | Remove a video       |

## 📚 Future Improvements

Some features that could be added in the future:

* 🔍 Search videos by name
* ⏱️ Store video duration in a standardized format
* 📊 Sort videos by name or duration
* ✅ Add confirmation before deleting
* 🎨 Create a graphical user interface
* 🌐 Connect the application to the YouTube API
* 🗄️ Replace the text file with a database such as SQLite

## 👩‍💻 Author

**Janhavi Sharma**

This project was created as a beginner Python project to practice file handling, JSON, functions, and CRUD operations.
