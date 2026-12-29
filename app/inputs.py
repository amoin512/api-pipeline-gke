import requests

BASE = "http://127.0.0.1:5000/"


def all_videos():
    response = requests.get(BASE + "video/")
    for each_video in response.json():
        print(each_video, sep='\n')


def get_video():
    video_id = input("Enter the video ID to retrieve: ")
    response = requests.get(BASE + "video/" + video_id)
    print(response.json())


def add_video():
    video_id = input("Enter the video ID to add: ")
    name = input("Enter the video name: ")
    views = input("Enter the number of views: ")
    likes = input("Enter the number of likes: ")
    data = {"name": name, "views": int(views), "likes": int(likes)}

    response = requests.put(BASE + "video/" + str(video_id), json=data)
    print(response.json())


def update_video():
    video_id = input("Enter the video ID to update: ")
    name = input("Enter the new video name (leave blank to keep current): ")
    views = input("Enter the new number of views (leave blank to keep current): ")
    likes = input("Enter the new number of likes (leave blank to keep current): ")

    data = {}
    if name:
        data["name"] = name
    if views:
        data["views"] = int(views)
    if likes:
        data["likes"] = int(likes)

    response = requests.patch(BASE + "video/" + video_id, json=data)
    print(response.json())
    

def delete_video():
    video_id = input("Enter the video ID to delete: ")
    response = requests.delete(BASE + "video/" + video_id)
    print(f"Delete request status code: {response.status_code}")


def print_menu():
    print(
    '''
Menu Options: 
[1] List all videos
[2] Get a specific video 
[3] Add a video
[4] Update a video
[5] Delete a video
[Q] Exit
    '''
    )

    choice = input("Please select an option from the menu: ")
    return choice


print(
'''
Welcome to the REST API testing script! 
This script will perform a series of HTTP requests to test the functionality of the API endpoints.
The script will send PUT, GET, PATCH, and DELETE requests to the API to fetch videos and manipulate their data. 
Please ensure that the API server is running before executing this script.

Enjoy testing the API!\n 
'''

"Starting the testing process...\n"
)


choice = print_menu()

while choice != 'Q':
    if choice == '1':
        all_videos()
    elif choice == '2':
        get_video()
    elif choice == '3':
        add_video()
    elif choice == '4':
        update_video()
    elif choice == '5':
        delete_video()
    else:
        print("Invalid option. Please try again.")

    print("\n")
    choice = print_menu()

print("Exiting the testing script. Thank you for testing the API!")