import argparse
import requests
from rich.console import Console
from rich import print
from rich.panel import Panel
import sys

console = Console()

# Mapping HTTP status codes to Rich color names
status_colors = {
    200: "green",
    404: "red",
    403: "red",
    301: "yellow",
    302: "yellow",
    307: "yellow",
    500: "red",
    503: "red",
}

def listing_dir(target, wordlist, timeout, show_status, match_status=None):
    try:
        with open(wordlist, "r") as f:
            for line in f:
                line = line.strip()
                url = f"{target}/{line}"
                try:
                    response = requests.get(url, timeout=timeout)
                    # Filter by match_status if provided
                    if match_status is not None and response.status_code != match_status:
                        continue
                    if show_status:
                        color = status_colors.get(response.status_code, "white")
                        console.print(f"{url} - [{color}]{response.status_code}[/{color}]")
                    else:
                        console.print(f"{url}")
                except requests.exceptions.RequestException:
                    pass
    except FileNotFoundError:
        console.print(f"[!] Error: Wordlist not found at {wordlist}")


def main():
    banner = f"""
[cyan]
                 __  __    _____           __         
    ____  ____ _╱ ╱_╱ ╱_  ╱ __(_)___  ____╱ ╱__  _____
   ╱ __ ╲╱ __ `╱ __╱ __ ╲╱ ╱_╱ ╱ __ ╲╱ __  ╱ _ ╲╱ ___╱
  ╱ ╱_╱ ╱ ╱_╱ ╱ ╱_╱ ╱ ╱ ╱ __╱ ╱ ╱ ╱ ╱ ╱_╱ ╱  __╱ ╱    
 ╱ .___╱╲__,_╱╲__╱_╱ ╱_╱_╱ ╱_╱_╱ ╱_╱╲__,_╱╲___╱_╱     
╱_╱   [/cyan]                                                                                                   
                                gihtub.com/ForwardEcho

                                                                                      
    """

    print(banner)
    parser = argparse.ArgumentParser(description="Asset Finder")
    parser.add_argument("-host", required=True, help="Target IP address")
    parser.add_argument("-wordlist", required=True, help="Wordlist to use")
    parser.add_argument("-sc", action="store_true", default=False, help="Show status code")
    parser.add_argument("-mc", type=int, required=False, help="Match specific status code")
    parser.add_argument("-timeout", type=int, default=1, help="Timeout in seconds")
    parser.add_argument("-threads", type=int, default=5, help="Number of threads")

    args = parser.parse_args()

    target = args.host
    wordlist = args.wordlist
    timeout = args.timeout
    threads = args.threads
    show_status = args.sc
    match_status = args.mc

    listing_dir(target, wordlist, timeout, show_status, match_status)

if __name__ == "__main__":
    main()