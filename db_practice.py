import sqlite3

conn = sqlite3.connect("gov.db")  # gov.db 파일이 자동으로 생겨요
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS companies (
    id INTEGER PRIMARY KEY,
    name TEXT,
    region TEXT,
    employees INTEGER
)
""")
cur.execute("""
CREATE TABLE IF NOT EXISTS notices (
    id INTEGER PRIMARY KEY,
    title TEXT,
    region TEXT,
    max_employees INTEGER,
    deadline TEXT
)
""")
cur.execute("DELETE FROM companies")  # 다시 실행해도 중복되지 않게 비우기
cur.execute("DELETE FROM notices")

cur.executemany("INSERT INTO companies VALUES (?, ?, ?, ?)", [
    (1, "부산테크", "부산", 20),
    (2, "서울소프트", "서울", 50),
    (3, "센텀랩", "부산", 8),
])
cur.executemany("INSERT INTO notices VALUES (?, ?, ?, ?, ?)", [
    (1, "부산 중소기업 디지털 전환 지원", "부산", 30, "2027-01-31"),
    (2, "전국 AI 도입 지원", "전국", 100, "2027-02-15"),
    (3, "부산 소기업 마케팅 지원", "부산", 10, "2027-01-15"),
])
conn.commit()  # 저장 확정. 이걸 빼먹으면 데이터가 안 남아요

print("--- 부산 공고, 마감 빠른 순 ---")
for row in cur.execute("""
    SELECT title, deadline FROM notices
    WHERE region = '부산'
    ORDER BY deadline
"""):
    print(row)

print("--- 지역별 공고 수 ---")
for row in cur.execute("SELECT region, COUNT(*) FROM notices GROUP BY region"):
    print(row)

print("--- 부산테크가 신청 가능한 공고 ---")
for row in cur.execute("""
    SELECT c.name, n.title, n.deadline
    FROM companies c
    JOIN notices n
      ON (n.region = c.region OR n.region = '전국')
     AND c.employees <= n.max_employees
    WHERE c.name = '부산테크'
    ORDER BY n.deadline
"""):
    print(row)

conn.close()