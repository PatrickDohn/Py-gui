import requests # type: ignore


def get_word():

    url = "https://wordsapiv1.p.rapidapi.com/words/"

    querystring = {"letterPattern":"^a.{4}$","pronunciationpattern":".*æm$","limit":"10","page":"1","hasDetails":"hasDetails"}

    headers = {
        "x-rapidapi-key": "3f0793c729mshf1ef7b56d959bd3p1e7017jsn30c04e72106a",
        "x-rapidapi-host": "wordsapiv1.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers, params=querystring)

    print(response.json())


    return "APPLE"