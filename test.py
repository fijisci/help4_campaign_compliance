import instaloader
from itertools import islice
import time 
import json
from pprint import pprint

with open('seen.json') as j:
    seen = json.load(j)
 
#load session:
try: 
    loader = instaloader.Instaloader()
    loader.load_session_from_file("joseluisglzrubio")
except Exception as e:
    print(f"Error loading session: {e}")
    exit(1)

keyword = "Splenda"


def ig_post(loader, seen, username, profile):

    found_keyword, posts =  False, profile.get_posts() #islice(profile.get_posts(), 10) 

    last_shortcode = (
        seen
        .get("instagram", {})
        .get("posts", {})
        .get(profile.username, {})
        .get("last_shortcode")
    )

    if last_shortcode is None:
        posts = islice(posts, 5)  # Limit to the first 10 posts if no last_shortcode is found
    new_last_shortcode = None

    for post in posts:
        if new_last_shortcode is None:
            new_last_shortcode = post.shortcode
        if post.shortcode == last_shortcode:
            print("reached the last seen post, stopping the search.")
            break

        caption = (post.caption or "").lower()
        if keyword in caption:
            found_keyword = True
            print("Found a post with the specified keywords!")
            print(f"Post URL: https://www.instagram.com/p/{post.shortcode}/")
            print(f"Likes: {post.likes}")
            print(f"Date: {post.date_utc}")
            #print(f"Caption: {post.caption}")
            print('-' * 25)
            

            if new_last_shortcode:
                seen.setdefault("instagram", {})
                seen["instagram"].setdefault("posts", {})
                seen["instagram"]["posts"].setdefault(username, {})
                seen["instagram"]["posts"][username]["last_shortcode"] = new_last_shortcode

        time.sleep(1)  # Add a delay of 1 second between each acc

    if not found_keyword:
        print("No posts found with the specified keywords.")


""""
def ig_story(loader, seen, username, profile):
    #get_stories(userids: List[int] | None = None) → Iterator[Story]
    found_keyword, stories = False, profile.get_stories()
    last_shortcode = (
        seen
        .get("instagram", {})
        .get("stories", {})
        .get(profile.username, {})
        .get("last_shortcode")
    )

    if last_shortcode is None:
        stories = islice(stories, 5)  # Limit to the first 10 posts if no last_shortcode is found
    new_last_shortcode = None

    for s in stories:
        if new_last_shortcode is None:
            new_last_shortcode = s.shortcode
        if s.shortcode == last_shortcode:
            print("reached the last seen story, stopping the search.")
            break

        caption = (s.caption or "").lower()



        if keyword in caption:
            found_keyword = True
            print("Found a story with the specified keywords!")
            print(f"Story URL: https://www.instagram.com/p/{s.shortcode}/")
            print(f"Likes: {s.likes}")
            print(f"Date: {s.date_utc}")
            #print(f"Caption: {s.caption}")
            print('-' * 25)
            

            if new_last_shortcode:
                seen.setdefault("instagram", {})
                seen["instagram"].setdefault("stories", {})
                seen["instagram"]["stories"].setdefault(username, {})
                seen["instagram"]["stories"][username]["last_shortcode"] = new_last_shortcode

        time.sleep(1)  # Add a delay of 1 second between each acc
"""

def ig_story(loader, seen, username, profile):
    for story in loader.get_stories(userids=[profile.userid]):
        for item in story.get_items():
            print(type(item))
            print(dir(item))
            pprint(item.__dict__)
 
        loader.download_storyitem(item, "stories")
        break


while True: 
    print('-' * 25)
    print("1. Instagram Posts")
    print("2. Instagram Story")
    choice = input("Enter your choice (1 or 2): ")

    print('-' * 25)
    username = input("Enter the username of the Instagram account: ")
    print('-' * 25)

    try:
        profile = instaloader.Profile.from_username(loader.context, username)       
    except instaloader.exceptions.ProfileNotExistsException:
        print(f"Profile '{username}' does not exist.")
        loader.close()
        break#del while

    print("Found Username!")
    print(f"Followers: {profile.followers}")

    match choice:
        case "1":
            ig_post(loader, seen, username, profile)
        case "2":
            ig_story(loader, seen, username, profile)
        case _:
            pass
            
    break


with open('seen.json', 'w') as j:
    json.dump(seen, j, indent=4)

loader.close()




