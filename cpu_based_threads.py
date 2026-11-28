from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

class CPUBasedThreads:
    def get_data(self,url):
        try:
            parameters={"name":"Ravi"}
            resp=requests.get(url,params=parameters,timeout=10)
            resp.raise_for_status()
            return resp.json()
        except requests.exceptions.Timeout:
            print("Timeout")
        except requests.exceptions.HTTPError as err:
            print("Bad Status:",err)
        except requests.exceptions.RequestException as reqex:
            print("Request Failed:",reqex)
        return None

def main():
    urls = [
        "https://httpbin.org/get",
        "https://httpbin.org/delay/1",
        "https://httpbin.org/delay/2",
        "https://httpbin.org/status/404"
    ]
    obj=CPUBasedThreads()
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {executor.submit(obj.get_data,url): url for url in urls}
        for future in as_completed(futures):
            try:
                url = futures[future]
                status=future.result()
                print(f"URL:{url}->{status}")
            except requests.exceptions.RequestException as errors:
                print("Request Failed:",errors)

if __name__=="__main__":
    main()
