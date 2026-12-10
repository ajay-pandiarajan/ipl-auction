import re
from pathlib import Path
import requests
from bs4 import BeautifulSoup

PLAYERS = [
  "Rishabh Pant",
  "Shreyas Iyer",
  "Jos Buttler",
  "Arshdeep Singh",
  "Kagiso Rabada",
  "Mitchell Starc",
  "KL Rahul",
  "Yuzvendra Chahal",
  "Liam Livingstone",
  "David Miller",
  "Mohammed Shami",
  "Mohammed Siraj",
  "Venkatesh Iyer",
  "Trent Boult",
  "Jofra Archer",
  "Josh Hazlewood",
  "Phil Salt",
  "Ishan Kishan",
  "Marcus Stoinis",
  "Jitesh Sharma",
  "Bhuvneshwar Kumar",
  "T. Natarajan",
  "Noor Ahmad",
  "Ravichandran Ashwin",
  "Avesh Khan",
  "Prasidh Krishna",
  "Deepak Chahar",
  "Jake Fraser-McGurk",
  "Harshal Patel",
  "Mukesh Kumar",
  "Akash Deep",
  "Marco Jansen",
  "Anrich Nortje",
  "Tushar Deshpande",
  "Devon Conway",
  "Harry Brook",
  "Rasikh Dar",
  "Krunal Pandya",
  "Will Jacks",
  "Naman Dhir",
  "Wanindu Hasaranga",
  "Syed Khaleel Ahmed",
  "Allah Ghazanfar",
  "Maheesh Theekshana",
  "Abdul Samad",
  "Nehal Wadhera",
  "Glenn Maxwell",
  "Nitish Rana",
  "Rachin Ravindra",
  "Ashutosh Sharma",
  "Priyansh Arya",
  "Quinton de Kock",
  "Anshul Kamboj",
  "Rahul Tripathi",
  "Mitchell Marsh",
  "Washington Sundar",
  "Abhinav Manohar",
  "Rahul Chahar",
  "Angkrish Raghuvanshi",
  "Tim David",
  "Spencer Johnson",
  "Josh Inglis",
  "Jacob Bethell",
  "Suyash Sharma",
  "Sherfane Rutherford",
  "Sam Curran",
  "Azmatullah Omarzai",
  "Shahbaz Ahamad",
  "Gerald Coetzee",
  "Adam Zampa",
  "Gurjapneet Singh",
  "Mohit Sharma",
  "Nathan Ellis",
  "Faf du Plessis",
  "Moeen Ali",
  "Rahmanullah Gurbaz",
  "Aiden Markram",
  "Mitchell Santner",
  "Lockie Ferguson",
  "Devdutt Padikkal",
  "Glenn Phillips",
  "R. Sai Kishore",
  "Fazalhaq Farooqi",
  "Vaibhav Arora",
  "Vyshak Vijaykumar",
  "Deepak Hooda",
  "Mahipal Lomror",
  "Yash Thakur",
  "Nuwan Thushara",
  "Jamie Overton",
  "Ajinkya Rahane",
  "Rovman Powell",
  "Harpreet Brar",
  "Romario Shepherd",
  "Simarjeet Singh",
  "Kwena Maphaka",
  "Gurnoor Singh Brar",
  "Mohd. Arshad Khan",
  "Aaron Hardie",
  "Vijay Shankar",
  "Akash Madhwal",
  "Eshan Malinga",
  "Vaibhav Suryavanshi",
  "Ryan Rickelton",
  "Lungi Ngidi",
  "Brydon Carse",
  "Jaydev Unadkat",
  "Sameer Rizvi",
  "Vishnu Vinod",
  "Xavier Bartlett",
  "Kuldeep Sen",
  "Shubham Dubey",
  "Donovan Ferreira",
  "Dushmantha Chameera",
  "Karim Janat",
  "Jayant Yadav",
  "Ishant Sharma",
  "Umran Malik",
  "Manish Pandey",
  "Matthew Breetzke",
  "Shamar Joseph",
  "M. Siddharth",
  "Lizaad Williams",
  "Reece Topley",
  "Kamindu Mendis",
  "Kumar Kushagra",
  "Robin Minz",
  "Vansh Bedi",
  "Vipraj Nigam",
  "Karun Nair",
  "Karn Sharma",
  "Swapnil Singh",
  "Madhav Tiwari",
  "Anukul Roy",
  "Zeeshan Ansari",
  "Yudhvir Singh Charak",
  "Andre Siddarth",
  "Shreyas Gopal",
  "Ramakrishna Ghosh",
  "Kamlesh Nagarkoti",
  "Mukesh Choudhary",
  "Shaik Rasheed",
  "Tripurana Vijay",
  "Manvanth Kumar L",
  "Ajay Mandal",
  "Darshan Nalkande",
  "Pravin Dubey",
  "Pyla Avinash",
  "Suryansh Shedge",
  "Musheer Khan",
  "Harnoor Pannu",
  "Kulwant Khejroliya",
  "Manav Suthar",
  "Anuj Rawat",
  "Nishant Sindhu",
  "Luvnith Sisodia",
  "Mayank Markande",
  "Arshin Kulkarni",
  "Rajvardhan Hangargekar",
  "Yuvraj Chaudhary",
  "Prince Yadav",
  "Akash Singh",
  "Digvesh Singh",
  "Himmat Singh",
  "Aryan Juyal",
  "Vignesh Puthur",
  "Arjun Tendulkar",
  "Bevan John Jacobs",
  "Venkata Satyanarayana Penmetsa",
  "Raj Angad Bawa",
  "Shrijith Krishnan",
  "Ashwani Kumar",
  "Mohit Rathee",
  "Abhinandan Singh",
  "Swastik Chhikara",
  "Manoj Bhandage",
  "Sachin Baby",
  "Aniket Verma",
  "Atharva Taide",
  "Ashok Sharma",
  "Kunal Rathore",
  "Kumar Kartikeya Singh"
]

