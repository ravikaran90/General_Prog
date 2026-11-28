import requests
from urllib.parse import urlparse, parse_qs

class URLManipulation:
    def get_info(self,url):
        try:
            parse_result=urlparse(url)
            print("Netloc:",parse_result.netloc)
            print("Path:",parse_result.path)
            query_param=parse_qs(parse_result.query)
            print("Query Parameters:",query_param)
        except requests.exceptions.RequestException as reqex:
            print("Request Error:",reqex)

def main():
    url = "https://httpbin.org:8080/v1?name=Ravi&class=5"
    obj=URLManipulation()
    obj.get_info(url)

if __name__=="__main__":
    main()
