import json


def load_notices(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


notices = load_notices("notices.json")
print(f"공고 {len(notices)}개를 읽었어요.")

for notice in notices:
    print(notice["id"], notice["title"], notice["region"])


def is_eligible(notice, region, employees):
    region_ok = notice["region"] in (region, "전국")
    size_ok = employees <= notice["max_employees"]
    return region_ok and size_ok


my_company = {"region": "부산", "employees": 20}

for notice in notices:
    if is_eligible(notice, my_company["region"], my_company["employees"]):
        print("신청 가능:", notice["title"], "/ 마감", notice["deadline"])