# Common name aliases between IPL auction lists and iplt20.com squad cards
ALIASES = {
    "lungingidi": "lungisaningidi",
    "yudhvirsinghcharak": "yudhvircharak",
    "rsaikishore": "saikishore",
    "tnatarajan": "tnatarajan",
    "msiddharth": "manimaransiddharth",
    "mohdarshadkhan": "arshadkhan",
    "venkatasatyanarayanapenmetsa": "satyanarayanaraju",
    "bevanjohnjacobs": "bevanjacobs",
    "shrijithkrishnan": "krishnansrijith",
}

TEAMS = [
    "chennai-super-kings",
    "delhi-capitals",
    "gujarat-titans",
    "kolkata-knight-riders",
    "lucknow-super-giants",
    "mumbai-indians",
    "punjab-kings",
    "rajasthan-royals",
    "royal-challengers-bengaluru",
    "sunrisers-hyderabad",
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    )
}


def normalize_key(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def to_filename(name: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "_", name.strip().lower()).strip("_")
    return f"{cleaned}.png"


def scrape_headshot_map() -> dict[str, str]:
    headshots: dict[str, str] = {}
    for slug in TEAMS:
        url = f"https://www.iplt20.com/teams/{slug}/squad"
        resp = requests.get(url, headers=HEADERS, timeout=20)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        for img in soup.find_all("img"):
            src = img.get("data-src") or img.get("src") or ""
            if "IPLHeadshot" not in src or "Default" in src:
                continue
            alt = (img.get("alt") or "").strip()
            if not alt and img.parent:
                alt = img.parent.get_text(" ", strip=True)
            if alt:
                headshots[normalize_key(alt)] = src
    return headshots


def main() -> None:
    out_dir = Path(__file__).resolve().parent.parent / "players"
    out_dir.mkdir(exist_ok=True)

    print("Fetching squad headshot URLs from iplt20.com...")
    headshot_map = scrape_headshot_map()
    print(f"Indexed {len(headshot_map)} player headshots.")

    downloaded = 0
    missing = []

    for player in PLAYERS:
        key = normalize_key(player)
        img_url = headshot_map.get(key) or headshot_map.get(ALIASES.get(key, ""))
        if not img_url:
            missing.append(player)
            continue

        filepath = out_dir / to_filename(player)
        r = requests.get(img_url, headers=HEADERS, timeout=20)
        if r.ok and r.content:
            filepath.write_bytes(r.content)
            downloaded += 1
        else:
            missing.append(player)

    print(f"Saved {downloaded}/{len(PLAYERS)} PNG images into {out_dir}/")
    if missing:
        print(f"Not found on active squad pages ({len(missing)}): {', '.join(missing)}")


if __name__ == "__main__":
    main()
