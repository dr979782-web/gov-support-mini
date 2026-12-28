import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url, timeout=10)

print("상태 코드:", response.status_code)
data = response.json()
print(data)

def to_notice(post):
    return {
        "id": post["id"],
        "title": post["title"],
        "source": "JSONPlaceholder",
        "summary": post["body"][:30],
    }

notice = to_notice(data)
print(notice)

import json

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url, params={"_limit": 5}, timeout=10)
response.raise_for_status()

posts = response.json()
notices = [to_notice(post) for post in posts]

with open("fetched_notices.json", "w", encoding="utf-8") as f:
    json.dump(notices, f, ensure_ascii=False, indent=2)

print(f"공고 {len(notices)}개를 fetched_notices.json에 저장했어요.")

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json={"title": "테스트 공고", "body": "연습입니다", "userId": 1},
    timeout=10,
)
print(response.status_code)  # 201이 나오면 생성 성공
print(response.json())