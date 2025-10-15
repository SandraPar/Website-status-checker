import requests
from requests import Response

def normalize_url(url: str) -> str:
    return url if url.startswith(('http://', 'https://')) else f'https://{url}'
    
def check_website(url: str, timeout: int = 10) -> None:
    url = normalize_url(url)
    
    print(f'\n=== Website diagnostics for {url} ===')
    
    try:
        response: Response = requests.get(url, timeout=timeout)
    except Exception as e:
        print(f'ERROR: {e}')
        return 
    
    def display_website_content(response: Response) -> None:
        print("\n=== Website Content Preview ===")
        print(response.text[:500])
    
    status_code: int = response.status_code
    elapsed_time: float = response.elapsed.total_seconds()
    reason: str = response.reason
    content_type: str = response.headers.get('Content_type', '')
    encoding: str | None = response.encoding
    headers: dict[str, str] = dict(response.headers)
    
    print(f'Status code  : {status_code} ({reason})')
    print(f'Elapsed time : {elapsed_time}s')
    print(f'Content type : {content_type}')
    print(f'Encoding     : {encoding or 'n/a'}')
    print(f'Headers      : {status_code} ({reason})')
    display_website_content(response)

    for key, value in headers.items():
        print(f'  ~ {key}: {value}')
        
check_website('www.apple.com')