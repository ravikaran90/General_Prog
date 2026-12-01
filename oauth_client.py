
import time
import base64
import requests

class OAuthError(Exception):
    def __init__(self,status,error,description=""):
        super().__init__(f"HTTP {status} {error} {description}")
        self.status=status
        self.error=error
        self.description=description

class APIError(Exception):
    def __init__(self,error,message):
        super().__init__(f"HTTP {error} {message}")
        self.error=error

def get_token(token_url,client_id,client_secret,scopes=(),timeout=2.0):
    creds = f"{client_id}:{client_secret}"
    encoded = base64.b64encode(creds.encode("utf-8")).decode("ascii")
    auth_header = "Basic "+encoded
    resp=requests.post(token_url,headers={"Authorization":auth_header},data={"grant_type":"client_credentials","scope":" ".join(scopes)},timeout=timeout)
    json_body=resp.json()
    if resp.status_code==200:
        return json_body
    else:
        raise OAuthError(resp.status_code,json_body.get('error'),json_body.get('error_description'))

class ClientAuth:
    def __init__(self,token_url,api_base,client_id,client_secret,clock=time.time,scopes=(),skew=30,timeout=2.0): 
        self.token_url=token_url
        self.base_api=api_base
        self.client_id=client_id
        self.client_secret=client_secret
        self.clock=clock
        self.scopes=scopes
        self.skew=skew
        self.timeout=timeout
        self.cached_token={}
        self.expiry_time=0

    def access_token(self):
        if not self.cached_token or self.clock()>=self.expiry_time-self.skew:
            self.cached_token=get_token(self.token_url,self.client_id,self.client_secret,scopes=self.scopes,timeout=self.timeout)
            self.expiry_time=self.clock()+self.cached_token.get('expires_in')
        return self.cached_token.get('access_token')


        
