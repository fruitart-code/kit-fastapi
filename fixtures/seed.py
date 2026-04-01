"""Seed data for demo/testing. Run: python -m fixtures.seed"""

SAMPLE_USERS = [
    {"id": 1, "name": "Иван Петров", "email": "ivan@example.com"},
    {"id": 2, "name": "Мария Сидорова", "email": "maria@example.com"},
    {"id": 3, "name": "Алексей Козлов", "email": "alexey@example.com"},
]


def seed():
    import httpx

    base = "http://localhost:8000/api/v1"
    for user in SAMPLE_USERS:
        r = httpx.post(f"{base}/users", json=user)
        print(f"  Created: {user['name']} -> {r.status_code}")


if __name__ == "__main__":
    seed()
