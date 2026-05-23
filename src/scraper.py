import requests, time, random

def get_request(url, params):
    sleep_time = random.randint(1,10)
    try: 
        response = requests.get(url=url, params=params)
    except:
        time.sleep(sleep_time)
        return get_request(url)

    if response:
        return response.json()
    else:
        time.sleep(sleep_time)
        return get_request(url)
    

# Since reviews are in groups of 20 in an array called review so index 0 of review array would be the first 20 reviews.

def reviews_json_to_df(reviews): 
    all_reviews = []
    for r in reviews["reviews"]:
        author_data = r.pop("author")
        r.update(author_data)
        all_reviews.append(r)
    return all_reviews



def get_reviews():
    params = {
        "json" : 1,
        "filter" : "all",
        "language" : "english",
        "review_type" : "all",
        "purchase_type" : "all",
        "day_range" : 5}

    cursor = False
    explored_cursors = []
    reviews_list = []

    while cursor not in explored_cursors:
        explored_cursors.append(cursor)

        reviews = get_request("https://store.steampowered.com/appreviews/1245620?json=1", params=params)
        cursor = reviews["cursor"]

        params["cursor"] = cursor.encode()
        params["num_per_page"] = 100
        print(f"Review count : {len(reviews_list)} \n")
        #print(params["cursor"] + "\n")
        reviews_list += reviews_json_to_df(reviews)
        
    return reviews_list
    

