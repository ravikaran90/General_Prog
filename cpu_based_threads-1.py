import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

def func(url):
    parameters={"name":"Ravi"}
    resp=requests.get(url,params=parameters,timeout=10)
    resp.raise_for_status()
    return resp.json()
    """    
    except requests.exceptions.Timeout:
        print("Timeout")
    except requests.exceptions.HTTPError as err:
        print("Bad Status:",err)
    except requests.exceptions.RequestException as reqex:
        print("Request Failed:",reqex)
    """

def main():
    urls = ["https://httpbin.org/delay/1",
            "https://httpbin.org/delay/2",
            "https://httpbin.org/get",
            "https://httpbin.org/status/404"
            ]
    
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures={executor.submit(func,url):url for url in urls}
        for future in as_completed(futures):
            url=futures[future]
            try:
                status=future.result()    
            except requests.exceptions.RequestException as err:
                print("Request Failed:", err)
            
if __name__=="__main__":
    main()
