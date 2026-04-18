import os, requests, click
from tabulate import tabulate

@click.command()
@click.option("--industry")
@click.option("--size", default=100)
def search(industry, size):
    r = requests.post("https://api.crustdata.com/company/search",
        json={"industry": industry, "headcount_min": size, "limit": 20},
        headers={"Authorization": f"Token {os.environ['CRUSTDATA_API_KEY']}"})
    rows = [(c["name"], c.get("domain"), c.get("headcount")) for c in r.json().get("results", [])]
    print(tabulate(rows, headers=["Name", "Domain", "Headcount"]))

if __name__ == "__main__":
    search()
